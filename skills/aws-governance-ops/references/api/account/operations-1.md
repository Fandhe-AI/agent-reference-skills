---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/account/service/2021-02-01/account-2021-02-01.json
---

# AWS Account operations (account)

## Signature / Usage

Operations of `account` (sdkId `Account`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AcceptPrimaryEmailUpdate`, built from the `smithy.api#http` trait; no values or body.

```http
POST /acceptPrimaryEmailUpdate HTTP/1.1
```

## Options / Props

### `AcceptPrimaryEmailUpdate`

- Accepts the request that originated from StartPrimaryEmailUpdate to update the primary email address (also known as the root user email address) for the specified account.
- HTTP: `POST /acceptPrimaryEmailUpdate` (success 200)
- CLI: `aws account accept-primary-email-update`
- boto3: `accept_primary_email_update` (client `account`)
- IAM actions: `account:AcceptPrimaryEmailUpdate`, `iam:UpdateAccountEmailAddress`

Request (`AcceptPrimaryEmailUpdateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | body | yes | pattern `^\d{12}$` | Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. To use this parameter, the caller must be an identity in the [organization's management account](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account) or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have [all features enabled](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html), and the organization must have [trusted access](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html) enabled for the Account Management service, and optionally a [delegated admin](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin) account assigned.<br>This operation can only be called from the management account or the delegated administrator account of an organization for a member account.<br>Note:<br>The management account can't specify its own `AccountId`. |
| `PrimaryEmail` | string | body | yes | length 5..64; sensitive | The new primary email address for use with the specified account. This must match the `PrimaryEmail` from the `StartPrimaryEmailUpdate` API call. |
| `Otp` | string | body | yes | pattern `^[a-zA-Z0-9]{6}$`; sensitive | The OTP code sent to the `PrimaryEmail` specified on the `StartPrimaryEmailUpdate` API call. |

Response (`AcceptPrimaryEmailUpdateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | body |  | Retrieves the status of the accepted primary email update request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAlternateContact`

- Deletes the specified alternate contact from an Amazon Web Services account.<br>For complete details about how to use the alternate contact operations, see [Update the alternate contacts for your Amazon Web Services account](https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-update-contact-alternate.html).<br>Note:<br>Before you can update the alternate contact information for an Amazon Web Services account that is managed by Organizations, you must first enable integration between Amazon Web Services Account Management and Organizations. For more information, see [Enable trusted access for Amazon Web Services Account Management](https://docs.aws.amazon.com/accounts/latest/reference/using-orgs-trusted-access.html).
- HTTP: `POST /deleteAlternateContact` (success 200)
- CLI: `aws account delete-alternate-contact`
- boto3: `delete_alternate_contact` (client `account`)
- IAM actions: `account:DeleteAlternateContact`
- Idempotent

Request (`DeleteAlternateContactRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AlternateContactType` | string | body | yes |  | Specifies which of the alternate contacts to delete. |
| `AccountId` | string | body | no | pattern `^\d{12}$` | Specifies the 12 digit account ID number of the Amazon Web Services account that you want to access or modify with this operation.<br>If you do not specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation.<br>To use this parameter, the caller must be an identity in the [organization's management account](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account) or a delegated administrator account, and the specified account ID must be a member account in the same organization. The organization must have [all features enabled](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html), and the organization must have [trusted access](https://docs.aws.amazon.com/organizations/latest/userguide/services-that-can-integrate-account.html) enabled for the Account Management service, and optionally a [delegated administrator](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin) account assigned.<br>Note:<br>The management account can't specify its own `AccountId`; it must call the operation in standalone context by not including the `AccountId` parameter.<br>To call this operation on an account that is not a member of an organization, then don't specify this parameter, and call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisableRegion`

- Disables (opts-out) a particular Region for an account.<br>Note:<br>The act of disabling a Region will remove all IAM access to any resources that reside in that Region.
- HTTP: `POST /disableRegion` (success 200)
- CLI: `aws account disable-region`
- boto3: `disable_region` (client `account`)
- IAM actions: `account:DisableRegion`

Request (`DisableRegionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | body | no | pattern `^\d{12}$` | Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. If you don't specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation. To use this parameter, the caller must be an identity in the [organization's management account](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account) or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have [all features enabled](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html), and the organization must have [trusted access](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html) enabled for the Account Management service, and optionally a [delegated admin](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin) account assigned.<br>Note:<br>The management account can't specify its own `AccountId`. It must call the operation in standalone context by not including the `AccountId` parameter.<br>To call this operation on an account that is not a member of an organization, don't specify this parameter. Instead, call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify. |
| `RegionName` | string | body | yes | length 1..50 | Specifies the Region-code for a given Region name (for example, `af-south-1`). When you disable a Region, Amazon Web Services performs actions to deactivate that Region in your account, such as destroying IAM resources in the Region. This process takes a few minutes for most accounts, but this can take several hours. You cannot enable the Region until the disabling process is fully completed. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `EnableRegion`

- Enables (opts-in) a particular Region for an account.
- HTTP: `POST /enableRegion` (success 200)
- CLI: `aws account enable-region`
- boto3: `enable_region` (client `account`)
- IAM actions: `account:EnableRegion`

Request (`EnableRegionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | body | no | pattern `^\d{12}$` | Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. If you don't specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation. To use this parameter, the caller must be an identity in the [organization's management account](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account) or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have [all features enabled](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html), and the organization must have [trusted access](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html) enabled for the Account Management service, and optionally a [delegated admin](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin) account assigned.<br>Note:<br>The management account can't specify its own `AccountId`. It must call the operation in standalone context by not including the `AccountId` parameter.<br>To call this operation on an account that is not a member of an organization, don't specify this parameter. Instead, call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify. |
| `RegionName` | string | body | yes | length 1..50 | Specifies the Region-code for a given Region name (for example, `af-south-1`). When you enable a Region, Amazon Web Services performs actions to prepare your account in that Region, such as distributing your IAM resources to the Region. This process takes a few minutes for most accounts, but it can take several hours. You cannot use the Region until this process is complete. Furthermore, you cannot disable the Region until the enabling process is fully completed. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAccountInformation`

- Retrieves information about the specified account including its account name, account ID, account creation date and time, and account state. To use this API, an IAM user or role must have the `account:GetAccountInformation` IAM permission.
- HTTP: `POST /getAccountInformation` (success 200)
- CLI: `aws account get-account-information`
- boto3: `get_account_information` (client `account`)
- IAM actions: `account:GetAccountInformation`
- Read-only

Request (`GetAccountInformationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | body | no | pattern `^\d{12}$` | Specifies the 12 digit account ID number of the Amazon Web Services account that you want to access or modify with this operation.<br>If you do not specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation.<br>To use this parameter, the caller must be an identity in the [organization's management account](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account) or a delegated administrator account, and the specified account ID must be a member account in the same organization. The organization must have [all features enabled](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html), and the organization must have [trusted access](https://docs.aws.amazon.com/organizations/latest/userguide/services-that-can-integrate-account.html) enabled for the Account Management service, and optionally a [delegated administrator](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin) account assigned.<br>Note:<br>The management account can't specify its own `AccountId`; it must call the operation in standalone context by not including the `AccountId` parameter.<br>To call this operation on an account that is not a member of an organization, then don't specify this parameter, and call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify. |

Response (`GetAccountInformationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | body | pattern `^\d{12}$` | Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. To use this parameter, the caller must be an identity in the [organization's management account](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account) or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have [all features enabled](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html), and the organization must have [trusted access](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html) enabled for the Account Management service, and optionally a [delegated admin](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin) account assigned.<br>This operation can only be called from the management account or the delegated administrator account of an organization for a member account.<br>Note:<br>The management account can't specify its own `AccountId`. |
| `AccountName` | string | body | length 1..50; pattern `^[ -;=?-~]+$`; sensitive | The name of the account. |
| `AccountCreatedDate` | timestamp | body |  | The date and time the account was created. |
| `AccountState` | string | body |  | The state of the account. Each account state represents a specific phase in the account lifecycle. Use this information to manage account access, automate workflows, or trigger actions based on account state changes.<br>Valid values: `PENDING_ACTIVATION \| ACTIVE \| SUSPENDED \| CLOSED` |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAlternateContact`

- Retrieves the specified alternate contact attached to an Amazon Web Services account.<br>For complete details about how to use the alternate contact operations, see [Update the alternate contacts for your Amazon Web Services account](https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-update-contact-alternate.html).<br>Note:<br>Before you can update the alternate contact information for an Amazon Web Services account that is managed by Organizations, you must first enable integration between Amazon Web Services Account Management and Organizations. For more information, see [Enable trusted access for Amazon Web Services Account Management](https://docs.aws.amazon.com/accounts/latest/reference/using-orgs-trusted-access.html).
- HTTP: `POST /getAlternateContact` (success 200)
- CLI: `aws account get-alternate-contact`
- boto3: `get_alternate_contact` (client `account`)
- IAM actions: `account:GetAlternateContact`
- Read-only

Request (`GetAlternateContactRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AlternateContactType` | string | body | yes |  | Specifies which alternate contact you want to retrieve. |
| `AccountId` | string | body | no | pattern `^\d{12}$` | Specifies the 12 digit account ID number of the Amazon Web Services account that you want to access or modify with this operation.<br>If you do not specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation.<br>To use this parameter, the caller must be an identity in the [organization's management account](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account) or a delegated administrator account, and the specified account ID must be a member account in the same organization. The organization must have [all features enabled](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html), and the organization must have [trusted access](https://docs.aws.amazon.com/organizations/latest/userguide/services-that-can-integrate-account.html) enabled for the Account Management service, and optionally a [delegated administrator](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin) account assigned.<br>Note:<br>The management account can't specify its own `AccountId`; it must call the operation in standalone context by not including the `AccountId` parameter.<br>To call this operation on an account that is not a member of an organization, then don't specify this parameter, and call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify. |

Response (`GetAlternateContactResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AlternateContact` | [AlternateContact](shapes-1.md#alternatecontact) | body |  | A structure that contains the details for the specified alternate contact. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetContactInformation`

- Retrieves the primary contact information of an Amazon Web Services account.<br>For complete details about how to use the primary contact operations, see [Update the primary contact for your Amazon Web Services account](https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-update-contact-primary.html).
- HTTP: `POST /getContactInformation` (success 200)
- CLI: `aws account get-contact-information`
- boto3: `get_contact_information` (client `account`)
- IAM actions: `account:GetContactInformation`
- Read-only

Request (`GetContactInformationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | body | no | pattern `^\d{12}$` | Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. If you don't specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation. To use this parameter, the caller must be an identity in the [organization's management account](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account) or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have [all features enabled](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html), and the organization must have [trusted access](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html) enabled for the Account Management service, and optionally a [delegated admin](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin) account assigned.<br>Note:<br>The management account can't specify its own `AccountId`. It must call the operation in standalone context by not including the `AccountId` parameter.<br>To call this operation on an account that is not a member of an organization, don't specify this parameter. Instead, call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify. |

Response (`GetContactInformationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContactInformation` | [ContactInformation](shapes-1.md#contactinformation) | body |  | Contains the details of the primary contact information associated with an Amazon Web Services account. |
| `VerificationStatus` | string | body |  | The verification status of the phone number in the primary contact information associated with an Amazon Web Services account. Valid values:<br>- `PENDING` – A one-time passcode has been sent and is waiting to be submitted.<br>- `VERIFIED` – The phone number has been verified.<br>- `UNVERIFIED` – The phone number has not been verified.<br>- `NOT_SUPPORTED` – Phone number verification isn't available for this account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetGovCloudAccountInformation`

- Retrieves information about the GovCloud account linked to the specified standard account (if it exists) including the GovCloud account ID and state. To use this API, an IAM user or role must have the `account:GetGovCloudAccountInformation` IAM permission.
- HTTP: `POST /getGovCloudAccountInformation` (success 200)
- CLI: `aws account get-gov-cloud-account-information`
- boto3: `get_gov_cloud_account_information` (client `account`)
- IAM actions: `account:GetGovCloudAccountInformation`
- Read-only

Request (`GetGovCloudAccountInformationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StandardAccountId` | string | body | no | pattern `^\d{12}$` | Specifies the 12 digit account ID number of the Amazon Web Services account that you want to access or modify with this operation.<br>If you do not specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation.<br>To use this parameter, the caller must be an identity in the [organization's management account](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account) or a delegated administrator account, and the specified account ID must be a member account in the same organization. The organization must have [all features enabled](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html), and the organization must have [trusted access](https://docs.aws.amazon.com/organizations/latest/userguide/services-that-can-integrate-account.html) enabled for the Account Management service, and optionally a [delegated administrator](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin) account assigned.<br>Note:<br>The management account can't specify its own `AccountId`; it must call the operation in standalone context by not including the `AccountId` parameter.<br>To call this operation on an account that is not a member of an organization, then don't specify this parameter, and call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify. |

Response (`GetGovCloudAccountInformationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GovCloudAccountId` | string | body | pattern `^\d{12}$` | The 12-digit account ID number of the linked GovCloud account. |
| `AccountState` | string | body |  | The account state of the linked GovCloud account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetPrimaryEmail`

- Retrieves the primary email address for the specified account.
- HTTP: `POST /getPrimaryEmail` (success 200)
- CLI: `aws account get-primary-email`
- boto3: `get_primary_email` (client `account`)
- IAM actions: `account:GetPrimaryEmail`
- Read-only

Request (`GetPrimaryEmailRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | body | yes | pattern `^\d{12}$` | Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. To use this parameter, the caller must be an identity in the [organization's management account](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account) or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have [all features enabled](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html), and the organization must have [trusted access](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html) enabled for the Account Management service, and optionally a [delegated admin](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin) account assigned.<br>This operation can only be called from the management account or the delegated administrator account of an organization for a member account.<br>Note:<br>The management account can't specify its own `AccountId`. |

Response (`GetPrimaryEmailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PrimaryEmail` | string | body | length 5..64; sensitive | Retrieves the primary email address associated with the specified account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetPrimaryEmailUpdateStatus`

- Retrieves the status of the most recent primary email update for the specified account. For complete details about how to update the primary email address, see [Update the primary email address for your AWS account](https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-update-root-user-email.html).
- HTTP: `POST /getPrimaryEmailUpdateStatus` (success 200)
- CLI: `aws account get-primary-email-update-status`
- boto3: `get_primary_email_update_status` (client `account`)
- IAM actions: `account:GetPrimaryEmailUpdateStatus`
- Read-only

Request (`GetPrimaryEmailUpdateStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | body | no | pattern `^\d{12}$` | Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. To use this parameter, the caller must be an identity in the [organization's management account](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account) or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have [all features enabled](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html), and the organization must have [trusted access](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html) enabled for the Account Management service, and optionally a [delegated admin](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin) account assigned.<br>This operation can only be called from the management account or the delegated administrator account of an organization for a member account.<br>Note:<br>The management account can't specify its own `AccountId`. |

Response (`GetPrimaryEmailUpdateStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | body |  | The status of the most recent primary email update request. |
| `UpdatedAt` | timestamp | body |  | The date and time that the most recent primary email update status was last changed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRegionOptStatus`

- Retrieves the opt-in status of a particular Region.
- HTTP: `POST /getRegionOptStatus` (success 200)
- CLI: `aws account get-region-opt-status`
- boto3: `get_region_opt_status` (client `account`)
- IAM actions: `account:GetRegionOptStatus`
- Read-only

Request (`GetRegionOptStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | body | no | pattern `^\d{12}$` | Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. If you don't specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation. To use this parameter, the caller must be an identity in the [organization's management account](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account) or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have [all features enabled](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html), and the organization must have [trusted access](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html) enabled for the Account Management service, and optionally a [delegated admin](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin) account assigned.<br>Note:<br>The management account can't specify its own `AccountId`. It must call the operation in standalone context by not including the `AccountId` parameter.<br>To call this operation on an account that is not a member of an organization, don't specify this parameter. Instead, call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify. |
| `RegionName` | string | body | yes | length 1..50 | Specifies the Region-code for a given Region name (for example, `af-south-1`). This function will return the status of whatever Region you pass into this parameter. |

Response (`GetRegionOptStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | body | length 1..50 | The Region code that was passed in. |
| `RegionOptStatus` | string | body |  | One of the potential statuses a Region can undergo (Enabled, Enabling, Disabled, Disabling, Enabled_By_Default). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRegions`

- Lists all the Regions for a given account and their respective opt-in statuses. Optionally, this list can be filtered by the `region-opt-status-contains` parameter.
- HTTP: `POST /listRegions` (success 200)
- CLI: `aws account list-regions`
- boto3: `list_regions` (client `account`)
- IAM actions: `account:ListRegions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Regions`
- Read-only

Request (`ListRegionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | body | no | pattern `^\d{12}$` | Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. If you don't specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation. To use this parameter, the caller must be an identity in the [organization's management account](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account) or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have [all features enabled](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html), and the organization must have [trusted access](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html) enabled for the Account Management service, and optionally a [delegated admin](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin) account assigned.<br>Note:<br>The management account can't specify its own `AccountId`. It must call the operation in standalone context by not including the `AccountId` parameter.<br>To call this operation on an account that is not a member of an organization, don't specify this parameter. Instead, call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify. |
| `MaxResults` | integer | body | no | range 1..50 | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. Do not use the `NextToken` response element directly outside of the Amazon Web Services CLI. For usage examples, see [Pagination](http://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the Amazon Web Services Command Line Interface User Guide. |
| `NextToken` | string | body | no | length ..1000 | A token used to specify where to start paginating. This is the `NextToken` from a previously truncated response. For usage examples, see [Pagination](http://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the Amazon Web Services Command Line Interface User Guide. |
| `RegionOptStatusContains` | list<string> | body | no |  | A list of Region statuses (Enabling, Enabled, Disabling, Disabled, Enabled_by_default) to use to filter the list of Regions for a given account. For example, passing in a value of ENABLING will only return a list of Regions with a Region status of ENABLING. |

Response (`ListRegionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | If there is more data to be returned, this will be populated. It should be passed into the `next-token` request parameter of `list-regions`. |
| `Regions` | list<[Region](shapes-1.md#region)> | body |  | This is a list of Regions for a given account, or if the filtered parameter was used, a list of Regions that match the filter criteria set in the `filter` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutAccountName`

- Updates the account name of the specified account. To use this API, IAM principals must have the `account:PutAccountName` IAM permission.
- HTTP: `POST /putAccountName` (success 200)
- CLI: `aws account put-account-name`
- boto3: `put_account_name` (client `account`)
- IAM actions: `account:PutAccountName`, `iam:UpdateAccountName`
- Idempotent

Request (`PutAccountNameRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountName` | string | body | yes | length 1..50; pattern `^[ -;=?-~]+$`; sensitive | The name of the account. |
| `AccountId` | string | body | no | pattern `^\d{12}$` | Specifies the 12 digit account ID number of the Amazon Web Services account that you want to access or modify with this operation.<br>If you do not specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation.<br>To use this parameter, the caller must be an identity in the [organization's management account](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account) or a delegated administrator account, and the specified account ID must be a member account in the same organization. The organization must have [all features enabled](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html), and the organization must have [trusted access](https://docs.aws.amazon.com/organizations/latest/userguide/services-that-can-integrate-account.html) enabled for the Account Management service, and optionally a [delegated administrator](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin) account assigned.<br>Note:<br>The management account can't specify its own `AccountId`; it must call the operation in standalone context by not including the `AccountId` parameter.<br>To call this operation on an account that is not a member of an organization, then don't specify this parameter, and call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutAlternateContact`

- Modifies the specified alternate contact attached to an Amazon Web Services account.<br>For complete details about how to use the alternate contact operations, see [Update the alternate contacts for your Amazon Web Services account](https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-update-contact-alternate.html).<br>Note:<br>Before you can update the alternate contact information for an Amazon Web Services account that is managed by Organizations, you must first enable integration between Amazon Web Services Account Management and Organizations. For more information, see [Enable trusted access for Amazon Web Services Account Management](https://docs.aws.amazon.com/accounts/latest/reference/using-orgs-trusted-access.html).
- HTTP: `POST /putAlternateContact` (success 200)
- CLI: `aws account put-alternate-contact`
- boto3: `put_alternate_contact` (client `account`)
- IAM actions: `account:PutAlternateContact`
- Idempotent

Request (`PutAlternateContactRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..64; sensitive | Specifies a name for the alternate contact. |
| `Title` | string | body | yes | length 1..50; sensitive | Specifies a title for the alternate contact. |
| `EmailAddress` | string | body | yes | length 1..254; pattern `^[\s]*[\w+=.#\|!&-]+@[\w.-]+\.[\w]+[\s]*$`; sensitive | Specifies an email address for the alternate contact. |
| `PhoneNumber` | string | body | yes | length 1..25; pattern `^[\s0-9()+-]+$`; sensitive | Specifies a phone number for the alternate contact. |
| `AlternateContactType` | string | body | yes |  | Specifies which alternate contact you want to create or update. |
| `AccountId` | string | body | no | pattern `^\d{12}$` | Specifies the 12 digit account ID number of the Amazon Web Services account that you want to access or modify with this operation.<br>If you do not specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation.<br>To use this parameter, the caller must be an identity in the [organization's management account](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account) or a delegated administrator account, and the specified account ID must be a member account in the same organization. The organization must have [all features enabled](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html), and the organization must have [trusted access](https://docs.aws.amazon.com/organizations/latest/userguide/services-that-can-integrate-account.html) enabled for the Account Management service, and optionally a [delegated administrator](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin) account assigned.<br>Note:<br>The management account can't specify its own `AccountId`; it must call the operation in standalone context by not including the `AccountId` parameter.<br>To call this operation on an account that is not a member of an organization, then don't specify this parameter, and call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutContactInformation`

- Updates the primary contact information of an Amazon Web Services account.<br>For complete details about how to use the primary contact operations, see [Update the primary contact for your Amazon Web Services account](https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-update-contact-primary.html).
- HTTP: `POST /putContactInformation` (success 200)
- CLI: `aws account put-contact-information`
- boto3: `put_contact_information` (client `account`)
- IAM actions: `account:PutContactInformation`
- Idempotent

Request (`PutContactInformationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContactInformation` | [ContactInformation](shapes-1.md#contactinformation) | body | yes |  | Contains the details of the primary contact information associated with an Amazon Web Services account. |
| `AccountId` | string | body | no | pattern `^\d{12}$` | Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. If you don't specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation. To use this parameter, the caller must be an identity in the [organization's management account](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account) or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have [all features enabled](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html), and the organization must have [trusted access](https://docs.aws.amazon.com/organizations/latest/userguide/services-that-can-integrate-account.html) enabled for the Account Management service, and optionally a [delegated administrator](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin) account assigned.<br>Note:<br>The management account can't specify its own `AccountId`. It must call the operation in standalone context by not including the `AccountId` parameter.<br>To call this operation on an account that is not a member of an organization, don't specify this parameter. Instead, call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `SendPhoneNumberVerification`

- Sends a one-time passcode to the phone number in the primary contact information of an Amazon Web Services account. Use VerifyPhoneNumber to submit the passcode and complete the verification.<br>For complete details about how to use the primary contact operations, see [Update the primary contact for your Amazon Web Services account](https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-update-contact-primary.html).
- HTTP: `POST /sendPhoneNumberVerification` (success 200)
- CLI: `aws account send-phone-number-verification`
- boto3: `send_phone_number_verification` (client `account`)
- IAM actions: `account:SendPhoneNumberVerification`

Request (`SendPhoneNumberVerificationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | body | no | pattern `^\d{12}$` | Specifies the 12 digit account ID number of the Amazon Web Services account that you want to access or modify with this operation.<br>If you do not specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation.<br>To use this parameter, the caller must be an identity in the [organization's management account](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account) or a delegated administrator account, and the specified account ID must be a member account in the same organization. The organization must have [all features enabled](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html), and the organization must have [trusted access](https://docs.aws.amazon.com/organizations/latest/userguide/services-that-can-integrate-account.html) enabled for the Account Management service, and optionally a [delegated administrator](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin) account assigned.<br>Note:<br>The management account can't specify its own `AccountId`; it must call the operation in standalone context by not including the `AccountId` parameter.<br>To call this operation on an account that is not a member of an organization, then don't specify this parameter, and call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify. |

Response (`SendPhoneNumberVerificationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | body |  | The verification status of the phone number in the primary contact information after the one-time passcode is sent. Valid values:<br>- `PENDING` – A one-time passcode has been sent and is waiting to be submitted.<br>- `VERIFIED` – The phone number has been verified.<br>- `UNVERIFIED` – The phone number has not been verified.<br>- `NOT_SUPPORTED` – Phone number verification isn't available for this account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartPrimaryEmailUpdate`

- Starts the process to update the primary email address for the specified account.
- HTTP: `POST /startPrimaryEmailUpdate` (success 200)
- CLI: `aws account start-primary-email-update`
- boto3: `start_primary_email_update` (client `account`)
- IAM actions: `account:StartPrimaryEmailUpdate`, `iam:UpdateAccountEmailAddress`

Request (`StartPrimaryEmailUpdateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | body | yes | pattern `^\d{12}$` | Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. To use this parameter, the caller must be an identity in the [organization's management account](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account) or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have [all features enabled](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html), and the organization must have [trusted access](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html) enabled for the Account Management service, and optionally a [delegated admin](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin) account assigned.<br>This operation can only be called from the management account or the delegated administrator account of an organization for a member account.<br>Note:<br>The management account can't specify its own `AccountId`. |
| `PrimaryEmail` | string | body | yes | length 5..64; sensitive | The new primary email address (also known as the root user email address) to use in the specified account. |

Response (`StartPrimaryEmailUpdateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | body |  | The status of the primary email update request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `VerifyPhoneNumber`

- Verifies the phone number in the primary contact information of an Amazon Web Services account by submitting the one-time passcode that SendPhoneNumberVerification sent to that phone number.<br>For complete details about how to use the primary contact operations, see [Update the primary contact for your Amazon Web Services account](https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-update-contact-primary.html).
- HTTP: `POST /verifyPhoneNumber` (success 200)
- CLI: `aws account verify-phone-number`
- boto3: `verify_phone_number` (client `account`)
- IAM actions: `account:VerifyPhoneNumber`

Request (`VerifyPhoneNumberRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | body | no | pattern `^\d{12}$` | Specifies the 12 digit account ID number of the Amazon Web Services account that you want to access or modify with this operation.<br>If you do not specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation.<br>To use this parameter, the caller must be an identity in the [organization's management account](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account) or a delegated administrator account, and the specified account ID must be a member account in the same organization. The organization must have [all features enabled](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html), and the organization must have [trusted access](https://docs.aws.amazon.com/organizations/latest/userguide/services-that-can-integrate-account.html) enabled for the Account Management service, and optionally a [delegated administrator](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin) account assigned.<br>Note:<br>The management account can't specify its own `AccountId`; it must call the operation in standalone context by not including the `AccountId` parameter.<br>To call this operation on an account that is not a member of an organization, then don't specify this parameter, and call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify. |
| `Otp` | string | body | yes | pattern `^[a-zA-Z0-9]{6}$`; sensitive | The one-time passcode sent to the phone number in the primary contact information by the `SendPhoneNumberVerification` operation. |

Response (`VerifyPhoneNumberResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | body |  | The verification status of the phone number in the primary contact information after the submitted one-time passcode is evaluated. Valid values:<br>- `PENDING` – A one-time passcode has been sent and is waiting to be submitted.<br>- `VERIFIED` – The phone number has been verified.<br>- `UNVERIFIED` – The phone number has not been verified.<br>- `NOT_SUPPORTED` – Phone number verification isn't available for this account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/account/service/2021-02-01/account-2021-02-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_account.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/account/2021-02-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/account/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
