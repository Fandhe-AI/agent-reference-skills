---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/organizations/service/2016-11-28/organizations-2016-11-28.json
---

# AWS Organizations data types (organizations)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `organizations`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/organizations/service/2016-11-28/organizations-2016-11-28.json#L1619-L1629 (shape `AccessDeniedForDependencyExceptionReason`, lines 1619-1629 of the model file, verbatim):

```json
    "com.amazonaws.organizations#AccessDeniedForDependencyExceptionReason": {
      "type": "enum",
      "members": {
        "ACCESS_DENIED_DURING_CREATE_SERVICE_LINKED_ROLE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "ACCESS_DENIED_DURING_CREATE_SERVICE_LINKED_ROLE"
          }
        }
      }
    },
```

## Options / Props

### AWSOrganizationsNotInUseException

- Kind: structure (error, client, HTTP 404)
- Your account isn't a member of an organization. To make this request, you must use the credentials of an account that belongs to an organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see [Access Management](https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html) in the IAM User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AccessDeniedForDependencyException

- Kind: structure (error, client, HTTP 403)
- The operation that you attempted requires you to have the `iam:CreateServiceLinkedRole` for `organizations.amazonaws.com` permission so that Organizations can create the required service-linked role. You don't have that permission.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Reason` | [AccessDeniedForDependencyExceptionReason](shapes-1.md#accessdeniedfordependencyexceptionreason) | no |  |  |

### AccessDeniedForDependencyExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `ACCESS_DENIED_DURING_CREATE_SERVICE_LINKED_ROLE` |  |

### Account

- Kind: structure
- Contains information about an Amazon Web Services account that is a member of an organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 0..12; pattern `^\d{12}$` | The unique identifier (ID) of the account.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for an account ID string requires exactly 12 digits. |
| `Arn` | string | no | pattern `^arn:aws:organizations::\d{12}:account\/o-[a-z0-9]{10,32}\/\d{12}$` | The Amazon Resource Name (ARN) of the account.<br>For more information about ARNs in Organizations, see [ARN Formats Supported by Organizations](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsorganizations.html#awsorganizations-resources-for-iam-policies) in the Amazon Web Services Service Authorization Reference. |
| `Email` | string | no | length 6..64; pattern `^[^\s@]+@[^\s@]+\.[^\s@]+$`; sensitive | The email address associated with the Amazon Web Services account.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for this parameter is a string of characters that represents a standard internet email address. |
| `Name` | string | no | length 1..128; pattern `^[\s\S]*$`; sensitive | The friendly name of the account.<br>The [regex pattern](http://wikipedia.org/wiki/regex) that is used to validate this parameter is a string of any of the characters in the ASCII character range. |
| `Status` | [AccountStatus](shapes-1.md#accountstatus) | no |  | The status of the account in the organization.<br>Important:<br>The `Status` parameter in the `Account` object will be retired on September 9, 2026. Although both the account `State` and account `Status` parameters are currently available in the Organizations APIs (`DescribeAccount`, `ListAccounts`, `ListAccountsForParent`), we recommend that you update your scripts or other code to use the `State` parameter instead of `Status` before September 9, 2026. |
| `State` | [AccountState](shapes-1.md#accountstate) | no |  | Each state represents a specific phase in the account lifecycle. Use this information to manage account access, automate workflows, or trigger actions based on account state changes.<br>For more information about account states and their implications, see [Monitor the state of your Amazon Web Services accounts](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_account_state.html) in the Organizations User Guide. |
| `Paths` | list<string> | no |  | The paths in the organization where the account exists. |
| `JoinedMethod` | [AccountJoinedMethod](shapes-1.md#accountjoinedmethod) | no |  | The method by which the account joined the organization. |
| `JoinedTimestamp` | timestamp | no |  | The date the account became a part of the organization. |

### AccountAlreadyClosedException

- Kind: structure (error, client, HTTP 409)
- You attempted to close an account that is already closed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AccountAlreadyRegisteredException

- Kind: structure (error, client, HTTP 409)
- The specified account is already a delegated administrator for this Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AccountJoinedMethod

- Kind: enum

| Value | Description |
|---|---|
| `INVITED` |  |
| `CREATED` |  |

### AccountNotFoundException

- Kind: structure (error, client, HTTP 404)
- We can't find an Amazon Web Services account with the `AccountId` that you specified, or the account whose credentials you used to make this request isn't a member of an organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AccountNotRegisteredException

- Kind: structure (error, client, HTTP 409)
- The specified account is not a delegated administrator for this Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AccountOwnerNotVerifiedException

- Kind: structure (error, client, HTTP 403)
- You can't invite an existing account to your organization until you verify that you own the email address associated with the management account. For more information, see [Email address verification](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_create.html#about-email-verification) in the Organizations User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AccountState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_ACTIVATION` |  |
| `ACTIVE` |  |
| `SUSPENDED` |  |
| `PENDING_CLOSURE` |  |
| `CLOSED` |  |

### AccountStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `SUSPENDED` |  |
| `PENDING_CLOSURE` |  |

### ActionType

- Kind: enum

| Value | Description |
|---|---|
| `INVITE` |  |
| `ENABLE_ALL_FEATURES` |  |
| `APPROVE_ALL_FEATURES` |  |
| `ADD_ORGANIZATIONS_SERVICE_LINKED_ROLE` |  |
| `TRANSFER_RESPONSIBILITY` |  |

### AlreadyInOrganizationException

- Kind: structure (error, client, HTTP 409)
- This account is already a member of an organization. An account can belong to only one organization at a time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Child

- Kind: structure
- Contains a list of child entities, either OUs or accounts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 0..100; pattern `^(\d{12})\|(ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | The unique identifier (ID) of this child entity.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for a child ID string requires one of the following:<br>- Account - A string that consists of exactly 12 digits.<br>- Organizational unit (OU) - A string that begins with "ou-" followed by from 4 to 32 lowercase letters or digits (the ID of the root that contains the OU). This string is followed by a second "-" dash and from 8 to 32 additional lowercase letters or digits. |
| `Type` | [ChildType](shapes-1.md#childtype) | no |  | The type of this child entity. |

### ChildNotFoundException

- Kind: structure (error, client, HTTP 404)
- We can't find an organizational unit (OU) or Amazon Web Services account with the `ChildId` that you specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ChildType

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT` |  |
| `ORGANIZATIONAL_UNIT` |  |

### ConcurrentModificationException

- Kind: structure (error, client, HTTP 409)
- The target of the operation is currently being modified by a different request. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request failed because it conflicts with the current state of the specified resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ConstraintViolationException

- Kind: structure (error, client, HTTP 409)
- Performing this operation violates a minimum or maximum value limit. For example, attempting to remove the last service control policy (SCP) from an OU or root, inviting or creating too many accounts to the organization, or attaching too many policies to an account, OU, or root. This exception includes a reason that contains additional information about the violated limit:<br>Note:<br>Some of the reasons in the following list might not be applicable to this specific API or operation.<br>- ACCOUNT_CANNOT_LEAVE_ORGANIZATION: You attempted to remove the management account from the organization. You can't remove the management account. Instead, after you remove all member accounts, delete the organization itself.<br>- ACCOUNT_CANNOT_LEAVE_WITHOUT_PHONE_VERIFICATION: You attempted to remove an account from the organization that doesn't yet have enough information to exist as a standalone account. This account requires you to first complete phone verification. Follow the steps at [Removing a member account from your organization](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_remove.html#orgs_manage_accounts_remove-from-master) in the Organizations User Guide.<br>- ACCOUNT_CREATION_RATE_LIMIT_EXCEEDED: You attempted to exceed the number of accounts that can be in progress at a time.<br>- ACCOUNT_CREATION_NOT_COMPLETE: Your account setup isn't complete or your account isn't fully active. You must complete the account setup before you create an organization.<br>- ACCOUNT_NOT_ACTIVE_FOR_TRANSFER_RESPONSIBILITY: Your account setup isn't complete or your account isn't fully active to invite or accept a Billing Transfer invitation.<br>- ACTIVE_RESPONSIBILITY_TRANSFER_PROCESS: You cannot delete organization due to an ongoing responsibility transfer process. For example, a pending invitation or an in-progress transfer. To delete the organization, you must resolve the current transfer process.<br>- ACCOUNT_NUMBER_LIMIT_EXCEEDED: You attempted to exceed the limit on the number of accounts in an organization. If you need more accounts, contact [Amazon Web Services Support](https://console.aws.amazon.com/support/home#/) to request an increase in your limit.<br>Or the number of invitations that you tried to send would cause you to exceed the limit of accounts in your organization. Send fewer invitations or contact Amazon Web Services Support to request an increase in the number of accounts.<br>Note:<br>Deleted and closed accounts still count toward your limit.<br>Important:<br>If you get this exception when running a command immediately after creating the organization, wait one hour and try again. After an hour, if the command continues to fail with this error, contact [Amazon Web Services Support](https://console.aws.amazon.com/support/home#/).<br>- ALL_FEATURES_MIGRATION_ORGANIZATION_SIZE_LIMIT_EXCEEDED: Your organization has more than 5000 accounts, and you can only use the standard migration process for organizations with less than 5000 accounts. Use the assisted migration process to enable all features mode, or create a support case for assistance if you are unable to use assisted migration.<br>- CANNOT_REGISTER_SUSPENDED_ACCOUNT_AS_DELEGATED_ADMINISTRATOR: You cannot register a suspended account as a delegated administrator.<br>- CANNOT_REGISTER_MASTER_AS_DELEGATED_ADMINISTRATOR: You attempted to register the management account of the organization as a delegated administrator for an Amazon Web Services service integrated with Organizations. You can designate only a member account as a delegated administrator.<br>- CANNOT_CLOSE_MANAGEMENT_ACCOUNT: You attempted to close the management account. To close the management account for the organization, you must first either remove or close all member accounts in the organization. Follow standard account closure process using root credentials.​<br>- CANNOT_REMOVE_DELEGATED_ADMINISTRATOR_FROM_ORG: You attempted to remove an account that is registered as a delegated administrator for a service integrated with your organization. To complete this operation, you must first deregister this account as a delegated administrator.<br>- CLOSE_ACCOUNT_QUOTA_EXCEEDED: You have exceeded close account quota for the past 30 days.<br>- CLOSE_ACCOUNT_REQUESTS_LIMIT_EXCEEDED: You attempted to exceed the number of accounts that you can close at a time. ​<br>- CREATE_ORGANIZATION_IN_BILLING_MODE_UNSUPPORTED_REGION: To create an organization in the specified region, you must enable all features mode.<br>- DELEGATED_ADMINISTRATOR_EXISTS_FOR_THIS_SERVICE: You attempted to register an Amazon Web Services account as a delegated administrator for an Amazon Web Services service that already has a delegated administrator. To complete this operation, you must first deregister any existing delegated administrators for this service.<br>- EMAIL_VERIFICATION_CODE_EXPIRED: The email verification code is only valid for a limited period of time. You must resubmit the request and generate a new verification code.<br>- HANDSHAKE_RATE_LIMIT_EXCEEDED: You attempted to exceed the number of handshakes that you can send in one day.<br>- INVALID_PAYMENT_INSTRUMENT: You cannot remove an account because no supported payment method is associated with the account. Amazon Web Services does not support cards issued by financial institutions in Russia or Belarus. For more information, see [Managing your Amazon Web Services payments](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/manage-general.html).<br>- INVALID_RESOURCE_STATE: The resource isn't in a valid state for this request. For example, you can't request a one-time passcode for a handshake that isn't in the OPEN state.<br>- MASTER_ACCOUNT_ADDRESS_DOES_NOT_MATCH_MARKETPLACE: To create an account in this organization, you first must migrate the organization's management account to the marketplace that corresponds to the management account's address. All accounts in an organization must be associated with the same marketplace.<br>- MASTER_ACCOUNT_MISSING_BUSINESS_LICENSE: Applies only to the Amazon Web Services Regions in China. To create an organization, the master must have a valid business license. For more information, contact customer support.<br>- MASTER_ACCOUNT_MISSING_CONTACT_INFO: To complete this operation, you must first provide a valid contact address and phone number for the management account. Then try the operation again.<br>- MASTER_ACCOUNT_NOT_GOVCLOUD_ENABLED: To complete this operation, the management account must have an associated account in the Amazon Web Services GovCloud (US-West) Region. For more information, see [Organizations](https://docs.aws.amazon.com/govcloud-us/latest/UserGuide/govcloud-organizations.html) in the Amazon Web Services GovCloud User Guide.<br>- MASTER_ACCOUNT_PAYMENT_INSTRUMENT_REQUIRED: To create an organization with this management account, you first must associate a valid payment instrument, such as a credit card, with the account. For more information, see [Considerations before removing an account from an organization](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_account-before-remove.html) in the Organizations User Guide.<br>- MAX_DELEGATED_ADMINISTRATORS_FOR_SERVICE_LIMIT_EXCEEDED: You attempted to register more delegated administrators than allowed for the service principal.<br>- MAX_POLICY_TYPE_ATTACHMENT_LIMIT_EXCEEDED: You attempted to exceed the number of policies of a certain type that can be attached to an entity at one time.<br>- MAX_TAG_LIMIT_EXCEEDED: You have exceeded the number of tags allowed on this resource.<br>- MEMBER_ACCOUNT_PAYMENT_INSTRUMENT_REQUIRED: To complete this operation with this member account, you first must associate a valid payment instrument, such as a credit card, with the account. For more information, see [Considerations before removing an account from an organization](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_account-before-remove.html) in the Organizations User Guide.<br>- MIN_POLICY_TYPE_ATTACHMENT_LIMIT_EXCEEDED: You attempted to detach a policy from an entity that would cause the entity to have fewer than the minimum number of policies of a certain type required.<br>- ONE_TIME_PASSCODE_ATTEMPTS_EXCEEDED: Too many incorrect one-time passcode attempts. Request a new passcode with `ResendOneTimePasscode`, and then try again.<br>- ONE_TIME_PASSCODE_EXPIRED: The one-time passcode expired. A passcode is valid for 15 minutes. Request a new passcode with `ResendOneTimePasscode`, and then try again.<br>- ONE_TIME_PASSCODE_INVALID: The one-time passcode doesn't match. Check the passcode in the most recent email, and then try again.<br>- ONE_TIME_PASSCODE_NOT_APPLICABLE: One-time passcodes don't apply to this resource.<br>- ONE_TIME_PASSCODE_REQUIRED: This operation requires a one-time passcode. In the `OneTimePasscode` parameter, specify the passcode that we sent to the primary email address of the account.<br>- ONE_TIME_PASSCODE_RESEND_LIMIT_EXCEEDED: You requested the maximum number of new one-time passcodes for this resource. For next steps, see the Organizations User Guide.<br>- ORGANIZATION_NOT_IN_ALL_FEATURES_MODE: You attempted to perform an operation that requires the organization to be configured to support all features. An organization that supports only consolidated billing features can't perform this operation.<br>- OU_DEPTH_LIMIT_EXCEEDED: You attempted to create an OU tree that is too many levels deep.<br>- OU_NUMBER_LIMIT_EXCEEDED: You attempted to exceed the number of OUs that you can have in an organization.<br>- POLICY_CONTENT_LIMIT_EXCEEDED: You attempted to create a policy that is larger than the maximum size.<br>- POLICY_NUMBER_LIMIT_EXCEEDED: You attempted to exceed the number of policies that you can have in an organization.<br>- POLICY_TYPE_ENABLED_FOR_THIS_SERVICE: You attempted to disable service access before you disabled the policy type (for example, SECURITYHUB_POLICY). To complete this operation, you must first disable the policy type.<br>- RESPONSIBILITY_TRANSFER_MAX_INBOUND_QUOTA_VIOLATION: You have exceeded your inbound transfers limit.<br>- RESPONSIBILITY_TRANSFER_MAX_LEVEL_VIOLATION: You have exceeded the maximum length of your transfer chain.<br>- RESPONSIBILITY_TRANSFER_MAX_OUTBOUND_QUOTA_VIOLATION: You have exceeded your outbound transfers limit.<br>- RESPONSIBILITY_TRANSFER_MAX_TRANSFERS_QUOTA_VIOLATION: You have exceeded the maximum number of inbound transfers allowed in a transfer chain.<br>- SERVICE_ACCESS_NOT_ENABLED:<br>- You attempted to register a delegated administrator before you enabled service access. Call the `EnableAWSServiceAccess` API first.<br>- You attempted to enable a policy type before you enabled service access. Call the `EnableAWSServiceAccess` API first.<br>- TAG_POLICY_VIOLATION: You attempted to create or update a resource with tags that are not compliant with the tag policy requirements for this account.<br>- TRANSFER_RESPONSIBILITY_SOURCE_DELETION_IN_PROGRESS: The source organization cannot accept this transfer invitation because it is marked for deletion.<br>- TRANSFER_RESPONSIBILITY_TARGET_DELETION_IN_PROGRESS: The source organization cannot accept this transfer invitation because target organization is marked for deletion.<br>- TRANSFER_RESPONSIBILITY_UPDATE_NOT_ALLOWED: You cannot update this transfer because it is no longer active. Transfers that have been withdrawn, declined, expired, or cancelled cannot be modified.<br>- UNMET_BILLING_PREREQUISITE: Your current billing configuration is unsupported. Contact Amazon Web Services Support for assistance.<br>- UNSUPPORTED_PRICING: Ineligible for Billing Transfer. Your organization is subject to a pricing agreement with Amazon Web Services that Billing Transfer does not support.<br>- WAIT_PERIOD_ACTIVE: After you create an Amazon Web Services account, you must wait until at least four days after the account was created. Invited accounts aren't subject to this waiting period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Reason` | [ConstraintViolationExceptionReason](shapes-1.md#constraintviolationexceptionreason) | no |  |  |

### ConstraintViolationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT_NUMBER_LIMIT_EXCEEDED` |  |
| `HANDSHAKE_RATE_LIMIT_EXCEEDED` |  |
| `OU_NUMBER_LIMIT_EXCEEDED` |  |
| `OU_DEPTH_LIMIT_EXCEEDED` |  |
| `POLICY_NUMBER_LIMIT_EXCEEDED` |  |
| `POLICY_CONTENT_LIMIT_EXCEEDED` |  |
| `MAX_POLICY_TYPE_ATTACHMENT_LIMIT_EXCEEDED` |  |
| `MIN_POLICY_TYPE_ATTACHMENT_LIMIT_EXCEEDED` |  |
| `ACCOUNT_CANNOT_LEAVE_ORGANIZATION` |  |
| `ACCOUNT_CANNOT_LEAVE_WITHOUT_EULA` |  |
| `ACCOUNT_CANNOT_LEAVE_WITHOUT_PHONE_VERIFICATION` |  |
| `MASTER_ACCOUNT_PAYMENT_INSTRUMENT_REQUIRED` |  |
| `MEMBER_ACCOUNT_PAYMENT_INSTRUMENT_REQUIRED` |  |
| `ACCOUNT_CREATION_RATE_LIMIT_EXCEEDED` |  |
| `MASTER_ACCOUNT_ADDRESS_DOES_NOT_MATCH_MARKETPLACE` |  |
| `MASTER_ACCOUNT_MISSING_CONTACT_INFO` |  |
| `MASTER_ACCOUNT_NOT_GOVCLOUD_ENABLED` |  |
| `ORGANIZATION_NOT_IN_ALL_FEATURES_MODE` |  |
| `CREATE_ORGANIZATION_IN_BILLING_MODE_UNSUPPORTED_REGION` |  |
| `EMAIL_VERIFICATION_CODE_EXPIRED` |  |
| `WAIT_PERIOD_ACTIVE` |  |
| `MAX_TAG_LIMIT_EXCEEDED` |  |
| `TAG_POLICY_VIOLATION` |  |
| `MAX_DELEGATED_ADMINISTRATORS_FOR_SERVICE_LIMIT_EXCEEDED` |  |
| `CANNOT_REGISTER_MASTER_AS_DELEGATED_ADMINISTRATOR` |  |
| `CANNOT_REMOVE_DELEGATED_ADMINISTRATOR_FROM_ORG` |  |
| `DELEGATED_ADMINISTRATOR_EXISTS_FOR_THIS_SERVICE` |  |
| `POLICY_TYPE_ENABLED_FOR_THIS_SERVICE` |  |
| `MASTER_ACCOUNT_MISSING_BUSINESS_LICENSE` |  |
| `CANNOT_CLOSE_MANAGEMENT_ACCOUNT` |  |
| `CLOSE_ACCOUNT_QUOTA_EXCEEDED` |  |
| `CLOSE_ACCOUNT_REQUESTS_LIMIT_EXCEEDED` |  |
| `SERVICE_ACCESS_NOT_ENABLED` |  |
| `INVALID_PAYMENT_INSTRUMENT` |  |
| `ACCOUNT_CREATION_NOT_COMPLETE` |  |
| `CANNOT_REGISTER_SUSPENDED_ACCOUNT_AS_DELEGATED_ADMINISTRATOR` |  |
| `ALL_FEATURES_MIGRATION_ORGANIZATION_SIZE_LIMIT_EXCEEDED` |  |
| `RESPONSIBILITY_TRANSFER_MAX_LEVEL_VIOLATION` |  |
| `RESPONSIBILITY_TRANSFER_MAX_INBOUND_QUOTA_VIOLATION` |  |
| `RESPONSIBILITY_TRANSFER_MAX_OUTBOUND_QUOTA_VIOLATION` |  |
| `RESPONSIBILITY_TRANSFER_MAX_TRANSFERS_QUOTA_VIOLATION` |  |
| `ACTIVE_RESPONSIBILITY_TRANSFER_PROCESS` |  |
| `TRANSFER_RESPONSIBILITY_TARGET_DELETION_IN_PROGRESS` |  |
| `TRANSFER_RESPONSIBILITY_SOURCE_DELETION_IN_PROGRESS` |  |
| `UNSUPPORTED_PRICING` |  |
| `UNMET_BILLING_PREREQUISITE` |  |
| `ACCOUNT_NOT_ACTIVE_FOR_TRANSFER_RESPONSIBILITY` |  |
| `TRANSFER_RESPONSIBILITY_UPDATE_NOT_ALLOWED` |  |
| `ONE_TIME_PASSCODE_NOT_APPLICABLE` |  |
| `ONE_TIME_PASSCODE_RESEND_LIMIT_EXCEEDED` |  |
| `INVALID_RESOURCE_STATE` |  |
| `ONE_TIME_PASSCODE_REQUIRED` |  |
| `ONE_TIME_PASSCODE_INVALID` |  |
| `ONE_TIME_PASSCODE_EXPIRED` |  |
| `ONE_TIME_PASSCODE_ATTEMPTS_EXCEEDED` |  |

### CreateAccountFailureReason

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT_LIMIT_EXCEEDED` |  |
| `EMAIL_ALREADY_EXISTS` |  |
| `INVALID_ADDRESS` |  |
| `INVALID_EMAIL` |  |
| `CONCURRENT_ACCOUNT_MODIFICATION` |  |
| `INTERNAL_FAILURE` |  |
| `GOVCLOUD_ACCOUNT_ALREADY_EXISTS` |  |
| `MISSING_BUSINESS_VALIDATION` |  |
| `FAILED_BUSINESS_VALIDATION` |  |
| `PENDING_BUSINESS_VALIDATION` |  |
| `INVALID_IDENTITY_FOR_BUSINESS_VALIDATION` |  |
| `UNKNOWN_BUSINESS_VALIDATION` |  |
| `MISSING_PAYMENT_INSTRUMENT` |  |
| `INVALID_PAYMENT_INSTRUMENT` |  |
| `UPDATE_EXISTING_RESOURCE_POLICY_WITH_TAGS_NOT_SUPPORTED` |  |

### CreateAccountState

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |

### CreateAccountStatus

- Kind: structure
- Contains the status about a CreateAccount or CreateGovCloudAccount request to create an Amazon Web Services account or an Amazon Web Services GovCloud (US) account in an organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 0..36; pattern `^car-[a-z0-9]{8,32}$` | The unique identifier (ID) that references this request. You get this value from the response of the initial CreateAccount request to create the account.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for a create account request ID string requires "car-" followed by from 8 to 32 lowercase letters or digits. |
| `AccountName` | string | no | length 1..50; pattern `^[\u0020-\u007E]+$`; sensitive | The account name given to the account when it was created. |
| `State` | [CreateAccountState](shapes-1.md#createaccountstate) | no |  | The status of the asynchronous request to create an Amazon Web Services account. |
| `RequestedTimestamp` | timestamp | no |  | The date and time that the request was made for the account creation. |
| `CompletedTimestamp` | timestamp | no |  | The date and time that the account was created and the request completed. |
| `AccountId` | string | no | length 0..12; pattern `^\d{12}$` | If the account was created successfully, the unique identifier (ID) of the new account.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for an account ID string requires exactly 12 digits. |
| `GovCloudAccountId` | string | no | length 0..12; pattern `^\d{12}$` | If the account was created successfully, the ID for the new account in the Amazon Web Services GovCloud (US) Region. |
| `FailureReason` | [CreateAccountFailureReason](shapes-1.md#createaccountfailurereason) | no |  | If the request failed, a description of the reason for the failure.<br>- ACCOUNT_LIMIT_EXCEEDED: The account couldn't be created because you reached the limit on the number of accounts in your organization.<br>- CONCURRENT_ACCOUNT_MODIFICATION: You already submitted a request with the same information.<br>- EMAIL_ALREADY_EXISTS: The account could not be created because another Amazon Web Services account with that email address already exists.<br>- FAILED_BUSINESS_VALIDATION: The Amazon Web Services account that owns your organization failed to receive business license validation.<br>- GOVCLOUD_ACCOUNT_ALREADY_EXISTS: The account in the Amazon Web Services GovCloud (US) Region could not be created because this Region already includes an account with that email address.<br>- IDENTITY_INVALID_BUSINESS_VALIDATION: The Amazon Web Services account that owns your organization can't complete business license validation because it doesn't have valid identity data.<br>- INVALID_ADDRESS: The account could not be created because the address you provided is not valid.<br>- INVALID_EMAIL: The account could not be created because the email address you provided is not valid.<br>- INVALID_PAYMENT_INSTRUMENT: The Amazon Web Services account that owns your organization does not have a supported payment method associated with the account. Amazon Web Services does not support cards issued by financial institutions in Russia or Belarus. For more information, see [Managing your Amazon Web Services payments](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/manage-general.html).<br>- INTERNAL_FAILURE: The account could not be created because of an internal failure. Try again later. If the problem persists, contact Amazon Web Services Customer Support.<br>- MISSING_BUSINESS_VALIDATION: The Amazon Web Services account that owns your organization has not received Business Validation.<br>- MISSING_PAYMENT_INSTRUMENT: You must configure the management account with a valid payment method, such as a credit card.<br>- PENDING_BUSINESS_VALIDATION: The Amazon Web Services account that owns your organization is still in the process of completing business license validation.<br>- UNKNOWN_BUSINESS_VALIDATION: The Amazon Web Services account that owns your organization has an unknown issue with business license validation. |

### CreateAccountStatusNotFoundException

- Kind: structure (error, client, HTTP 404)
- We can't find an create account request with the `CreateAccountRequestId` that you specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DelegatedAdministrator

- Kind: structure
- Contains information about the delegated administrator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 0..12; pattern `^\d{12}$` | The unique identifier (ID) of the delegated administrator's account. |
| `Arn` | string | no | pattern `^arn:aws:organizations::\d{12}:account\/o-[a-z0-9]{10,32}\/\d{12}$` | The Amazon Resource Name (ARN) of the delegated administrator's account. |
| `Email` | string | no | length 6..64; pattern `^[^\s@]+@[^\s@]+\.[^\s@]+$`; sensitive | The email address that is associated with the delegated administrator's Amazon Web Services account. |
| `Name` | string | no | length 1..128; pattern `^[\s\S]*$`; sensitive | The friendly name of the delegated administrator's account. |
| `Status` | [AccountStatus](shapes-1.md#accountstatus) | no |  | The status of the delegated administrator's account in the organization. |
| `State` | [AccountState](shapes-1.md#accountstate) | no |  | Each state represents a specific phase in the account lifecycle. Use this information to manage account access, automate workflows, or trigger actions based on account state changes.<br>For more information about account states and their implications, see [Monitor the state of your Amazon Web Services accounts](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_account_state.html) in the Organizations User Guide. |
| `JoinedMethod` | [AccountJoinedMethod](shapes-1.md#accountjoinedmethod) | no |  | The method by which the delegated administrator's account joined the organization. |
| `JoinedTimestamp` | timestamp | no |  | The date when the delegated administrator's account became a part of the organization. |
| `DelegationEnabledDate` | timestamp | no |  | The date when the account was made a delegated administrator. |

### DelegatedService

- Kind: structure
- Contains information about the Amazon Web Services service for which the account is a delegated administrator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServicePrincipal` | string | no | length 1..128; pattern `^[\w+=,.@-]*$` | The name of an Amazon Web Services service that can request an operation for the specified service. This is typically in the form of a URL, such as: `servicename.amazonaws.com`. |
| `DelegationEnabledDate` | timestamp | no |  | The date that the account became a delegated administrator for this service. |

### DestinationParentNotFoundException

- Kind: structure (error, client, HTTP 404)
- We can't find the destination container (a root or OU) with the `ParentId` that you specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DuplicateAccountException

- Kind: structure (error, client, HTTP 409)
- That account is already present in the specified destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DuplicateHandshakeException

- Kind: structure (error, client, HTTP 409)
- A handshake with the same action and target already exists. For example, if you invited an account to join your organization, the invited account might already have a pending invitation from this organization. If you intend to resend an invitation to an account, ensure that existing handshakes that might be considered duplicates are canceled or declined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DuplicateOrganizationalUnitException

- Kind: structure (error, client, HTTP 409)
- An OU with the same name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DuplicatePolicyAttachmentException

- Kind: structure (error, client, HTTP 409)
- The selected policy is already attached to the specified target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DuplicatePolicyException

- Kind: structure (error, client, HTTP 409)
- A policy with the same name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### EffectivePolicy

- Kind: structure
- Contains rules to be applied to the affected accounts. The effective policy is the aggregation of any policies the account inherits, plus any policy directly attached to the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyContent` | string | no | length 1..; pattern `^[\s\S]*$` | The text content of the policy. |
| `LastUpdatedTimestamp` | timestamp | no |  | The time of the last update to this policy. |
| `TargetId` | string | no | length 0..100; pattern `^(r-[0-9a-z]{4,32})\|(\d{12})\|(ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | The account ID of the policy target. |
| `PolicyType` | [EffectivePolicyType](shapes-1.md#effectivepolicytype) | no |  | The policy type. |

### EffectivePolicyNotFoundException

- Kind: structure (error, client)
- If you ran this action on the management account, this policy type is not enabled. If you ran the action on a member account, the account doesn't have an effective policy of this type. Contact the administrator of your organization about attaching a policy of this type to the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### EffectivePolicyType

- Kind: enum

| Value | Description |
|---|---|
| `TAG_POLICY` |  |
| `BACKUP_POLICY` |  |
| `AISERVICES_OPT_OUT_POLICY` |  |
| `CHATBOT_POLICY` |  |
| `DECLARATIVE_POLICY_EC2` |  |
| `SECURITYHUB_POLICY` |  |
| `SECURITYHUB_CSPM_POLICY` |  |
| `INSPECTOR_POLICY` |  |
| `UPGRADE_ROLLOUT_POLICY` |  |
| `BEDROCK_POLICY` |  |
| `S3_POLICY` |  |
| `NETWORK_SECURITY_DIRECTOR_POLICY` |  |
| `GUARDDUTY_POLICY` |  |

### EffectivePolicyValidationError

- Kind: structure
- Contains details about the validation errors that occurred when generating or enforcing an [effective policy](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_effective.html), such as which policies contributed to the error and location of the error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no |  | The error code for the validation error. For example, `ELEMENTS_TOO_MANY`. |
| `ErrorMessage` | string | no |  | The error message for the validation error. |
| `PathToError` | string | no |  | The path within the effective policy where the validation error occurred. |
| `ContributingPolicies` | list<string> | no |  | The individual policies [inherited](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_inheritance_mgmt.html) and [attached](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_policies_attach.html) to the account which contributed to the validation error. |

### EnabledServicePrincipal

- Kind: structure
- A structure that contains details of a service principal that represents an Amazon Web Services service that is enabled to integrate with Organizations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServicePrincipal` | string | no | length 1..128; pattern `^[\w+=,.@-]*$` | The name of the service principal. This is typically in the form of a URL, such as: `servicename.amazonaws.com`. |
| `DateEnabled` | timestamp | no |  | The date that the service principal was enabled for integration with Organizations. |

### FinalizingOrganizationException

- Kind: structure (error, client, HTTP 409)
- Organizations couldn't perform the operation because your organization hasn't finished initializing. This can take up to an hour. Try again later. If after one hour you continue to receive this error, contact [Amazon Web Services Support](https://console.aws.amazon.com/support/home#/).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Handshake

- Kind: structure
- Contains details for a handshake. A handshake is the secure exchange of information between two Amazon Web Services accounts: a sender and a recipient.<br>Note: Handshakes that are `CANCELED`, `ACCEPTED`, `DECLINED`, or `EXPIRED` show up in lists for only 30 days after entering that state After that they are deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 0..34; pattern `^h-[0-9a-z]{8,32}$` | ID for the handshake.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for handshake ID string requires "h-" followed by from 8 to 32 lowercase letters or digits. |
| `Arn` | string | no | pattern `^arn:aws:organizations::\d{12}:handshake\/o-[a-z0-9]{10,32}\/[a-z_]{1,32}\/h-[0-9a-z]{8,32}$` | Amazon Resource Name (ARN) for the handshake.<br>For more information about ARNs in Organizations, see [ARN Formats Supported by Organizations](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsorganizations.html#awsorganizations-resources-for-iam-policies) in the Amazon Web Services Service Authorization Reference. |
| `Parties` | list<[HandshakeParty](shapes-1.md#handshakeparty)> | no |  | An array of `HandshakeParty` objects. Contains details for participant in a handshake. |
| `State` | [HandshakeState](shapes-1.md#handshakestate) | no |  | Current state for the handshake.<br>- REQUESTED: Handshake awaiting a response from the recipient.<br>- OPEN: Handshake sent to multiple recipients and all recipients have responded. The sender can now complete the handshake action.<br>- CANCELED: Handshake canceled by the sender.<br>- ACCEPTED: Handshake accepted by the recipient.<br>- DECLINED: Handshake declined by the recipient.<br>- EXPIRED: Handshake has expired. |
| `RequestedTimestamp` | timestamp | no |  | Timestamp when the handshake request was made. |
| `ExpirationTimestamp` | timestamp | no |  | Timestamp when the handshake expires. |
| `Action` | [ActionType](shapes-1.md#actiontype) | no |  | The type of handshake:<br>- INVITE: Handshake sent to a standalone account requesting that it to join the sender's organization.<br>- ENABLE_ALL_FEATURES: Handshake sent to invited member accounts to enable all features for the organization.<br>- APPROVE_ALL_FEATURES: Handshake sent to the management account when all invited member accounts have approved to enable all features.<br>- TRANSFER_RESPONSIBILITY: Handshake sent to another organization's management account requesting that it designate the sender with the specified responsibilities for recipient's organization. |
| `Resources` | list<[HandshakeResource](shapes-1.md#handshakeresource)> | no |  | An array of `HandshakeResource` objects. When needed, contains additional details for a handshake. For example, the email address for the sender. |

### HandshakeAlreadyInStateException

- Kind: structure (error, client, HTTP 409)
- The specified handshake is already in the requested state. For example, you can't accept a handshake that was already accepted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### HandshakeConstraintViolationException

- Kind: structure (error, client, HTTP 409)
- The requested operation would violate the constraint identified in the reason code.<br>Note:<br>Some of the reasons in the following list might not be applicable to this specific API or operation:<br>- ACCOUNT_NUMBER_LIMIT_EXCEEDED: You attempted to exceed the limit on the number of accounts in an organization. Note that deleted and closed accounts still count toward your limit.<br>Important:<br>If you get this exception immediately after creating the organization, wait one hour and try again. If after an hour it continues to fail with this error, contact [Amazon Web Services Support](https://console.aws.amazon.com/support/home#/).<br>- ALREADY_IN_AN_ORGANIZATION: The handshake request is invalid because the invited account is already a member of an organization.<br>- HANDSHAKE_RATE_LIMIT_EXCEEDED: You attempted to exceed the number of handshakes that you can send in one day.<br>- INVITE_DISABLED_DURING_ENABLE_ALL_FEATURES: You can't issue new invitations to join an organization while it's in the process of enabling all features. You can resume inviting accounts after you finalize the process when all accounts have agreed to the change.<br>- LEGACY_PERMISSIONS_STILL_IN_USE: Your organization must migrate to use the new IAM fine-grained actions for billing, cost management, and accounts.<br>- ORGANIZATION_ALREADY_HAS_ALL_FEATURES: The handshake request is invalid because the organization has already enabled all features.<br>- ORGANIZATION_FROM_DIFFERENT_SELLER_OF_RECORD: You can only join an organization that operates in the same Amazon Web Services partition as your account.<br>- ORGANIZATION_IS_ALREADY_PENDING_ALL_FEATURES_MIGRATION: The handshake request is invalid because the organization has already started the process to enable all features.<br>- ORGANIZATION_MEMBERSHIP_CHANGE_RATE_LIMIT_EXCEEDED: You attempted to change the membership of an account too quickly after its previous change.<br>- PAST_DUE_INVOICE: Your organization has an invoice that is past due.<br>- PAYMENT_INSTRUMENT_REQUIRED: You can't complete the operation with an account that doesn't have a payment instrument, such as a credit card, associated with it.<br>- RESPONSIBILITY_TRANSFER_ALREADY_EXISTS: You cannot perform this operation with the current transfer.<br>- SOURCE_AND_TARGET_CANNOT_MATCH: An account can't accept a transfer invitation if it is both the sender and recipient of the invitation.<br>- TARGET_ACCOUNT_VALIDATION_FAILURE: Billing transfer is not available for your account. Contact your billing administrator or Amazon Web Services Support for assistance.<br>- UNUSED_PREPAYMENT_BALANCE: Your organization has an outstanding pre-payment balance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Reason` | [HandshakeConstraintViolationExceptionReason](shapes-1.md#handshakeconstraintviolationexceptionreason) | no |  |  |

### HandshakeConstraintViolationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT_NUMBER_LIMIT_EXCEEDED` |  |
| `HANDSHAKE_RATE_LIMIT_EXCEEDED` |  |
| `ALREADY_IN_AN_ORGANIZATION` |  |
| `ORGANIZATION_ALREADY_HAS_ALL_FEATURES` |  |
| `ORGANIZATION_IS_ALREADY_PENDING_ALL_FEATURES_MIGRATION` |  |
| `INVITE_DISABLED_DURING_ENABLE_ALL_FEATURES` |  |
| `PAYMENT_INSTRUMENT_REQUIRED` |  |
| `ORGANIZATION_FROM_DIFFERENT_SELLER_OF_RECORD` |  |
| `ORGANIZATION_MEMBERSHIP_CHANGE_RATE_LIMIT_EXCEEDED` |  |
| `MANAGEMENT_ACCOUNT_EMAIL_NOT_VERIFIED` |  |
| `RESPONSIBILITY_TRANSFER_ALREADY_EXISTS` |  |
| `SOURCE_AND_TARGET_CANNOT_MATCH` |  |
| `UNUSED_PREPAYMENT_BALANCE` |  |
| `LEGACY_PERMISSIONS_STILL_IN_USE` |  |
| `PAST_DUE_INVOICE` |  |
| `TARGET_ACCOUNT_VALIDATION_FAILURE` |  |

### HandshakeFilter

- Kind: structure
- Contains the filter used to select the handshakes for an operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionType` | [ActionType](shapes-1.md#actiontype) | no |  | The type of handshake.<br>If you specify `ActionType`, you cannot also specify `ParentHandshakeId`. |
| `ParentHandshakeId` | string | no | length 0..34; pattern `^h-[0-9a-z]{8,32}$` | The parent handshake. Only used for handshake types that are a child of another type.<br>If you specify `ParentHandshakeId`, you cannot also specify `ActionType`.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for handshake ID string requires "h-" followed by from 8 to 32 lowercase letters or digits. |

### HandshakeNotFoundException

- Kind: structure (error, client, HTTP 404)
- We can't find a handshake with the `HandshakeId` that you specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### HandshakeParty

- Kind: structure
- Contains details for a participant in a handshake.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..64; pattern `^[\s\S]*$`; sensitive | ID for the participant: Acccount ID, organization ID, or email address.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for handshake ID string requires "h-" followed by from 8 to 32 lowercase letters or digits. |
| `Type` | [HandshakePartyType](shapes-1.md#handshakepartytype) | yes |  | The type of ID for the participant.<br>Note:<br>ORGANIZATION is valid only in the response context (identifying the inviting organization). Valid input values for the Target parameter are ACCOUNT and EMAIL only. |

### HandshakePartyType

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT` |  |
| `ORGANIZATION` |  |
| `EMAIL` |  |

### HandshakeResource

- Kind: structure
- Contains additional details for a handshake.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no | sensitive | Additional information for the handshake. The format of the value string must match the requirements of the specified type. |
| `Type` | [HandshakeResourceType](shapes-1.md#handshakeresourcetype) | no |  | The type of information being passed, specifying how the value is to be interpreted by the other party:<br>- ACCOUNT: ID for an Amazon Web Services account.<br>- ORGANIZATION: ID for an organization.<br>- EMAIL: Email address for the recipient.<br>- OWNER_EMAIL: Email address for the sender.<br>- OWNER_NAME: Name of the sender.<br>- NOTES: Additional text included by the sender for the recipient.<br>- VERIFICATION_METHOD: Verification required to accept the handshake. The value `ONE_TIME_PASSCODE` means the recipient must specify a one-time passcode in the `OneTimePasscode` parameter of `AcceptHandshake`. |
| `Resources` | list<[HandshakeResource](shapes-1.md#handshakeresource)> | no |  | An array of `HandshakeResource` objects. When needed, contains additional details for a handshake. For example, the email address for the sender. |

### HandshakeResourceType

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT` |  |
| `ORGANIZATION` |  |
| `ORGANIZATION_FEATURE_SET` |  |
| `EMAIL` |  |
| `MASTER_EMAIL` |  |
| `MASTER_NAME` |  |
| `NOTES` |  |
| `PARENT_HANDSHAKE` |  |
| `RESPONSIBILITY_TRANSFER` |  |
| `TRANSFER_START_TIMESTAMP` |  |
| `TRANSFER_TYPE` |  |
| `MANAGEMENT_ACCOUNT` |  |
| `MANAGEMENT_EMAIL` |  |
| `MANAGEMENT_NAME` |  |
| `VERIFICATION_METHOD` |  |

### HandshakeState

- Kind: enum

| Value | Description |
|---|---|
| `REQUESTED` |  |
| `OPEN` |  |
| `CANCELED` |  |
| `ACCEPTED` |  |
| `DECLINED` |  |
| `EXPIRED` |  |

### IAMUserAccessToBilling

- Kind: enum

| Value | Description |
|---|---|
| `ALLOW` |  |
| `DENY` |  |

### InvalidHandshakeTransitionException

- Kind: structure (error, client, HTTP 409)
- You can't perform the operation on the handshake in its current state. For example, you can't cancel a handshake that was already accepted or accept a handshake that was already declined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidInputException

- Kind: structure (error, client, HTTP 400)
- The requested operation failed because you provided invalid values for one or more of the request parameters. This exception includes a reason that contains additional information about the violated limit:<br>Note:<br>Some of the reasons in the following list might not be applicable to this specific API or operation.<br>- CALLER_REQUIRED_FIELD_MISSING: At least one of the required field is missing: Caller Account Id, Management Account Id or Organization Id.<br>- DUPLICATE_TAG_KEY: Tag keys must be unique among the tags attached to the same entity.<br>- END_DATE_NOT_END_OF_MONTH: You provided an invalid end date. The end date must be the end of the last day of the month (23.59.59.999).<br>- END_DATE_TOO_EARLY: You provided an invalid end date. The end date is too early.<br>- END_DATE_TOO_LATE: You provided an invalid end date. The end date is too late.<br>- IMMUTABLE_POLICY: You specified a policy that is managed by Amazon Web Services and can't be modified.<br>- INPUT_REQUIRED: You must include a value for all required parameters.<br>- INVALID_EMAIL_ADDRESS_TARGET: You specified an invalid email address for the invited account owner.<br>- INVALID_END_DATE: The selected withdrawal date doesn't meet the minimum notice period required by your partner agreement. Visit Amazon Web Services Partner Central or contact your Amazon Web Services Channel Partner for help.<br>- INVALID_ENUM: You specified an invalid value.<br>- INVALID_ENUM_POLICY_TYPE: You specified an invalid policy type string.<br>- INVALID_FULL_NAME_TARGET: You specified a full name that contains invalid characters.<br>- INVALID_LIST_MEMBER: You provided a list to a parameter that contains at least one invalid value.<br>- INVALID_PAGINATION_TOKEN: Get the value for the `NextToken` parameter from the response to a previous call of the operation.<br>- INVALID_PARTY_TYPE_TARGET: You specified the wrong type of entity (account, organization, or email) as a party.<br>- INVALID_PATTERN: You provided a value that doesn't match the required pattern. The service also validates your free-text field values against common cross-site scripting (XSS) patterns and rejects requests that contain matching values.<br>- INVALID_PATTERN_TARGET_ID: You specified a policy target ID that doesn't match the required pattern.<br>- INVALID_PRINCIPAL: You specified an invalid principal element in the policy.<br>- INVALID_ROLE_NAME: You provided a role name that isn't valid. A role name can't begin with the reserved prefix `AWSServiceRoleFor`.<br>- INVALID_START_DATE: The start date doesn't meet the minimum requirements.<br>- INVALID_SYNTAX_ORGANIZATION_ARN: You specified an invalid Amazon Resource Name (ARN) for the organization.<br>- INVALID_SYNTAX_POLICY_ID: You specified an invalid policy ID.<br>- INVALID_SYSTEM_TAGS_PARAMETER: You specified a tag key that is a system tag. You can’t add, edit, or delete system tag keys because they're reserved for Amazon Web Services use. System tags don’t count against your tags per resource limit.<br>- MAX_FILTER_LIMIT_EXCEEDED: You can specify only one filter parameter for the operation.<br>- MAX_LENGTH_EXCEEDED: You provided a string parameter that is longer than allowed.<br>- MAX_VALUE_EXCEEDED: You provided a numeric parameter that has a larger value than allowed.<br>- MIN_LENGTH_EXCEEDED: You provided a string parameter that is shorter than allowed.<br>- MIN_VALUE_EXCEEDED: You provided a numeric parameter that has a smaller value than allowed.<br>- MOVING_ACCOUNT_BETWEEN_DIFFERENT_ROOTS: You can move an account only between entities in the same root.<br>- NON_DETACHABLE_POLICY: You can't detach this Amazon Web Services Managed Policy.<br>- START_DATE_NOT_BEGINNING_OF_DAY: You provided an invalid start date. The start date must be the beginning of the day (00:00:00.000).<br>- START_DATE_NOT_BEGINNING_OF_MONTH: You provided an invalid start date. The start date must be the first day of the month.<br>- START_DATE_TOO_EARLY: You provided an invalid start date. The start date is too early.<br>- START_DATE_TOO_LATE: You provided an invalid start date. The start date is too late.<br>- TARGET_NOT_SUPPORTED: You can't perform the specified operation on that target entity.<br>- UNRECOGNIZED_SERVICE_PRINCIPAL: You specified a service principal that isn't recognized.<br>- UNSUPPORTED_ACTION_IN_RESPONSIBILITY_TRANSFER: You provided a value that is not supported by this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Reason` | [InvalidInputExceptionReason](shapes-1.md#invalidinputexceptionreason) | no |  |  |

### InvalidInputExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `INVALID_PARTY_TYPE_TARGET` |  |
| `INVALID_SYNTAX_ORGANIZATION_ARN` |  |
| `INVALID_SYNTAX_POLICY_ID` |  |
| `INVALID_ENUM` |  |
| `INVALID_ENUM_POLICY_TYPE` |  |
| `INVALID_LIST_MEMBER` |  |
| `MAX_LENGTH_EXCEEDED` |  |
| `MAX_VALUE_EXCEEDED` |  |
| `MIN_LENGTH_EXCEEDED` |  |
| `MIN_VALUE_EXCEEDED` |  |
| `IMMUTABLE_POLICY` |  |
| `INVALID_PATTERN` |  |
| `INVALID_PATTERN_TARGET_ID` |  |
| `INPUT_REQUIRED` |  |
| `INVALID_NEXT_TOKEN` |  |
| `MAX_LIMIT_EXCEEDED_FILTER` |  |
| `MOVING_ACCOUNT_BETWEEN_DIFFERENT_ROOTS` |  |
| `INVALID_FULL_NAME_TARGET` |  |
| `UNRECOGNIZED_SERVICE_PRINCIPAL` |  |
| `INVALID_ROLE_NAME` |  |
| `INVALID_SYSTEM_TAGS_PARAMETER` |  |
| `DUPLICATE_TAG_KEY` |  |
| `TARGET_NOT_SUPPORTED` |  |
| `INVALID_EMAIL_ADDRESS_TARGET` |  |
| `INVALID_RESOURCE_POLICY_JSON` |  |
| `INVALID_PRINCIPAL` |  |
| `UNSUPPORTED_ACTION_IN_RESOURCE_POLICY` |  |
| `UNSUPPORTED_POLICY_TYPE_IN_RESOURCE_POLICY` |  |
| `UNSUPPORTED_RESOURCE_IN_RESOURCE_POLICY` |  |
| `NON_DETACHABLE_POLICY` |  |
| `CALLER_REQUIRED_FIELD_MISSING` |  |
| `UNSUPPORTED_ACTION_IN_RESPONSIBILITY_TRANSFER` |  |
| `START_DATE_NOT_BEGINNING_OF_MONTH` |  |
| `START_DATE_NOT_BEGINNING_OF_DAY` |  |
| `START_DATE_TOO_EARLY` |  |
| `START_DATE_TOO_LATE` |  |
| `INVALID_START_DATE` |  |
| `END_DATE_NOT_END_OF_MONTH` |  |
| `END_DATE_TOO_EARLY` |  |
| `END_DATE_TOO_LATE` |  |
| `INVALID_END_DATE` |  |

### InvalidResponsibilityTransferTransitionException

- Kind: structure (error, client, HTTP 409)
- The responsibility transfer can't transition to the requested state because it's not in a valid state for this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### MalformedPolicyDocumentException

- Kind: structure (error, client, HTTP 400)
- The provided policy document doesn't meet the requirements of the specified policy type. For example, the syntax might be incorrect. For details about service control policy syntax, see [SCP syntax](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_syntax.html) in the Organizations User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### MasterCannotLeaveOrganizationException

- Kind: structure (error, client, HTTP 409)
- You can't remove a management account from an organization. If you want the management account to become a member account in another organization, you must first delete the current organization of the management account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### OneTimePasscodeResendCooldownException

- Kind: structure (error, client, HTTP 409)
- You just requested a one-time passcode. You can request a new one after the time shown in `NextPasscodeAvailableAt`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `NextPasscodeAvailableAt` | timestamp | no |  | The date and time when you can request the next one-time passcode. |

### Organization

- Kind: structure
- Contains details about an organization. An organization is a collection of accounts that are centrally managed together using consolidated billing, organized hierarchically with organizational units (OUs), and controlled with policies .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | pattern `^o-[a-z0-9]{10,32}$` | The unique identifier (ID) of an organization.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for an organization ID string requires "o-" followed by from 10 to 32 lowercase letters or digits. |
| `Arn` | string | no | pattern `^arn:aws:organizations::\d{12}:organization\/o-[a-z0-9]{10,32}$` | The Amazon Resource Name (ARN) of an organization.<br>For more information about ARNs in Organizations, see [ARN Formats Supported by Organizations](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsorganizations.html#awsorganizations-resources-for-iam-policies) in the Amazon Web Services Service Authorization Reference. |
| `FeatureSet` | [OrganizationFeatureSet](shapes-1.md#organizationfeatureset) | no |  | Specifies the functionality that currently is available to the organization. If set to "ALL", then all features are enabled and policies can be applied to accounts in the organization. If set to "CONSOLIDATED_BILLING", then only consolidated billing functionality is available. For more information, see [Enabling all features in your organization](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html) in the Organizations User Guide. |
| `MasterAccountArn` | string | no | pattern `^arn:aws:organizations::\d{12}:account\/o-[a-z0-9]{10,32}\/\d{12}$` | The Amazon Resource Name (ARN) of the account that is designated as the management account for the organization.<br>For more information about ARNs in Organizations, see [ARN Formats Supported by Organizations](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsorganizations.html#awsorganizations-resources-for-iam-policies) in the Amazon Web Services Service Authorization Reference. |
| `MasterAccountId` | string | no | length 0..12; pattern `^\d{12}$` | The unique identifier (ID) of the management account of an organization.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for an account ID string requires exactly 12 digits. |
| `MasterAccountEmail` | string | no | length 6..64; pattern `^[^\s@]+@[^\s@]+\.[^\s@]+$`; sensitive | The email address that is associated with the Amazon Web Services account that is designated as the management account for the organization. |
| `AvailablePolicyTypes` | list<[PolicyTypeSummary](shapes-1.md#policytypesummary)> | no |  | Important:<br>Do not use. This field is deprecated and doesn't provide complete information about the policies in your organization.<br>To determine the policies that are enabled and available for use in your organization, use the ListRoots operation instead. |

### OrganizationFeatureSet

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `CONSOLIDATED_BILLING` |  |

### OrganizationNotEmptyException

- Kind: structure (error, client, HTTP 409)
- The organization isn't empty. To delete an organization, you must first remove all accounts except the management account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### OrganizationalUnit

- Kind: structure
- Contains details about an organizational unit (OU). An OU is a container of Amazon Web Services accounts within a root of an organization. Policies that are attached to an OU apply to all accounts contained in that OU and in any child OUs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 0..68; pattern `^ou-[0-9a-z]{4,32}-[a-z0-9]{8,32}$` | The unique identifier (ID) associated with this OU. The ID is unique to the organization only.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for an organizational unit ID string requires "ou-" followed by from 4 to 32 lowercase letters or digits (the ID of the root that contains the OU). This string is followed by a second "-" dash and from 8 to 32 additional lowercase letters or digits. |
| `Arn` | string | no | pattern `^arn:aws:organizations::\d{12}:ou\/o-[a-z0-9]{10,32}\/ou-[0-9a-z]{4,32}-[0-9a-z]{8,32}$` | The Amazon Resource Name (ARN) of this OU.<br>For more information about ARNs in Organizations, see [ARN Formats Supported by Organizations](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsorganizations.html#awsorganizations-resources-for-iam-policies) in the Amazon Web Services Service Authorization Reference. |
| `Name` | string | no | length 1..128; pattern `^[\s\S]*$` | The friendly name of this OU.<br>The [regex pattern](http://wikipedia.org/wiki/regex) that is used to validate this parameter is a string of any of the characters in the ASCII character range. |
| `Path` | string | no | pattern `^(o-[a-z0-9]{10,32}\/r-[0-9a-z]{4,32}(\/ou\-[0-9a-z]{4,32}-[a-z0-9]{8,32})*(\/\d{12})*)\/$` | The path in the organization where this OU exists. |

### OrganizationalUnitNotEmptyException

- Kind: structure (error, client, HTTP 409)
- The specified OU is not empty. Move all accounts to another root or to other OUs, remove all child OUs, and try the operation again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### OrganizationalUnitNotFoundException

- Kind: structure (error, client, HTTP 404)
- We can't find an OU with the `OrganizationalUnitId` that you specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Parent

- Kind: structure
- Contains information about either a root or an organizational unit (OU) that can contain OUs or accounts in an organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 0..100; pattern `^(r-[0-9a-z]{4,32})\|(ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | The unique identifier (ID) of the parent entity.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for a parent ID string requires one of the following:<br>- Root - A string that begins with "r-" followed by from 4 to 32 lowercase letters or digits.<br>- Organizational unit (OU) - A string that begins with "ou-" followed by from 4 to 32 lowercase letters or digits (the ID of the root that the OU is in). This string is followed by a second "-" dash and from 8 to 32 additional lowercase letters or digits. |
| `Type` | [ParentType](shapes-1.md#parenttype) | no |  | The type of the parent entity. |

### ParentNotFoundException

- Kind: structure (error, client, HTTP 404)
- We can't find a root or OU with the `ParentId` that you specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ParentType

- Kind: enum

| Value | Description |
|---|---|
| `ROOT` |  |
| `ORGANIZATIONAL_UNIT` |  |

### Policy

- Kind: structure
- Contains rules to be applied to the affected accounts. Policies can be attached directly to accounts, or to roots and OUs to affect all accounts in those hierarchies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicySummary` | [PolicySummary](shapes-1.md#policysummary) | no |  | A structure that contains additional details about the policy. |
| `Content` | string | no | length 1..; pattern `^[\s\S]*$` | The text content of the policy. |

### PolicyChangesInProgressException

- Kind: structure (error, client)
- Changes to the effective policy are in progress, and its contents can't be returned. Try the operation again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### PolicyInUseException

- Kind: structure (error, client, HTTP 409)
- The policy is attached to one or more entities. You must detach it from all roots, OUs, and accounts before performing this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### PolicyNotAttachedException

- Kind: structure (error, client, HTTP 409)
- The policy isn't attached to the specified target in the specified root.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### PolicyNotFoundException

- Kind: structure (error, client, HTTP 404)
- We can't find a policy with the `PolicyId` that you specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### PolicySummary

- Kind: structure
- Contains information about a policy, but does not include the content. To see the content of a policy, see DescribePolicy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 0..130; pattern `^p-[0-9a-zA-Z_]{8,128}$` | The unique identifier (ID) of the policy.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for a policy ID string requires "p-" followed by from 8 to 128 lowercase or uppercase letters, digits, or the underscore character (\_). |
| `Arn` | string | no | pattern `^(arn:aws:organizations::\d{12}:policy\/o-[a-z0-9]{10,32}\/[0-9a-z_]+\/p-[0-9a-z]{10,32})\|(arn:aws:organizations::aws:policy\/[0-9a-z_]+\/p-[0-9a-zA-Z_]{10,128})$` | The Amazon Resource Name (ARN) of the policy.<br>For more information about ARNs in Organizations, see [ARN Formats Supported by Organizations](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsorganizations.html#awsorganizations-resources-for-iam-policies) in the Amazon Web Services Service Authorization Reference. |
| `Name` | string | no | length 1..128; pattern `^[\s\S]*$` | The friendly name of the policy.<br>The [regex pattern](http://wikipedia.org/wiki/regex) that is used to validate this parameter is a string of any of the characters in the ASCII character range. |
| `Description` | string | no | length 0..512; pattern `^[\s\S]*$` | The description of the policy. |
| `Type` | [PolicyType](shapes-1.md#policytype) | no |  | The type of policy. |
| `AwsManaged` | boolean | no | model default `false` | A boolean value that indicates whether the specified policy is an Amazon Web Services managed policy. If true, then you can attach the policy to roots, OUs, or accounts, but you cannot edit it. |

### PolicyTargetSummary

- Kind: structure
- Contains information about a root, OU, or account that a policy is attached to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetId` | string | no | length 0..100; pattern `^(r-[0-9a-z]{4,32})\|(\d{12})\|(ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | The unique identifier (ID) of the policy target.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for a target ID string requires one of the following:<br>- Root - A string that begins with "r-" followed by from 4 to 32 lowercase letters or digits.<br>- Account - A string that consists of exactly 12 digits.<br>- Organizational unit (OU) - A string that begins with "ou-" followed by from 4 to 32 lowercase letters or digits (the ID of the root that the OU is in). This string is followed by a second "-" dash and from 8 to 32 additional lowercase letters or digits. |
| `Arn` | string | no | pattern `^arn:aws:organizations::.+:.+$` | The Amazon Resource Name (ARN) of the policy target.<br>For more information about ARNs in Organizations, see [ARN Formats Supported by Organizations](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsorganizations.html#awsorganizations-resources-for-iam-policies) in the Amazon Web Services Service Authorization Reference. |
| `Name` | string | no | length 1..128 | The friendly name of the policy target.<br>The [regex pattern](http://wikipedia.org/wiki/regex) that is used to validate this parameter is a string of any of the characters in the ASCII character range. |
| `Type` | [TargetType](shapes-1.md#targettype) | no |  | The type of the policy target. |

### PolicyType

- Kind: enum

| Value | Description |
|---|---|
| `SERVICE_CONTROL_POLICY` |  |
| `RESOURCE_CONTROL_POLICY` |  |
| `TAG_POLICY` |  |
| `BACKUP_POLICY` |  |
| `AISERVICES_OPT_OUT_POLICY` |  |
| `CHATBOT_POLICY` |  |
| `DECLARATIVE_POLICY_EC2` |  |
| `SECURITYHUB_POLICY` |  |
| `SECURITYHUB_CSPM_POLICY` |  |
| `INSPECTOR_POLICY` |  |
| `UPGRADE_ROLLOUT_POLICY` |  |
| `BEDROCK_POLICY` |  |
| `S3_POLICY` |  |
| `NETWORK_SECURITY_DIRECTOR_POLICY` |  |
| `GUARDDUTY_POLICY` |  |

### PolicyTypeAlreadyEnabledException

- Kind: structure (error, client, HTTP 409)
- The specified policy type is already enabled in the specified root.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### PolicyTypeNotAvailableForOrganizationException

- Kind: structure (error, client, HTTP 409)
- You can't use the specified policy type with the feature set currently enabled for this organization. For example, you can enable SCPs only after you enable all features in the organization. For more information, see [Managing Organizations policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies.html#enable_policies_on_root)in the Organizations User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### PolicyTypeNotEnabledException

- Kind: structure (error, client, HTTP 409)
- The specified policy type isn't currently enabled in this root. You can't attach policies of the specified type to entities in a root until you enable that type in the root. For more information, see [Enabling all features in your organization](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html) in the Organizations User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### PolicyTypeStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `PENDING_ENABLE` |  |
| `PENDING_DISABLE` |  |

### PolicyTypeSummary

- Kind: structure
- Contains information about a policy type and its status in the associated root.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [PolicyType](shapes-1.md#policytype) | no |  | The name of the policy type. |
| `Status` | [PolicyTypeStatus](shapes-1.md#policytypestatus) | no |  | The status of the policy type as it relates to the associated root. To attach a policy of the specified type to a root or to an OU or account in that root, it must be available in the organization and enabled for that root. |

### ResourcePolicy

- Kind: structure
- A structure that contains details about a resource policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourcePolicySummary` | [ResourcePolicySummary](shapes-1.md#resourcepolicysummary) | no |  | A structure that contains resource policy ID and Amazon Resource Name (ARN). |
| `Content` | string | no | length 1..40000; pattern `^[\s\S]*$` | The policy text of the resource policy. |

### ResourcePolicyNotFoundException

- Kind: structure (error, client, HTTP 404)
- We can't find a resource policy request with the parameter that you specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourcePolicySummary

- Kind: structure
- A structure that contains resource policy ID and Amazon Resource Name (ARN).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 0..131; pattern `^rp-[0-9a-zA-Z_]{4,128}$` | The unique identifier (ID) of the resource policy. |
| `Arn` | string | no | pattern `^arn:[a-z0-9][a-z0-9-.]{0,62}:organizations::\d{12}:resourcepolicy\/o-[a-z0-9]{10,32}\/rp-[0-9a-zA-Z_]{4,128}$` | The Amazon Resource Name (ARN) of the resource policy. |

### ResponsibilityTransfer

- Kind: structure
- Contains details for a transfer. A transfer is the arrangement between two management accounts where one account designates the other with specified responsibilities for their organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | pattern `^arn:[a-z0-9][a-z0-9-.]{0,62}:organizations::\d{12}:transfer\/o-[a-z0-9]{10,32}\/(billing)\/(inbound\|outbound)\/rt-[0-9a-z]{8,32}$` | Amazon Resource Name (ARN) for the transfer. |
| `Name` | string | no | length 1..128; pattern `^[ -~]+$`; sensitive | Name assigned to the transfer. |
| `Id` | string | no | pattern `^rt-[0-9a-z]{8,32}$` | ID for the transfer. |
| `Type` | [ResponsibilityTransferType](shapes-1.md#responsibilitytransfertype) | no |  | The type of transfer. Currently, only `BILLING` is supported. |
| `Status` | [ResponsibilityTransferStatus](shapes-1.md#responsibilitytransferstatus) | no |  | Status for the transfer. |
| `Source` | [TransferParticipant](shapes-1.md#transferparticipant) | no |  | Account that allows another account external to its organization to manage the specified responsibilities for the organization. |
| `Target` | [TransferParticipant](shapes-1.md#transferparticipant) | no |  | Account that manages the specified responsibilities for another organization. |
| `StartTimestamp` | timestamp | no |  | Timestamp when the transfer starts. |
| `EndTimestamp` | timestamp | no |  | Timestamp when the transfer ends. |
| `ActiveHandshakeId` | string | no | length 0..34; pattern `^h-[0-9a-z]{8,32}$` | ID for the handshake of the transfer. |

### ResponsibilityTransferAlreadyInStatusException

- Kind: structure (error, client, HTTP 409)
- The responsibility transfer is already in the status that you specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResponsibilityTransferNotFoundException

- Kind: structure (error, client, HTTP 404)
- We can't find a transfer that you specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResponsibilityTransferStatus

- Kind: enum

| Value | Description |
|---|---|
| `REQUESTED` |  |
| `DECLINED` |  |
| `CANCELED` |  |
| `EXPIRED` |  |
| `ACCEPTED` |  |
| `WITHDRAWN` |  |

### ResponsibilityTransferType

- Kind: enum

| Value | Description |
|---|---|
| `BILLING` |  |

### Root

- Kind: structure
- Contains details about a root. A root is a top-level parent node in the hierarchy of an organization that can contain organizational units (OUs) and accounts. The root contains every Amazon Web Services account in the organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 0..34; pattern `^r-[0-9a-z]{4,32}$` | The unique identifier (ID) for the root. The ID is unique to the organization only.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for a root ID string requires "r-" followed by from 4 to 32 lowercase letters or digits. |
| `Arn` | string | no | pattern `^arn:aws:organizations::\d{12}:root\/o-[a-z0-9]{10,32}\/r-[0-9a-z]{4,32}$` | The Amazon Resource Name (ARN) of the root.<br>For more information about ARNs in Organizations, see [ARN Formats Supported by Organizations](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsorganizations.html#awsorganizations-resources-for-iam-policies) in the Amazon Web Services Service Authorization Reference. |
| `Name` | string | no | length 1..128 | The friendly name of the root.<br>The [regex pattern](http://wikipedia.org/wiki/regex) that is used to validate this parameter is a string of any of the characters in the ASCII character range. |
| `PolicyTypes` | list<[PolicyTypeSummary](shapes-1.md#policytypesummary)> | no |  | The types of policies that are currently enabled for the root and therefore can be attached to the root or to its OUs or accounts.<br>Note:<br>Even if a policy type is shown as available in the organization, you can separately enable and disable them at the root level by using EnablePolicyType and DisablePolicyType. Use DescribeOrganization to see the availability of the policy types in that organization. |

### RootNotFoundException

- Kind: structure (error, client, HTTP 404)
- We can't find a root with the `RootId` that you specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ServiceException

- Kind: structure (error, server, HTTP 500)
- Organizations can't complete your request because of an internal service error. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### SourceParentNotFoundException

- Kind: structure (error, client, HTTP 404)
- We can't find a source root or OU with the `ParentId` that you specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Tag

- Kind: structure
- A custom key-value pair associated with a resource within your organization.<br>You can attach tags to any of the following organization resources.<br>- Amazon Web Services account<br>- Organizational unit (OU)<br>- Organization root<br>- Policy

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The key identifier, or name, of the tag. |
| `Value` | string | yes | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The string value that's associated with the key of the tag. You can set the value of a tag to an empty string, but you can't set the value of a tag to null. |

### TargetNotFoundException

- Kind: structure (error, client, HTTP 404)
- We can't find a root, OU, account, or policy with the `TargetId` that you specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TargetType

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT` |  |
| `ORGANIZATIONAL_UNIT` |  |
| `ROOT` |  |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- You have sent too many requests in too short a period of time. The quota helps protect against denial-of-service attacks. Try again later.<br>For information about quotas that affect Organizations, see [Quotas for Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_reference_limits.html) in the Organizations User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  |  |
| `Message` | string | no |  |  |

### TransferParticipant

- Kind: structure
- Contains details for a participant in a transfer. A transfer is the arrangement between two management accounts where one account designates the other with specified responsibilities for their organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ManagementAccountId` | string | no | length 0..12; pattern `^\d{12}$` | ID for the management account. |
| `ManagementAccountEmail` | string | no | length 6..64; pattern `^[^\s@]+@[^\s@]+\.[^\s@]+$`; sensitive | Email address for the management account. |

### UnsupportedAPIEndpointException

- Kind: structure (error, client, HTTP 403)
- This action isn't available in the current Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/organizations/service/2016-11-28/organizations-2016-11-28.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `Account`: the model description of `Status` says "The Status parameter in the Account object will be retired on September 9, 2026. Although both the account State and account Status parameters are currently available in the Organizations APIs (DescribeAccount, ListAccounts, ListAccountsForParent), we recommend that you update your scripts or other code to use the State parameter instead of Status before September 9, 2026.".
- Deprecated: members of the data type `Organization`: the model description of `AvailablePolicyTypes` says "Do not use. This field is deprecated and doesn't provide complete information about the policies in your organization.".

## Related

- [README](README.md)
