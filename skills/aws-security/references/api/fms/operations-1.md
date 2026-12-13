---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fms/service/2018-01-01/fms-2018-01-01.json
---

# Firewall Management Service operations (fms)

## Signature / Usage

Operations of `fms` (sdkId `FMS`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateAdminAccount`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSFMS_20180101.AssociateAdminAccount
```

## Options / Props

### `AssociateAdminAccount`

- Sets a Firewall Manager default administrator account. The Firewall Manager default administrator account can manage third-party firewalls and has full administrative scope that allows administration of all policy types, accounts, organizational units, and Regions. This account must be a member account of the organization in Organizations whose resources you want to protect.<br>For information about working with Firewall Manager administrator accounts, see [Managing Firewall Manager administrators](https://docs.aws.amazon.com/organizations/latest/userguide/fms-administrators.html) in the Firewall Manager Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.AssociateAdminAccount`
- CLI: `aws fms associate-admin-account`
- boto3: `associate_admin_account` (client `fms`)
- IAM actions: `fms:AssociateAdminAccount`

Request (`AssociateAdminAccountRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdminAccount` | string | yes | length 1..1024; pattern `^[0-9]+$` | The Amazon Web Services account ID to associate with Firewall Manager as the Firewall Manager default administrator account. This account must be a member account of the organization in Organizations whose resources you want to protect. For more information about Organizations, see [Managing the Amazon Web Services Accounts in Your Organization](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts.html). |

Response: none

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `AssociateThirdPartyFirewall`

- Sets the Firewall Manager policy administrator as a tenant administrator of a third-party firewall service. A tenant is an instance of the third-party firewall service that's associated with your Amazon Web Services customer account.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.AssociateThirdPartyFirewall`
- CLI: `aws fms associate-third-party-firewall`
- boto3: `associate_third_party_firewall` (client `fms`)
- IAM actions: `fms:AssociateThirdPartyFirewall`

Request (`AssociateThirdPartyFirewallRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ThirdPartyFirewall` | [ThirdPartyFirewall](shapes-1.md#thirdpartyfirewall) | yes |  | The name of the third-party firewall vendor. |

Response (`AssociateThirdPartyFirewallResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ThirdPartyFirewallStatus` | [ThirdPartyFirewallAssociationStatus](shapes-1.md#thirdpartyfirewallassociationstatus) |  | The current status for setting a Firewall Manager policy administrator's account as an administrator of the third-party firewall tenant.<br>- `ONBOARDING` - The Firewall Manager policy administrator is being designated as a tenant administrator.<br>- `ONBOARD_COMPLETE` - The Firewall Manager policy administrator is designated as a tenant administrator.<br>- `OFFBOARDING` - The Firewall Manager policy administrator is being removed as a tenant administrator.<br>- `OFFBOARD_COMPLETE` - The Firewall Manager policy administrator has been removed as a tenant administrator.<br>- `NOT_EXIST` - The Firewall Manager policy administrator doesn't exist as a tenant administrator. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `BatchAssociateResource`

- Associate resources to a Firewall Manager resource set.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.BatchAssociateResource`
- CLI: `aws fms batch-associate-resource`
- boto3: `batch_associate_resource` (client `fms`)
- IAM actions: `fms:BatchAssociateResource`

Request (`BatchAssociateResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceSetIdentifier` | string | yes | length 1..2048; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | A unique identifier for the resource set, used in a request to refer to the resource set. |
| `Items` | list<string> | yes |  | The uniform resource identifiers (URIs) of resources that should be associated to the resource set. The URIs must be Amazon Resource Names (ARNs). |

Response (`BatchAssociateResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceSetIdentifier` | string | length 1..2048; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | A unique identifier for the resource set, used in a request to refer to the resource set. |
| `FailedItems` | list<[FailedItem](shapes-1.md#faileditem)> |  | The resources that failed to associate to the resource set. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `BatchDisassociateResource`

- Disassociates resources from a Firewall Manager resource set.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.BatchDisassociateResource`
- CLI: `aws fms batch-disassociate-resource`
- boto3: `batch_disassociate_resource` (client `fms`)
- IAM actions: `fms:BatchDisassociateResource`

Request (`BatchDisassociateResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceSetIdentifier` | string | yes | length 1..2048; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | A unique identifier for the resource set, used in a request to refer to the resource set. |
| `Items` | list<string> | yes |  | The uniform resource identifiers (URI) of resources that should be disassociated from the resource set. The URIs must be Amazon Resource Names (ARNs). |

Response (`BatchDisassociateResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceSetIdentifier` | string | length 1..2048; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | A unique identifier for the resource set, used in a request to refer to the resource set. |
| `FailedItems` | list<[FailedItem](shapes-1.md#faileditem)> |  | The resources that failed to disassociate from the resource set. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteAppsList`

- Permanently deletes an Firewall Manager applications list.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.DeleteAppsList`
- CLI: `aws fms delete-apps-list`
- boto3: `delete_apps_list` (client `fms`)
- IAM actions: `fms:DeleteAppsList`

Request (`DeleteAppsListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListId` | string | yes | length 36..36; pattern `^[a-z0-9A-Z-]{36}$` | The ID of the applications list that you want to delete. You can retrieve this ID from `PutAppsList`, `ListAppsLists`, and `GetAppsList`. |

Response: none

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteNotificationChannel`

- Deletes an Firewall Manager association with the IAM role and the Amazon Simple Notification Service (SNS) topic that is used to record Firewall Manager SNS logs.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.DeleteNotificationChannel`
- CLI: `aws fms delete-notification-channel`
- boto3: `delete_notification_channel` (client `fms`)
- IAM actions: `fms:DeleteNotificationChannel`

Request (`DeleteNotificationChannelRequest`):

(no members)

Response: none

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeletePolicy`

- Permanently deletes an Firewall Manager policy.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.DeletePolicy`
- CLI: `aws fms delete-policy`
- boto3: `delete_policy` (client `fms`)
- IAM actions: `fms:DeletePolicy`

Request (`DeletePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyId` | string | yes | length 36..36; pattern `^[a-z0-9A-Z-]{36}$` | The ID of the policy that you want to delete. You can retrieve this ID from `PutPolicy` and `ListPolicies`. |
| `DeleteAllPolicyResources` | boolean | no | model default `false` | If `True`, the request performs cleanup according to the policy type.<br>For WAF and Shield Advanced policies, the cleanup does the following:<br>- Deletes rule groups created by Firewall Manager<br>- Removes web ACLs from in-scope resources<br>- Deletes web ACLs that contain no rules or rule groups<br>For security group policies, the cleanup does the following for each security group in the policy:<br>- Disassociates the security group from in-scope resources<br>- Deletes the security group if it was created through Firewall Manager and if it's no longer associated with any resources through another policy<br>Note:<br>For security group common policies, even if set to `False`, Firewall Manager deletes all security groups created by Firewall Manager that aren't associated with any other resources through another policy.<br>After the cleanup, in-scope resources are no longer protected by web ACLs in this policy. Protection of out-of-scope resources remains unchanged. Scope is determined by tags that you create and accounts that you associate with the policy. When creating the policy, if you specify that only resources in specific accounts or with specific tags are in scope of the policy, those accounts and resources are handled by the policy. All others are out of scope. If you don't specify tags or accounts, all resources are in scope. |

Response: none

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteProtocolsList`

- Permanently deletes an Firewall Manager protocols list.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.DeleteProtocolsList`
- CLI: `aws fms delete-protocols-list`
- boto3: `delete_protocols_list` (client `fms`)
- IAM actions: `fms:DeleteProtocolsList`

Request (`DeleteProtocolsListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListId` | string | yes | length 36..36; pattern `^[a-z0-9A-Z-]{36}$` | The ID of the protocols list that you want to delete. You can retrieve this ID from `PutProtocolsList`, `ListProtocolsLists`, and `GetProtocolsLost`. |

Response: none

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteResourceSet`

- Deletes the specified ResourceSet.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.DeleteResourceSet`
- CLI: `aws fms delete-resource-set`
- boto3: `delete_resource_set` (client `fms`)
- IAM actions: `fms:DeleteResourceSet`

Request (`DeleteResourceSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 22..22; pattern `^[a-z0-9A-Z]{22}$` | A unique identifier for the resource set, used in a request to refer to the resource set. |

Response: none

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DisassociateAdminAccount`

- Disassociates an Firewall Manager administrator account. To set a different account as an Firewall Manager administrator, submit a PutAdminAccount request. To set an account as a default administrator account, you must submit an AssociateAdminAccount request.<br>Disassociation of the default administrator account follows the first in, last out principle. If you are the default administrator, all Firewall Manager administrators within the organization must first disassociate their accounts before you can disassociate your account.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.DisassociateAdminAccount`
- CLI: `aws fms disassociate-admin-account`
- boto3: `disassociate_admin_account` (client `fms`)
- IAM actions: `fms:DisassociateAdminAccount`

Request (`DisassociateAdminAccountRequest`):

(no members)

Response: none

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DisassociateThirdPartyFirewall`

- Disassociates a Firewall Manager policy administrator from a third-party firewall tenant. When you call `DisassociateThirdPartyFirewall`, the third-party firewall vendor deletes all of the firewalls that are associated with the account.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.DisassociateThirdPartyFirewall`
- CLI: `aws fms disassociate-third-party-firewall`
- boto3: `disassociate_third_party_firewall` (client `fms`)
- IAM actions: `fms:DisassociateThirdPartyFirewall`

Request (`DisassociateThirdPartyFirewallRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ThirdPartyFirewall` | [ThirdPartyFirewall](shapes-1.md#thirdpartyfirewall) | yes |  | The name of the third-party firewall vendor. |

Response (`DisassociateThirdPartyFirewallResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ThirdPartyFirewallStatus` | [ThirdPartyFirewallAssociationStatus](shapes-1.md#thirdpartyfirewallassociationstatus) |  | The current status for the disassociation of a Firewall Manager administrators account with a third-party firewall. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetAdminAccount`

- Returns the Organizations account that is associated with Firewall Manager as the Firewall Manager default administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.GetAdminAccount`
- CLI: `aws fms get-admin-account`
- boto3: `get_admin_account` (client `fms`)
- IAM actions: `fms:GetAdminAccount`

Request (`GetAdminAccountRequest`):

(no members)

Response (`GetAdminAccountResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AdminAccount` | string | length 1..1024; pattern `^[0-9]+$` | The account that is set as the Firewall Manager default administrator. |
| `RoleStatus` | [AccountRoleStatus](shapes-1.md#accountrolestatus) |  | The status of the account that you set as the Firewall Manager default administrator. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetAdminScope`

- Returns information about the specified account's administrative scope. The administrative scope defines the resources that an Firewall Manager administrator can manage.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.GetAdminScope`
- CLI: `aws fms get-admin-scope`
- boto3: `get_admin_scope` (client `fms`)
- IAM actions: `fms:GetAdminScope`

Request (`GetAdminScopeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdminAccount` | string | yes | length 1..1024; pattern `^[0-9]+$` | The administrator account that you want to get the details for. |

Response (`GetAdminScopeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AdminScope` | [AdminScope](shapes-1.md#adminscope) |  | Contains details about the administrative scope of the requested account. |
| `Status` | [OrganizationStatus](shapes-1.md#organizationstatus) |  | The current status of the request to onboard a member account as an Firewall Manager administrator.<br>- `ONBOARDING` - The account is onboarding to Firewall Manager as an administrator.<br>- `ONBOARDING_COMPLETE` - Firewall Manager The account is onboarded to Firewall Manager as an administrator, and can perform actions on the resources defined in their AdminScope.<br>- `OFFBOARDING` - The account is being removed as an Firewall Manager administrator.<br>- `OFFBOARDING_COMPLETE` - The account has been removed as an Firewall Manager administrator. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetAppsList`

- Returns information about the specified Firewall Manager applications list.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.GetAppsList`
- CLI: `aws fms get-apps-list`
- boto3: `get_apps_list` (client `fms`)
- IAM actions: `fms:GetAppsList`

Request (`GetAppsListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListId` | string | yes | length 36..36; pattern `^[a-z0-9A-Z-]{36}$` | The ID of the Firewall Manager applications list that you want the details for. |
| `DefaultList` | boolean | no | model default `false` | Specifies whether the list to retrieve is a default list owned by Firewall Manager. |

Response (`GetAppsListResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AppsList` | [AppsListData](shapes-1.md#appslistdata) |  | Information about the specified Firewall Manager applications list. |
| `AppsListArn` | string | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The Amazon Resource Name (ARN) of the applications list. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetComplianceDetail`

- Returns detailed compliance information about the specified member account. Details include resources that are in and out of compliance with the specified policy.<br>The reasons for resources being considered compliant depend on the Firewall Manager policy type.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.GetComplianceDetail`
- CLI: `aws fms get-compliance-detail`
- boto3: `get_compliance_detail` (client `fms`)
- IAM actions: `fms:GetComplianceDetail`

Request (`GetComplianceDetailRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyId` | string | yes | length 36..36; pattern `^[a-z0-9A-Z-]{36}$` | The ID of the policy that you want to get the details for. `PolicyId` is returned by `PutPolicy` and by `ListPolicies`. |
| `MemberAccount` | string | yes | length 1..1024; pattern `^[0-9]+$` | The Amazon Web Services account that owns the resources that you want to get the details for. |

Response (`GetComplianceDetailResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyComplianceDetail` | [PolicyComplianceDetail](shapes-1.md#policycompliancedetail) |  | Information about the resources and the policy that you specified in the `GetComplianceDetail` request. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetNotificationChannel`

- Information about the Amazon Simple Notification Service (SNS) topic that is used to record Firewall Manager SNS logs.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.GetNotificationChannel`
- CLI: `aws fms get-notification-channel`
- boto3: `get_notification_channel` (client `fms`)
- IAM actions: `fms:GetNotificationChannel`

Request (`GetNotificationChannelRequest`):

(no members)

Response (`GetNotificationChannelResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnsTopicArn` | string | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The SNS topic that records Firewall Manager activity. |
| `SnsRoleName` | string | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The IAM role that is used by Firewall Manager to record activity to SNS. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetPolicy`

- Returns information about the specified Firewall Manager policy.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.GetPolicy`
- CLI: `aws fms get-policy`
- boto3: `get_policy` (client `fms`)
- IAM actions: `fms:GetPolicy`

Request (`GetPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyId` | string | yes | length 36..36; pattern `^[a-z0-9A-Z-]{36}$` | The ID of the Firewall Manager policy that you want the details for. |

Response (`GetPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Policy` | [Policy](shapes-1.md#policy) |  | Information about the specified Firewall Manager policy. |
| `PolicyArn` | string | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The Amazon Resource Name (ARN) of the specified policy. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidTypeException`](shapes-1.md#invalidtypeexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetProtectionStatus`

- If you created a Shield Advanced policy, returns policy-level attack summary information in the event of a potential DDoS attack. Other policy types are currently unsupported.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.GetProtectionStatus`
- CLI: `aws fms get-protection-status`
- boto3: `get_protection_status` (client `fms`)
- IAM actions: `fms:GetProtectionStatus`

Request (`GetProtectionStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyId` | string | yes | length 36..36; pattern `^[a-z0-9A-Z-]{36}$` | The ID of the policy for which you want to get the attack information. |
| `MemberAccountId` | string | no | length 1..1024; pattern `^[0-9]+$` | The Amazon Web Services account that is in scope of the policy that you want to get the details for. |
| `StartTime` | timestamp | no |  | The start of the time period to query for the attacks. This is a `timestamp` type. The request syntax listing indicates a `number` type because the default used by Firewall Manager is Unix time in seconds. However, any valid `timestamp` format is allowed. |
| `EndTime` | timestamp | no |  | The end of the time period to query for the attacks. This is a `timestamp` type. The request syntax listing indicates a `number` type because the default used by Firewall Manager is Unix time in seconds. However, any valid `timestamp` format is allowed. |
| `NextToken` | string | no | length 1..4096; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | If you specify a value for `MaxResults` and you have more objects than the number that you specify for `MaxResults`, Firewall Manager returns a `NextToken` value in the response, which you can use to retrieve another group of objects. For the second and subsequent `GetProtectionStatus` requests, specify the value of `NextToken` from the previous response to get information about another batch of objects. |
| `MaxResults` | integer | no | range 1..100 | Specifies the number of objects that you want Firewall Manager to return for this request. If you have more objects than the number that you specify for `MaxResults`, the response includes a `NextToken` value that you can use to get another batch of objects. |

Response (`GetProtectionStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AdminAccountId` | string | length 1..1024; pattern `^[0-9]+$` | The ID of the Firewall Manager administrator account for this policy. |
| `ServiceType` | [SecurityServiceType](shapes-1.md#securityservicetype) |  | The service type that is protected by the policy. Currently, this is always `SHIELD_ADVANCED`. |
| `Data` | string |  | Details about the attack, including the following:<br>- Attack type<br>- Account ID<br>- ARN of the resource attacked<br>- Start time of the attack<br>- End time of the attack (ongoing attacks will not have an end time)<br>The details are in JSON format. |
| `NextToken` | string | length 1..4096; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | If you have more objects than the number that you specified for `MaxResults` in the request, the response includes a `NextToken` value. To list more objects, submit another `GetProtectionStatus` request, and specify the `NextToken` value from the response in the `NextToken` value in the next request.<br>Amazon Web Services SDKs provide auto-pagination that identify `NextToken` in a response and make subsequent request calls automatically on your behalf. However, this feature is not supported by `GetProtectionStatus`. You must submit subsequent requests with `NextToken` using your own processes. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetProtocolsList`

- Returns information about the specified Firewall Manager protocols list.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.GetProtocolsList`
- CLI: `aws fms get-protocols-list`
- boto3: `get_protocols_list` (client `fms`)
- IAM actions: `fms:GetProtocolsList`

Request (`GetProtocolsListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListId` | string | yes | length 36..36; pattern `^[a-z0-9A-Z-]{36}$` | The ID of the Firewall Manager protocols list that you want the details for. |
| `DefaultList` | boolean | no | model default `false` | Specifies whether the list to retrieve is a default list owned by Firewall Manager. |

Response (`GetProtocolsListResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProtocolsList` | [ProtocolsListData](shapes-1.md#protocolslistdata) |  | Information about the specified Firewall Manager protocols list. |
| `ProtocolsListArn` | string | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The Amazon Resource Name (ARN) of the specified protocols list. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetResourceSet`

- Gets information about a specific resource set.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.GetResourceSet`
- CLI: `aws fms get-resource-set`
- boto3: `get_resource_set` (client `fms`)
- IAM actions: `fms:GetResourceSet`

Request (`GetResourceSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 22..22; pattern `^[a-z0-9A-Z]{22}$` | A unique identifier for the resource set, used in a request to refer to the resource set. |

Response (`GetResourceSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceSet` | [ResourceSet](shapes-1.md#resourceset) |  | Information about the specified resource set. |
| `ResourceSetArn` | string | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The Amazon Resource Name (ARN) of the resource set. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetThirdPartyFirewallAssociationStatus`

- The onboarding status of a Firewall Manager admin account to third-party firewall vendor tenant.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.GetThirdPartyFirewallAssociationStatus`
- CLI: `aws fms get-third-party-firewall-association-status`
- boto3: `get_third_party_firewall_association_status` (client `fms`)
- IAM actions: `fms:GetThirdPartyFirewallAssociationStatus`

Request (`GetThirdPartyFirewallAssociationStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ThirdPartyFirewall` | [ThirdPartyFirewall](shapes-1.md#thirdpartyfirewall) | yes |  | The name of the third-party firewall vendor. |

Response (`GetThirdPartyFirewallAssociationStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ThirdPartyFirewallStatus` | [ThirdPartyFirewallAssociationStatus](shapes-1.md#thirdpartyfirewallassociationstatus) |  | The current status for setting a Firewall Manager policy administrators account as an administrator of the third-party firewall tenant.<br>- `ONBOARDING` - The Firewall Manager policy administrator is being designated as a tenant administrator.<br>- `ONBOARD_COMPLETE` - The Firewall Manager policy administrator is designated as a tenant administrator.<br>- `OFFBOARDING` - The Firewall Manager policy administrator is being removed as a tenant administrator.<br>- `OFFBOARD_COMPLETE` - The Firewall Manager policy administrator has been removed as a tenant administrator.<br>- `NOT_EXIST` - The Firewall Manager policy administrator doesn't exist as a tenant administrator. |
| `MarketplaceOnboardingStatus` | [MarketplaceSubscriptionOnboardingStatus](shapes-1.md#marketplacesubscriptiononboardingstatus) |  | The status for subscribing to the third-party firewall vendor in the Amazon Web Services Marketplace.<br>- `NO_SUBSCRIPTION` - The Firewall Manager policy administrator isn't subscribed to the third-party firewall service in the Amazon Web Services Marketplace.<br>- `NOT_COMPLETE` - The Firewall Manager policy administrator is in the process of subscribing to the third-party firewall service in the Amazon Web Services Marketplace, but doesn't yet have an active subscription.<br>- `COMPLETE` - The Firewall Manager policy administrator has an active subscription to the third-party firewall service in the Amazon Web Services Marketplace. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetViolationDetails`

- Retrieves violations for a resource based on the specified Firewall Manager policy and Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.GetViolationDetails`
- CLI: `aws fms get-violation-details`
- boto3: `get_violation_details` (client `fms`)
- IAM actions: `fms:GetViolationDetails`

Request (`GetViolationDetailsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyId` | string | yes | length 36..36; pattern `^[a-z0-9A-Z-]{36}$` | The ID of the Firewall Manager policy that you want the details for. You can get violation details for the following policy types:<br>- WAF<br>- DNS Firewall<br>- Imported Network Firewall<br>- Network Firewall<br>- Security group content audit<br>- Network ACL<br>- Third-party firewall |
| `MemberAccount` | string | yes | length 1..1024; pattern `^[0-9]+$` | The Amazon Web Services account ID that you want the details for. |
| `ResourceId` | string | yes | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The ID of the resource that has violations. |
| `ResourceType` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The resource type. This is in the format shown in the [Amazon Web Services Resource Types Reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-template-resource-type-ref.html). Supported resource types are: `AWS::WAFv2::WebACL`, `AWS::EC2::Instance`, `AWS::EC2::NetworkInterface`, `AWS::EC2::SecurityGroup`, `AWS::NetworkFirewall::FirewallPolicy`, and `AWS::EC2::Subnet`. |

Response (`GetViolationDetailsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ViolationDetail` | [ViolationDetail](shapes-2.md#violationdetail) |  | Violation detail for a resource. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListAdminAccountsForOrganization`

- Returns a `AdminAccounts` object that lists the Firewall Manager administrators within the organization that are onboarded to Firewall Manager by AssociateAdminAccount.<br>This operation can be called only from the organization's management account.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.ListAdminAccountsForOrganization`
- CLI: `aws fms list-admin-accounts-for-organization`
- boto3: `list_admin_accounts_for_organization` (client `fms`)
- IAM actions: `fms:ListAdminAccountsForOrganization`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AdminAccounts`, pageSize `MaxResults`

Request (`ListAdminAccountsForOrganizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..4096; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Firewall Manager returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of objects that you want Firewall Manager to return for this request. If more objects are available, in the response, Firewall Manager provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects. |

Response (`ListAdminAccountsForOrganizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AdminAccounts` | list<[AdminAccountSummary](shapes-1.md#adminaccountsummary)> |  | A list of Firewall Manager administrator accounts within the organization that were onboarded as administrators by AssociateAdminAccount or PutAdminAccount. |
| `NextToken` | string | length 1..4096; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Firewall Manager returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListAdminsManagingAccount`

- Lists the accounts that are managing the specified Organizations member account. This is useful for any member account so that they can view the accounts who are managing their account. This operation only returns the managing administrators that have the requested account within their AdminScope.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.ListAdminsManagingAccount`
- CLI: `aws fms list-admins-managing-account`
- boto3: `list_admins_managing_account` (client `fms`)
- IAM actions: `fms:ListAdminsManagingAccount`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AdminAccounts`, pageSize `MaxResults`

Request (`ListAdminsManagingAccountRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..4096; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Firewall Manager returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of objects that you want Firewall Manager to return for this request. If more objects are available, in the response, Firewall Manager provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects. |

Response (`ListAdminsManagingAccountResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AdminAccounts` | list<string> |  | The list of accounts who manage member accounts within their AdminScope. |
| `NextToken` | string | length 1..4096; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Firewall Manager returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListAppsLists`

- Returns an array of `AppsListDataSummary` objects.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.ListAppsLists`
- CLI: `aws fms list-apps-lists`
- boto3: `list_apps_lists` (client `fms`)
- IAM actions: `fms:ListAppsLists`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AppsLists`, pageSize `MaxResults`

Request (`ListAppsListsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultLists` | boolean | no | model default `false` | Specifies whether the lists to retrieve are default lists owned by Firewall Manager. |
| `NextToken` | string | no | length 1..4096; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | If you specify a value for `MaxResults` in your list request, and you have more objects than the maximum, Firewall Manager returns this token in the response. For all but the first request, you provide the token returned by the prior request in the request parameters, to retrieve the next batch of objects. |
| `MaxResults` | integer | yes | range 1..100 | The maximum number of objects that you want Firewall Manager to return for this request. If more objects are available, in the response, Firewall Manager provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects.<br>If you don't specify this, Firewall Manager returns all available objects. |

Response (`ListAppsListsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AppsLists` | list<[AppsListDataSummary](shapes-1.md#appslistdatasummary)> |  | An array of `AppsListDataSummary` objects. |
| `NextToken` | string | length 1..4096; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | If you specify a value for `MaxResults` in your list request, and you have more objects than the maximum, Firewall Manager returns this token in the response. You can use this token in subsequent requests to retrieve the next batch of objects. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListComplianceStatus`

- Returns an array of `PolicyComplianceStatus` objects. Use `PolicyComplianceStatus` to get a summary of which member accounts are protected by the specified policy.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.ListComplianceStatus`
- CLI: `aws fms list-compliance-status`
- boto3: `list_compliance_status` (client `fms`)
- IAM actions: `fms:ListComplianceStatus`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PolicyComplianceStatusList`, pageSize `MaxResults`

Request (`ListComplianceStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyId` | string | yes | length 36..36; pattern `^[a-z0-9A-Z-]{36}$` | The ID of the Firewall Manager policy that you want the details for. |
| `NextToken` | string | no | length 1..4096; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | If you specify a value for `MaxResults` and you have more `PolicyComplianceStatus` objects than the number that you specify for `MaxResults`, Firewall Manager returns a `NextToken` value in the response that allows you to list another group of `PolicyComplianceStatus` objects. For the second and subsequent `ListComplianceStatus` requests, specify the value of `NextToken` from the previous response to get information about another batch of `PolicyComplianceStatus` objects. |
| `MaxResults` | integer | no | range 1..100 | Specifies the number of `PolicyComplianceStatus` objects that you want Firewall Manager to return for this request. If you have more `PolicyComplianceStatus` objects than the number that you specify for `MaxResults`, the response includes a `NextToken` value that you can use to get another batch of `PolicyComplianceStatus` objects. |

Response (`ListComplianceStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyComplianceStatusList` | list<[PolicyComplianceStatus](shapes-1.md#policycompliancestatus)> |  | An array of `PolicyComplianceStatus` objects. |
| `NextToken` | string | length 1..4096; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | If you have more `PolicyComplianceStatus` objects than the number that you specified for `MaxResults` in the request, the response includes a `NextToken` value. To list more `PolicyComplianceStatus` objects, submit another `ListComplianceStatus` request, and specify the `NextToken` value from the response in the `NextToken` value in the next request. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListDiscoveredResources`

- Returns an array of resources in the organization's accounts that are available to be associated with a resource set.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.ListDiscoveredResources`
- CLI: `aws fms list-discovered-resources`
- boto3: `list_discovered_resources` (client `fms`)
- IAM actions: `fms:ListDiscoveredResources`

Request (`ListDiscoveredResourcesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MemberAccountIds` | list<string> | yes |  | The Amazon Web Services account IDs to discover resources in. Only one account is supported per request. The account must be a member of your organization. |
| `ResourceType` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The type of resources to discover. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of objects that you want Firewall Manager to return for this request. If more objects are available, in the response, Firewall Manager provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects. |
| `NextToken` | string | no | length 1..4096; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Firewall Manager returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |

Response (`ListDiscoveredResourcesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Items` | list<[DiscoveredResource](shapes-1.md#discoveredresource)> |  | Details of the resources that were discovered. |
| `NextToken` | string | length 1..4096; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Firewall Manager returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception)

### `ListMemberAccounts`

- Returns a `MemberAccounts` object that lists the member accounts in the administrator's Amazon Web Services organization.<br>Either an Firewall Manager administrator or the organization's management account can make this request.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.ListMemberAccounts`
- CLI: `aws fms list-member-accounts`
- boto3: `list_member_accounts` (client `fms`)
- IAM actions: `fms:ListMemberAccounts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `MemberAccounts`, pageSize `MaxResults`

Request (`ListMemberAccountsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..4096; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | If you specify a value for `MaxResults` and you have more account IDs than the number that you specify for `MaxResults`, Firewall Manager returns a `NextToken` value in the response that allows you to list another group of IDs. For the second and subsequent `ListMemberAccountsRequest` requests, specify the value of `NextToken` from the previous response to get information about another batch of member account IDs. |
| `MaxResults` | integer | no | range 1..100 | Specifies the number of member account IDs that you want Firewall Manager to return for this request. If you have more IDs than the number that you specify for `MaxResults`, the response includes a `NextToken` value that you can use to get another batch of member account IDs. |

Response (`ListMemberAccountsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MemberAccounts` | list<string> |  | An array of account IDs. |
| `NextToken` | string | length 1..4096; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | If you have more member account IDs than the number that you specified for `MaxResults` in the request, the response includes a `NextToken` value. To list more IDs, submit another `ListMemberAccounts` request, and specify the `NextToken` value from the response in the `NextToken` value in the next request. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListPolicies`

- Returns an array of `PolicySummary` objects.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.ListPolicies`
- CLI: `aws fms list-policies`
- boto3: `list_policies` (client `fms`)
- IAM actions: `fms:ListPolicies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PolicyList`, pageSize `MaxResults`

Request (`ListPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..4096; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | If you specify a value for `MaxResults` and you have more `PolicySummary` objects than the number that you specify for `MaxResults`, Firewall Manager returns a `NextToken` value in the response that allows you to list another group of `PolicySummary` objects. For the second and subsequent `ListPolicies` requests, specify the value of `NextToken` from the previous response to get information about another batch of `PolicySummary` objects. |
| `MaxResults` | integer | no | range 1..100 | Specifies the number of `PolicySummary` objects that you want Firewall Manager to return for this request. If you have more `PolicySummary` objects than the number that you specify for `MaxResults`, the response includes a `NextToken` value that you can use to get another batch of `PolicySummary` objects. |

Response (`ListPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyList` | list<[PolicySummary](shapes-1.md#policysummary)> |  | An array of `PolicySummary` objects. |
| `NextToken` | string | length 1..4096; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | If you have more `PolicySummary` objects than the number that you specified for `MaxResults` in the request, the response includes a `NextToken` value. To list more `PolicySummary` objects, submit another `ListPolicies` request, and specify the `NextToken` value from the response in the `NextToken` value in the next request. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListProtocolsLists`

- Returns an array of `ProtocolsListDataSummary` objects.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.ListProtocolsLists`
- CLI: `aws fms list-protocols-lists`
- boto3: `list_protocols_lists` (client `fms`)
- IAM actions: `fms:ListProtocolsLists`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ProtocolsLists`, pageSize `MaxResults`

Request (`ListProtocolsListsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultLists` | boolean | no | model default `false` | Specifies whether the lists to retrieve are default lists owned by Firewall Manager. |
| `NextToken` | string | no | length 1..4096; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | If you specify a value for `MaxResults` in your list request, and you have more objects than the maximum, Firewall Manager returns this token in the response. For all but the first request, you provide the token returned by the prior request in the request parameters, to retrieve the next batch of objects. |
| `MaxResults` | integer | yes | range 1..100 | The maximum number of objects that you want Firewall Manager to return for this request. If more objects are available, in the response, Firewall Manager provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects.<br>If you don't specify this, Firewall Manager returns all available objects. |

Response (`ListProtocolsListsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProtocolsLists` | list<[ProtocolsListDataSummary](shapes-1.md#protocolslistdatasummary)> |  | An array of `ProtocolsListDataSummary` objects. |
| `NextToken` | string | length 1..4096; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | If you specify a value for `MaxResults` in your list request, and you have more objects than the maximum, Firewall Manager returns this token in the response. You can use this token in subsequent requests to retrieve the next batch of objects. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListResourceSetResources`

- Returns an array of resources that are currently associated to a resource set.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.ListResourceSetResources`
- CLI: `aws fms list-resource-set-resources`
- boto3: `list_resource_set_resources` (client `fms`)
- IAM actions: `fms:ListResourceSetResources`

Request (`ListResourceSetResourcesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | A unique identifier for the resource set, used in a request to refer to the resource set. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of objects that you want Firewall Manager to return for this request. If more objects are available, in the response, Firewall Manager provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects. |
| `NextToken` | string | no | length 1..4096; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Firewall Manager returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |

Response (`ListResourceSetResourcesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Items` | list<[Resource](shapes-1.md#resource)> |  | An array of the associated resources' uniform resource identifiers (URI). |
| `NextToken` | string | length 1..4096; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Firewall Manager returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListResourceSets`

- Returns an array of `ResourceSetSummary` objects.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.ListResourceSets`
- CLI: `aws fms list-resource-sets`
- boto3: `list_resource_sets` (client `fms`)
- IAM actions: `fms:ListResourceSets`

Request (`ListResourceSetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..4096; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Firewall Manager returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of objects that you want Firewall Manager to return for this request. If more objects are available, in the response, Firewall Manager provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects. |

Response (`ListResourceSetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceSets` | list<[ResourceSetSummary](shapes-1.md#resourcesetsummary)> |  | An array of `ResourceSetSummary` objects. |
| `NextToken` | string | length 1..4096; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Firewall Manager returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception)

### `ListTagsForResource`

- Retrieves the list of tags for the specified Amazon Web Services resource.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.ListTagsForResource`
- CLI: `aws fms list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `fms`)
- IAM actions: `fms:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The Amazon Resource Name (ARN) of the resource to return tags for. The Firewall Manager resources that support tagging are policies, applications lists, and protocols lists. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TagList` | list<[Tag](shapes-1.md#tag)> | length 0..200 | The tags associated with the resource. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListThirdPartyFirewallFirewallPolicies`

- Retrieves a list of all of the third-party firewall policies that are associated with the third-party firewall administrator's account.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.ListThirdPartyFirewallFirewallPolicies`
- CLI: `aws fms list-third-party-firewall-firewall-policies`
- boto3: `list_third_party_firewall_firewall_policies` (client `fms`)
- IAM actions: `fms:ListThirdPartyFirewallFirewallPolicies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ThirdPartyFirewallFirewallPolicies`, pageSize `MaxResults`

Request (`ListThirdPartyFirewallFirewallPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ThirdPartyFirewall` | [ThirdPartyFirewall](shapes-1.md#thirdpartyfirewall) | yes |  | The name of the third-party firewall vendor. |
| `NextToken` | string | no | length 1..4096; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | If the previous response included a `NextToken` element, the specified third-party firewall vendor is associated with more third-party firewall policies. To get more third-party firewall policies, submit another `ListThirdPartyFirewallFirewallPoliciesRequest` request.<br>For the value of `NextToken`, specify the value of `NextToken` from the previous response. If the previous response didn't include a `NextToken` element, there are no more third-party firewall policies to get. |
| `MaxResults` | integer | yes | range 1..100 | The maximum number of third-party firewall policies that you want Firewall Manager to return. If the specified third-party firewall vendor is associated with more than `MaxResults` firewall policies, the response includes a `NextToken` element. `NextToken` contains an encrypted token that identifies the first third-party firewall policies that Firewall Manager will return if you submit another request. |

Response (`ListThirdPartyFirewallFirewallPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ThirdPartyFirewallFirewallPolicies` | list<[ThirdPartyFirewallFirewallPolicy](shapes-1.md#thirdpartyfirewallfirewallpolicy)> |  | A list that contains one `ThirdPartyFirewallFirewallPolicies` element for each third-party firewall policies that the specified third-party firewall vendor is associated with. Each `ThirdPartyFirewallFirewallPolicies` element contains the firewall policy name and ID. |
| `NextToken` | string | length 1..4096; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The value that you will use for `NextToken` in the next `ListThirdPartyFirewallFirewallPolicies` request. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `PutAdminAccount`

- Creates or updates an Firewall Manager administrator account. The account must be a member of the organization that was onboarded to Firewall Manager by AssociateAdminAccount. Only the organization's management account can create an Firewall Manager administrator account. When you create an Firewall Manager administrator account, the service checks to see if the account is already a delegated administrator within Organizations. If the account isn't a delegated administrator, Firewall Manager calls Organizations to delegate the account within Organizations. For more information about administrator accounts within Organizations, see [Managing the Amazon Web Services Accounts in Your Organization](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts.html).
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.PutAdminAccount`
- CLI: `aws fms put-admin-account`
- boto3: `put_admin_account` (client `fms`)
- IAM actions: `fms:PutAdminAccount`

Request (`PutAdminAccountRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdminAccount` | string | yes | length 1..1024; pattern `^[0-9]+$` | The Amazon Web Services account ID to add as an Firewall Manager administrator account. The account must be a member of the organization that was onboarded to Firewall Manager by AssociateAdminAccount. For more information about Organizations, see [Managing the Amazon Web Services Accounts in Your Organization](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts.html). |
| `AdminScope` | [AdminScope](shapes-1.md#adminscope) | no |  | Configures the resources that the specified Firewall Manager administrator can manage. As a best practice, set the administrative scope according to the principles of least privilege. Only grant the administrator the specific resources or permissions that they need to perform the duties of their role. |

Response: none

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `PutAppsList`

- Creates an Firewall Manager applications list.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.PutAppsList`
- CLI: `aws fms put-apps-list`
- boto3: `put_apps_list` (client `fms`)
- IAM actions: `fms:PutAppsList`, `fms:TagResource`

Request (`PutAppsListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppsList` | [AppsListData](shapes-1.md#appslistdata) | yes |  | The details of the Firewall Manager applications list to be created. |
| `TagList` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The tags associated with the resource. |

Response (`PutAppsListResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AppsList` | [AppsListData](shapes-1.md#appslistdata) |  | The details of the Firewall Manager applications list. |
| `AppsListArn` | string | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The Amazon Resource Name (ARN) of the applications list. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `PutNotificationChannel`

- Designates the IAM role and Amazon Simple Notification Service (SNS) topic that Firewall Manager uses to record SNS logs.<br>To perform this action outside of the console, you must first configure the SNS topic's access policy to allow the `SnsRoleName` to publish SNS logs. If the `SnsRoleName` provided is a role other than the `AWSServiceRoleForFMS` service-linked role, this role must have a trust relationship configured to allow the Firewall Manager service principal `fms.amazonaws.com` to assume this role. For information about configuring an SNS access policy, see [Service roles for Firewall Manager](https://docs.aws.amazon.com/waf/latest/developerguide/fms-security_iam_service-with-iam.html#fms-security_iam_service-with-iam-roles-service) in the Firewall Manager Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.PutNotificationChannel`
- CLI: `aws fms put-notification-channel`
- boto3: `put_notification_channel` (client `fms`)
- IAM actions: `fms:PutNotificationChannel`, `iam:PassRole`

Request (`PutNotificationChannelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnsTopicArn` | string | yes | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The Amazon Resource Name (ARN) of the SNS topic that collects notifications from Firewall Manager. |
| `SnsRoleName` | string | yes | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The Amazon Resource Name (ARN) of the IAM role that allows Amazon SNS to record Firewall Manager activity. |

Response: none

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `PutPolicy`

- Creates an Firewall Manager policy.<br>A Firewall Manager policy is specific to the individual policy type. If you want to enforce multiple policy types across accounts, you can create multiple policies. You can create more than one policy for each type.<br>If you add a new account to an organization that you created with Organizations, Firewall Manager automatically applies the policy to the resources in that account that are within scope of the policy.<br>Firewall Manager provides the following types of policies:<br>- WAF policy - This policy applies WAF web ACL protections to specified accounts and resources.<br>- Shield Advanced policy - This policy applies Shield Advanced protection to specified accounts and resources.<br>- Security Groups policy - This type of policy gives you control over security groups that are in use throughout your organization in Organizations and lets you enforce a baseline set of rules across your organization.<br>- Network ACL policy - This type of policy gives you control over the network ACLs that are in use throughout your organization in Organizations and lets you enforce a baseline set of first and last network ACL rules across your organization.<br>- Network Firewall policy - This policy applies Network Firewall protection to your organization's VPCs.<br>- DNS Firewall policy - This policy applies Amazon Route 53 Resolver DNS Firewall protections to your organization's VPCs.<br>- Third-party firewall policy - This policy applies third-party firewall protections. Third-party firewalls are available by subscription through the Amazon Web Services Marketplace console at [Amazon Web Services Marketplace](http://aws.amazon.com/marketplace).<br>- Palo Alto Networks Cloud NGFW policy - This policy applies Palo Alto Networks Cloud Next Generation Firewall (NGFW) protections and Palo Alto Networks Cloud NGFW rulestacks to your organization's VPCs.<br>- Fortigate CNF policy - This policy applies Fortigate Cloud Native Firewall (CNF) protections. Fortigate CNF is a cloud-centered solution that blocks Zero-Day threats and secures cloud infrastructures with industry-leading advanced threat prevention, smart web application firewalls (WAF), and API protection.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.PutPolicy`
- CLI: `aws fms put-policy`
- boto3: `put_policy` (client `fms`)
- IAM actions: `fms:PutPolicy`, `fms:TagResource`

Request (`PutPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Policy` | [Policy](shapes-1.md#policy) | yes |  | The details of the Firewall Manager policy to be created. |
| `TagList` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The tags to add to the Amazon Web Services resource. |

Response (`PutPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Policy` | [Policy](shapes-1.md#policy) |  | The details of the Firewall Manager policy. |
| `PolicyArn` | string | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The Amazon Resource Name (ARN) of the policy. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidTypeException`](shapes-1.md#invalidtypeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `PutProtocolsList`

- Creates an Firewall Manager protocols list.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.PutProtocolsList`
- CLI: `aws fms put-protocols-list`
- boto3: `put_protocols_list` (client `fms`)
- IAM actions: `fms:PutProtocolsList`, `fms:TagResource`

Request (`PutProtocolsListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProtocolsList` | [ProtocolsListData](shapes-1.md#protocolslistdata) | yes |  | The details of the Firewall Manager protocols list to be created. |
| `TagList` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The tags associated with the resource. |

Response (`PutProtocolsListResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProtocolsList` | [ProtocolsListData](shapes-1.md#protocolslistdata) |  | The details of the Firewall Manager protocols list. |
| `ProtocolsListArn` | string | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The Amazon Resource Name (ARN) of the protocols list. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `PutResourceSet`

- Creates the resource set.<br>An Firewall Manager resource set defines the resources to import into an Firewall Manager policy from another Amazon Web Services service.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.PutResourceSet`
- CLI: `aws fms put-resource-set`
- boto3: `put_resource_set` (client `fms`)
- IAM actions: `fms:PutResourceSet`, `fms:TagResource`

Request (`PutResourceSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceSet` | [ResourceSet](shapes-1.md#resourceset) | yes |  | Details about the resource set to be created or updated.> |
| `TagList` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | Retrieves the tags associated with the specified resource set. Tags are key:value pairs that you can use to categorize and manage your resources, for purposes like billing. For example, you might set the tag key to "customer" and the value to the customer name or ID. You can specify one or more tags to add to each Amazon Web Services resource, up to 50 tags for a resource. |

Response (`PutResourceSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceSet` | [ResourceSet](shapes-1.md#resourceset) |  | Details about the resource set. |
| `ResourceSetArn` | string | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The Amazon Resource Name (ARN) of the resource set. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `TagResource`

- Adds one or more tags to an Amazon Web Services resource.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.TagResource`
- CLI: `aws fms tag-resource`
- boto3: `tag_resource` (client `fms`)
- IAM actions: `fms:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The Amazon Resource Name (ARN) of the resource to return tags for. The Firewall Manager resources that support tagging are policies, applications lists, and protocols lists. |
| `TagList` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 | The tags to add to the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UntagResource`

- Removes one or more tags from an Amazon Web Services resource.
- HTTP: `POST /` with `X-Amz-Target: AWSFMS_20180101.UntagResource`
- CLI: `aws fms untag-resource`
- boto3: `untag_resource` (client `fms`)
- IAM actions: `fms:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The Amazon Resource Name (ARN) of the resource to return tags for. The Firewall Manager resources that support tagging are policies, applications lists, and protocols lists. |
| `TagKeys` | list<string> | yes | length 0..200 | The keys of the tags to remove from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fms/service/2018-01-01/fms-2018-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_fms.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/fms/2018-01-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/fms/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
