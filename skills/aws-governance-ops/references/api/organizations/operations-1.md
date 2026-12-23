---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/organizations/service/2016-11-28/organizations-2016-11-28.json
---

# AWS Organizations operations (organizations) (part 1/2)

## Signature / Usage

Operations of `organizations` (sdkId `Organizations`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AcceptHandshake`

- Accepts a handshake by sending an `ACCEPTED` response to the sender. You can view accepted handshakes in API responses for 30 days before they are deleted.<br>Only the management account can accept the following handshakes:<br>- Enable all features final confirmation (`APPROVE_ALL_FEATURES`)<br>- Billing transfer (`TRANSFER_RESPONSIBILITY`)<br>For more information, see [Enabling all features](https://docs.aws.amazon.com/organizations/latest/userguide/manage-begin-all-features-standard-migration.html#manage-approve-all-features-invite) and [Responding to a billing transfer invitation](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_transfer_billing-respond-invitation.html) in the Organizations User Guide.<br>Only a member account can accept the following handshakes:<br>- Invitation to join (`INVITE`)<br>- Approve all features request (`ENABLE_ALL_FEATURES`)<br>For more information, see [Responding to invitations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_accept-decline-invite.html) and [Enabling all features](https://docs.aws.amazon.com/organizations/latest/userguide/manage-begin-all-features-standard-migration.html#manage-approve-all-features-invite) in the Organizations User Guide.<br>Some invitation handshakes require a one-time passcode to join an organization. For these invitations, the handshake's `Resources` includes a `VERIFICATION_METHOD` entry with the value `ONE_TIME_PASSCODE`, and we send a one-time passcode to the primary email address of the invited account. To accept the invitation, specify the passcode in the `OneTimePasscode` parameter. A passcode is valid for 15 minutes. To get a new passcode, call ResendOneTimePasscode.<br>When a handshake is accepted, Organizations logs membership events in CloudTrail, available only in the management account's event history. If the account was standalone and joined a new organization, an `AccountJoinedOrganization` event is logged with `joinedMethod:INVITED` and `joinedTime` fields. If the account departed one organization and joined another, both an `AccountDepartedOrganization` event with `departureMethod:LEFT` and `departureTime` and an `AccountJoinedOrganization` event with `joinedMethod:INVITED` and `joinedTime` are logged in their respective management accounts.<br>When a billing transfer (`TRANSFER_RESPONSIBILITY`) handshake is accepted, Organizations publishes a `ResponsibilityTransferAccepted` service event to CloudTrail. Each affected account receives this event, including upstream participants such as distributors in a chained transfer. For an example log entry, see [Example log entries: AcceptResponsibilityTransfer](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_cloudtrail-integration.html#Log-entries-accept-responsibility-transfer) in the Organizations User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.AcceptHandshake`
- CLI: `aws organizations accept-handshake`
- boto3: `accept_handshake` (client `organizations`)
- IAM actions: `organizations:AcceptHandshake`, `organizations:LeaveOrganization`

Request (`AcceptHandshakeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HandshakeId` | string | yes | length 0..34; pattern `^h-[0-9a-z]{8,32}$` | ID for the handshake that you want to accept.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for handshake ID string requires "h-" followed by from 8 to 32 lowercase letters or digits. |
| `OneTimePasscode` | string | no | length 0..20; pattern `^[a-zA-Z0-9]*$`; sensitive | The one-time passcode that we sent to the primary email address of the invited account. Required only when the handshake's `Resources` includes a `VERIFICATION_METHOD` entry with the value `ONE_TIME_PASSCODE`. If you requested a new passcode, specify the most recent one. If you specify this parameter for a handshake that doesn't require a passcode, the operation fails with `ConstraintViolationException` and the reason `ONE_TIME_PASSCODE_NOT_APPLICABLE`. |

Response (`AcceptHandshakeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Handshake` | [Handshake](shapes-1.md#handshake) |  | A `Handshake` object. Contains details for the handshake. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccessDeniedForDependencyException`](shapes-1.md#accessdeniedfordependencyexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`HandshakeAlreadyInStateException`](shapes-1.md#handshakealreadyinstateexception), [`HandshakeConstraintViolationException`](shapes-1.md#handshakeconstraintviolationexception), [`HandshakeNotFoundException`](shapes-1.md#handshakenotfoundexception), [`InvalidHandshakeTransitionException`](shapes-1.md#invalidhandshaketransitionexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`MasterCannotLeaveOrganizationException`](shapes-1.md#mastercannotleaveorganizationexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `AttachPolicy`

- Attaches a policy to a root, an organizational unit (OU), or an individual account. How the policy affects accounts depends on the type of policy. Refer to the Organizations User Guide for information about each policy type:<br>- [SERVICE_CONTROL_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scp.html)<br>- [RESOURCE_CONTROL_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps.html)<br>- [DECLARATIVE_POLICY_EC2](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_declarative.html)<br>- [BACKUP_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_backup.html)<br>- [TAG_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_tag-policies.html)<br>- [CHATBOT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_chatbot.html)<br>- [AISERVICES_OPT_OUT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_ai-opt-out.html)<br>- [SECURITYHUB_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_security_hub.html)<br>- [UPGRADE_ROLLOUT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_upgrade_rollout.html)<br>- [INSPECTOR_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_inspector.html)<br>- [BEDROCK_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_bedrock.html)<br>- [S3_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_s3.html)<br>- [NETWORK_SECURITY_DIRECTOR_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_network_security_director.html)<br>- [GUARDDUTY_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_guardduty.html)<br>- [SECURITYHUB_CSPM_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_security_hub_cspm.html)<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.AttachPolicy`
- CLI: `aws organizations attach-policy`
- boto3: `attach_policy` (client `organizations`)
- IAM actions: `organizations:AttachPolicy`

Request (`AttachPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyId` | string | yes | length 0..130; pattern `^p-[0-9a-zA-Z_]{8,128}$` | ID for the policy that you want to attach to the target. You can get the ID for the policy by calling the ListPolicies operation.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for a policy ID string requires "p-" followed by from 8 to 128 lowercase or uppercase letters, digits, or the underscore character (\_). |
| `TargetId` | string | yes | length 0..100; pattern `^(r-[0-9a-z]{4,32})\|(\d{12})\|(ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | ID for the root, OU, or account that you want to attach the policy to. You can get the ID by calling the ListRoots, ListOrganizationalUnitsForParent, or ListAccounts operations.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for a target ID string requires one of the following:<br>- Root - A string that begins with "r-" followed by from 4 to 32 lowercase letters or digits.<br>- Account - A string that consists of exactly 12 digits.<br>- Organizational unit (OU) - A string that begins with "ou-" followed by from 4 to 32 lowercase letters or digits (the ID of the root that the OU is in). This string is followed by a second "-" dash and from 8 to 32 additional lowercase letters or digits. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`DuplicatePolicyAttachmentException`](shapes-1.md#duplicatepolicyattachmentexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`PolicyChangesInProgressException`](shapes-1.md#policychangesinprogressexception), [`PolicyNotFoundException`](shapes-1.md#policynotfoundexception), [`PolicyTypeNotEnabledException`](shapes-1.md#policytypenotenabledexception), [`ServiceException`](shapes-1.md#serviceexception), [`TargetNotFoundException`](shapes-1.md#targetnotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

Example from the model (`smithy.api#examples` of `AttachPolicy`, lines 1965-1972 of the model file, verbatim): To attach a policy to an account

```json
          {
            "title": "To attach a policy to an account",
            "documentation": "The following example shows how to attach a service control policy (SCP) to an account:\n",
            "input": {
              "TargetId": "333333333333",
              "PolicyId": "p-examplepolicyid111"
            }
          },
```

Example from the model (`smithy.api#examples` of `AttachPolicy`, lines 1973-1980 of the model file, verbatim): To attach a policy to an OU

```json
          {
            "title": "To attach a policy to an OU",
            "documentation": "The following example shows how to attach a service control policy (SCP) to an OU:\n",
            "input": {
              "TargetId": "ou-examplerootid111-exampleouid111",
              "PolicyId": "p-examplepolicyid111"
            }
          }
```

### `CancelHandshake`

- Cancels a Handshake.<br>Only the account that sent a handshake can call this operation. The recipient of the handshake can't cancel it, but can use DeclineHandshake to decline. After a handshake is canceled, the recipient can no longer respond to the handshake.<br>You can view canceled handshakes in API responses for 30 days before they are deleted.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.CancelHandshake`
- CLI: `aws organizations cancel-handshake`
- boto3: `cancel_handshake` (client `organizations`)
- IAM actions: `organizations:CancelHandshake`

Request (`CancelHandshakeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HandshakeId` | string | yes | length 0..34; pattern `^h-[0-9a-z]{8,32}$` | ID for the handshake that you want to cancel. You can get the ID from the ListHandshakesForOrganization operation.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for handshake ID string requires "h-" followed by from 8 to 32 lowercase letters or digits. |

Response (`CancelHandshakeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Handshake` | [Handshake](shapes-1.md#handshake) |  | A `Handshake` object. Contains for the handshake that you canceled. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`HandshakeAlreadyInStateException`](shapes-1.md#handshakealreadyinstateexception), [`HandshakeNotFoundException`](shapes-1.md#handshakenotfoundexception), [`InvalidHandshakeTransitionException`](shapes-1.md#invalidhandshaketransitionexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CloseAccount`

- Closes an Amazon Web Services member account within an organization. You can close an account when [all features are enabled](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html). You can't close the management account with this API. This is an asynchronous request that Amazon Web Services performs in the background. Because `CloseAccount` operates asynchronously, it can return a successful completion message even though account closure might still be in progress. You need to wait a few minutes before the account is fully closed. To check the status of the request, do one of the following:<br>- Use the `AccountId` that you sent in the `CloseAccount` request to provide as a parameter to the DescribeAccount operation.<br>While the close account request is in progress, Account status will indicate PENDING_CLOSURE. When the close account request completes, the status will change to SUSPENDED.<br>- Check the CloudTrail log for the `CloseAccountResult` event that gets published after the account closes successfully. For information on using CloudTrail with Organizations, see [Logging and monitoring in Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_security_incident-response.html#orgs_cloudtrail-integration) in the Organizations User Guide.<br>Note:<br>- Resources remaining within the account after closing will be automatically deleted after 90 days. During this 90-day period, the resources won't be available unless you contact Amazon Web Services Support to reopen the account. After 90 days, you can't reopen an account. You might still receive a [bill after account closure](https://repost.aws/knowledge-center/closed-account-bill).<br>- Within a rolling 30 day period you can close the higher of either 250 or 20% of the member accounts in your organization, up to a maximum of 1,000. This quota is not bound by a calendar month, but starts when you close an account. After you reach this limit, you can't close additional accounts. For more information, see [Closing a member account in your organization](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_close.html) and [Quotas for Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_reference_limits.html) in the Organizations User Guide.<br>- To reinstate a closed account, contact Amazon Web Services Support within the 90-day grace period while the account is in SUSPENDED status.<br>- If the Amazon Web Services account you attempt to close is linked to an Amazon Web Services GovCloud (US) account, the `CloseAccount` request will close both accounts. To learn important pre-closure details, see [Closing an Amazon Web Services GovCloud (US) account](https://docs.aws.amazon.com/govcloud-us/latest/UserGuide/Closing-govcloud-account.html) in the Amazon Web Services GovCloud User Guide.<br>After the permanent termination of the account after the 90-day waiting period, Organizations logs a membership event in CloudTrail. The event is an `AccountDepartedOrganization` event with `departureMethod:CLEANED` and `departureTime`. This event is available only in the management account's event history.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.CloseAccount`
- CLI: `aws organizations close-account`
- boto3: `close_account` (client `organizations`)
- IAM actions: `organizations:CloseAccount`

Request (`CloseAccountRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 0..12; pattern `^\d{12}$` | Retrieves the Amazon Web Services account Id for the current `CloseAccount` API request. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountAlreadyClosedException`](shapes-1.md#accountalreadyclosedexception), [`AccountNotFoundException`](shapes-1.md#accountnotfoundexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConflictException`](shapes-1.md#conflictexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

### `CreateAccount`

- Creates an Amazon Web Services account that is automatically a member of the organization whose credentials made the request. This is an asynchronous request that Amazon Web Services performs in the background. Because `CreateAccount` operates asynchronously, it can return a successful completion message even though account initialization might still be in progress. You might need to wait a few minutes before you can successfully access the account. To check the status of the request, do one of the following:<br>- Use the `Id` value of the `CreateAccountStatus` response element from this operation to provide as a parameter to the DescribeCreateAccountStatus operation.<br>- Check the CloudTrail log for the `CreateAccountResult` event. For information on using CloudTrail with Organizations, see [Logging and monitoring in Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_security_incident-response.html#orgs_cloudtrail-integration) in the Organizations User Guide.<br>Additionally, the `AccountJoinedOrganization` event is logged in CloudTrail and is available only in the management account's event history. This event includes `joinedMethod:Created` and `joinedTime` fields to provide context on how and when the account joined the organization.<br>The user who calls the API to create an account must have the `organizations:CreateAccount` permission. If you enabled all features in the organization, Organizations creates the required service-linked role named `AWSServiceRoleForOrganizations`. For more information, see [Organizations and service-linked roles](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html#orgs_integrate_services-using_slrs) in the Organizations User Guide.<br>If the request includes tags, then the requester must have the `organizations:TagResource` permission.<br>Organizations preconfigures the new member account with a role (named `OrganizationAccountAccessRole` by default) that grants users in the management account administrator permissions in the new member account. Principals in the management account can assume the role. Organizations clones the company name and address information for the new account from the organization's management account.<br>You can only call this operation from the management account.<br>For more information about creating accounts, see [Creating a member account in your organization](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_create.html) in the Organizations User Guide.<br>Important:<br>- When you create an account in an organization using the Organizations console, API, or CLI commands, the information required for the account to operate as a standalone account, such as a payment method is not automatically collected. If you must remove an account from your organization later, you can do so only after you provide the missing information. For more information, see [Considerations before removing an account from an organization](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_account-before-remove.html) in the Organizations User Guide.<br>- If you get an exception that indicates that you exceeded your account limits for the organization, contact [Amazon Web Services Support](https://console.aws.amazon.com/support/home#/).<br>- If you get an exception that indicates that the operation failed because your organization is still initializing, wait one hour and then try again. If the error persists, contact [Amazon Web Services Support](https://console.aws.amazon.com/support/home#/).<br>- It isn't recommended to use `CreateAccount` to create multiple temporary accounts, and using the `CreateAccount` API to close accounts is subject to a 30-day usage quota. For information on the requirements and process for closing an account, see [Closing a member account in your organization](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_close.html) in the Organizations User Guide.<br>Note:<br>When you create a member account with this operation, you can choose whether to create the account with the IAM User and Role Access to Billing Information switch enabled. If you enable it, IAM users and roles that have appropriate permissions can view billing information for the account. If you disable it, only the account root user can access billing information. For information about how to disable this switch for an account, see [Granting access to your billing information and tools](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/control-access-billing.html#grantaccess).
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.CreateAccount`
- CLI: `aws organizations create-account`
- boto3: `create_account` (client `organizations`)
- IAM actions: `organizations:CreateAccount`, `organizations:MoveAccount`, `organizations:TagResource`

Request (`CreateAccountRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Email` | string | yes | length 6..64; pattern `^[^\s@]+@[^\s@]+\.[^\s@]+$`; sensitive | The email address of the owner to assign to the new member account. This email address must not already be associated with another Amazon Web Services account. You must use a valid email address to complete account creation.<br>The rules for a valid email address:<br>- The address must be a minimum of 6 and a maximum of 64 characters long.<br>- All characters must be 7-bit ASCII characters.<br>- There must be one and only one @ symbol, which separates the local name from the domain name.<br>- The local name can't contain any of the following characters:<br>whitespace, " ' ( ) \< > [ ] : ; , \ \| % &<br>- The local name can't begin with a dot (.)<br>- The domain name can consist of only the characters [a-z],[A-Z],[0-9], hyphen (-), or dot (.)<br>- The domain name can't begin or end with a hyphen (-) or dot (.)<br>- The domain name must contain at least one dot<br>You can't access the root user of the account or remove an account that was created with an invalid email address. |
| `AccountName` | string | yes | length 1..50; pattern `^[\u0020-\u007E]+$`; sensitive | The friendly name of the member account. |
| `RoleName` | string | no | length 0..64; pattern `^[\w+=,.@-]{1,64}$` | The name of an IAM role that Organizations automatically preconfigures in the new member account. This role trusts the management account, allowing users in the management account to assume the role, as permitted by the management account administrator. The role has administrator permissions in the new member account.<br>If you don't specify this parameter, the role name defaults to `OrganizationAccountAccessRole`.<br>For more information about how to use this role to access the member account, see the following links:<br>- [Creating the OrganizationAccountAccessRole in an invited member account](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_access.html#orgs_manage_accounts_create-cross-account-role) in the Organizations User Guide<br>- Steps 2 and 3 in [IAM Tutorial: Delegate access across Amazon Web Services accounts using IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_cross-account-with-roles.html) in the IAM User Guide<br>The [regex pattern](http://wikipedia.org/wiki/regex) that is used to validate this parameter. The pattern can include uppercase letters, lowercase letters, digits with no spaces, and any of the following characters: =,.@- |
| `IamUserAccessToBilling` | [IAMUserAccessToBilling](shapes-1.md#iamuseraccesstobilling) | no |  | If set to `ALLOW`, the new account enables IAM users to access account billing information if they have the required permissions. If set to `DENY`, only the root user of the new account can access account billing information. For more information, see [About IAM access to the Billing and Cost Management console](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/grantaccess.html#ControllingAccessWebsite-Activate) in the Amazon Web Services Billing and Cost Management User Guide.<br>If you don't specify this parameter, the value defaults to `ALLOW`, and IAM users and roles with the required permissions can access billing information for the new account. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of tags that you want to attach to the newly created account. For each tag in the list, you must specify both a tag key and a value. You can set the value to an empty string, but you can't set it to `null`. For more information about tagging, see [Tagging Organizations resources](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_tagging.html) in the Organizations User Guide.<br>Note:<br>If any one of the tags is not valid or if you exceed the maximum allowed number of tags for an account, then the entire request fails and the account is not created. |

Response (`CreateAccountResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CreateAccountStatus` | [CreateAccountStatus](shapes-1.md#createaccountstatus) |  | A structure that contains details about the request to create an account. This response structure might not be fully populated when you first receive it because account creation is an asynchronous process. You can pass the returned `CreateAccountStatus` ID as a parameter to DescribeCreateAccountStatus to get status about the progress of the request at later times. You can also check the CloudTrail log for the `CreateAccountResult` event. For more information, see [Logging and monitoring in Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_security_incident-response.html) in the Organizations User Guide. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`FinalizingOrganizationException`](shapes-1.md#finalizingorganizationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

Example from the model (`smithy.api#examples` of `CreateAccount`, lines 2624-2637 of the model file, verbatim): To create a new account that is automatically part of the organization

```json
          {
            "title": "To create a new account that is automatically part of the organization",
            "documentation": "The owner of an organization creates a member account in the organization. The following example shows that when the organization owner creates the member account, the account is preconfigured with the name \"Production Account\" and an owner email address of susan@example.com.  An IAM role is automatically created using the default name because the roleName parameter is not used. AWS Organizations sends Susan a \"Welcome to AWS\" email:\n\n",
            "input": {
              "Email": "susan@example.com",
              "AccountName": "Production Account"
            },
            "output": {
              "CreateAccountStatus": {
                "State": "IN_PROGRESS",
                "Id": "car-examplecreateaccountrequestid111"
              }
            }
          }
```

### `CreateGovCloudAccount`

- This action is available if all of the following are true:<br>- You're authorized to create accounts in the Amazon Web Services GovCloud (US) Region. For more information on the Amazon Web Services GovCloud (US) Region, see the [Amazon Web Services GovCloud User Guide.](https://docs.aws.amazon.com/govcloud-us/latest/UserGuide/welcome.html)<br>- You already have an account in the Amazon Web Services GovCloud (US) Region that is paired with a management account of an organization in the commercial Region.<br>- You call this action from the management account of your organization in the commercial Region.<br>- You have the `organizations:CreateGovCloudAccount` permission.<br>Organizations automatically creates the required service-linked role named `AWSServiceRoleForOrganizations`. For more information, see [Organizations and service-linked roles](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html#orgs_integrate_services-using_slrs) in the Organizations User Guide.<br>Amazon Web Services automatically enables CloudTrail for Amazon Web Services GovCloud (US) accounts, but you should also do the following:<br>- Verify that CloudTrail is enabled to store logs.<br>- Create an Amazon S3 bucket for CloudTrail log storage.<br>For more information, see [Verifying CloudTrail Is Enabled](https://docs.aws.amazon.com/govcloud-us/latest/UserGuide/verifying-cloudtrail.html) in the Amazon Web Services GovCloud User Guide.<br>If the request includes tags, then the requester must have the `organizations:TagResource` permission. The tags are attached to the commercial account associated with the GovCloud account, rather than the GovCloud account itself. To add tags to the GovCloud account, call the TagResource operation in the GovCloud Region after the new GovCloud account exists.<br>You call this action from the management account of your organization in the commercial Region to create a standalone Amazon Web Services account in the Amazon Web Services GovCloud (US) Region. After the account is created, the management account of an organization in the Amazon Web Services GovCloud (US) Region can invite it to that organization. For more information on inviting standalone accounts in the Amazon Web Services GovCloud (US) to join an organization, see [Organizations](https://docs.aws.amazon.com/govcloud-us/latest/UserGuide/govcloud-organizations.html) in the Amazon Web Services GovCloud User Guide.<br>Calling `CreateGovCloudAccount` is an asynchronous request that Amazon Web Services performs in the background. Because `CreateGovCloudAccount` operates asynchronously, it can return a successful completion message even though account initialization might still be in progress. You might need to wait a few minutes before you can successfully access the account. To check the status of the request, do one of the following:<br>- Use the `Id` response element from this operation to provide as a parameter to the DescribeCreateAccountStatus operation.<br>- Check the CloudTrail log for the `CreateAccountResult` event. For information on using CloudTrail with Organizations, see [Logging and monitoring in Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_security_incident-response.html) in the Organizations User Guide.<br>Additionally, the `AccountJoinedOrganization` event is logged in CloudTrail and is available only in the management account's event history only for the linked commercial account. This event includes `joinedMethod:Created` and `joinedTime` fields to provide context on how and when the account joined the organization.<br>When you call the `CreateGovCloudAccount` action, you create two accounts: a standalone account in the Amazon Web Services GovCloud (US) Region and an associated account in the commercial Region for billing and support purposes. The account in the commercial Region is automatically a member of the organization whose credentials made the request. Both accounts are associated with the same email address.<br>A role is created in the new account in the commercial Region that allows the management account in the organization in the commercial Region to assume it. An Amazon Web Services GovCloud (US) account is then created and associated with the commercial account that you just created. A role is also created in the new Amazon Web Services GovCloud (US) account that can be assumed by the Amazon Web Services GovCloud (US) account that is associated with the management account of the commercial organization. For more information and to view a diagram that explains how account access works, see [Organizations](https://docs.aws.amazon.com/govcloud-us/latest/UserGuide/govcloud-organizations.html) in the Amazon Web Services GovCloud User Guide.<br>For more information about creating accounts, see [Creating a member account in your organization](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_create.html) in the Organizations User Guide.<br>Important:<br>- When you create an account in an organization using the Organizations console, API, or CLI commands, the information required for the account to operate as a standalone account is not automatically collected. This includes a payment method and signing the end user license agreement (EULA). If you must remove an account from your organization later, you can do so only after you provide the missing information. For more information, see [Considerations before removing an account from an organization](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_account-before-remove.html) in the Organizations User Guide.<br>- If you get an exception that indicates that you exceeded your account limits for the organization, contact [Amazon Web Services Support](https://console.aws.amazon.com/support/home#/).<br>- If you get an exception that indicates that the operation failed because your organization is still initializing, wait one hour and then try again. If the error persists, contact [Amazon Web Services Support](https://console.aws.amazon.com/support/home#/).<br>- Using `CreateGovCloudAccount` to create multiple temporary accounts isn't recommended. You can only close an account from the Amazon Web Services Billing and Cost Management console, and you must be signed in as the root user. For information on the requirements and process for closing an account, see [Closing a member account in your organization](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_close.html) in the Organizations User Guide.<br>Note:<br>When you create a member account with this operation, you can choose whether to create the account with the IAM User and Role Access to Billing Information switch enabled. If you enable it, IAM users and roles that have appropriate permissions can view billing information for the account. If you disable it, only the account root user can access billing information. For information about how to disable this switch for an account, see [Granting access to your billing information and tools](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/grantaccess.html).
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.CreateGovCloudAccount`
- CLI: `aws organizations create-gov-cloud-account`
- boto3: `create_gov_cloud_account` (client `organizations`)
- IAM actions: `organizations:CreateGovCloudAccount`, `organizations:TagResource`

Request (`CreateGovCloudAccountRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Email` | string | yes | length 6..64; pattern `^[^\s@]+@[^\s@]+\.[^\s@]+$`; sensitive | Specifies the email address of the owner to assign to the new member account in the commercial Region. This email address must not already be associated with another Amazon Web Services account. You must use a valid email address to complete account creation.<br>The rules for a valid email address:<br>- The address must be a minimum of 6 and a maximum of 64 characters long.<br>- All characters must be 7-bit ASCII characters.<br>- There must be one and only one @ symbol, which separates the local name from the domain name.<br>- The local name can't contain any of the following characters:<br>whitespace, " ' ( ) \< > [ ] : ; , \ \| % &<br>- The local name can't begin with a dot (.)<br>- The domain name can consist of only the characters [a-z],[A-Z],[0-9], hyphen (-), or dot (.)<br>- The domain name can't begin or end with a hyphen (-) or dot (.)<br>- The domain name must contain at least one dot<br>You can't access the root user of the account or remove an account that was created with an invalid email address. Like all request parameters for `CreateGovCloudAccount`, the request for the email address for the Amazon Web Services GovCloud (US) account originates from the commercial Region, not from the Amazon Web Services GovCloud (US) Region. |
| `AccountName` | string | yes | length 1..50; pattern `^[\u0020-\u007E]+$`; sensitive | The friendly name of the member account.<br>The account name can consist of only the characters [a-z],[A-Z],[0-9], hyphen (-), or dot (.) You can't separate characters with a dash (–). |
| `RoleName` | string | no | length 0..64; pattern `^[\w+=,.@-]{1,64}$` | (Optional)<br>The name of an IAM role that Organizations automatically preconfigures in the new member accounts in both the Amazon Web Services GovCloud (US) Region and in the commercial Region. This role trusts the management account, allowing users in the management account to assume the role, as permitted by the management account administrator. The role has administrator permissions in the new member account.<br>If you don't specify this parameter, the role name defaults to `OrganizationAccountAccessRole`.<br>For more information about how to use this role to access the member account, see the following links:<br>- [Creating the OrganizationAccountAccessRole in an invited member account](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_access.html#orgs_manage_accounts_create-cross-account-role) in the Organizations User Guide<br>- Steps 2 and 3 in [IAM Tutorial: Delegate access across Amazon Web Services accounts using IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_cross-account-with-roles.html) in the IAM User Guide<br>The [regex pattern](http://wikipedia.org/wiki/regex) that is used to validate this parameter. The pattern can include uppercase letters, lowercase letters, digits with no spaces, and any of the following characters: =,.@- |
| `IamUserAccessToBilling` | [IAMUserAccessToBilling](shapes-1.md#iamuseraccesstobilling) | no |  | If set to `ALLOW`, the new linked account in the commercial Region enables IAM users to access account billing information if they have the required permissions. If set to `DENY`, only the root user of the new account can access account billing information. For more information, see [About IAM access to the Billing and Cost Management console](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/grantaccess.html#ControllingAccessWebsite-Activate) in the Amazon Web Services Billing and Cost Management User Guide.<br>If you don't specify this parameter, the value defaults to `ALLOW`, and IAM users and roles with the required permissions can access billing information for the new account. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of tags that you want to attach to the newly created account. These tags are attached to the commercial account associated with the GovCloud account, and not to the GovCloud account itself. To add tags to the actual GovCloud account, call the TagResource operation in the GovCloud region after the new GovCloud account exists.<br>For each tag in the list, you must specify both a tag key and a value. You can set the value to an empty string, but you can't set it to `null`. For more information about tagging, see [Tagging Organizations resources](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_tagging.html) in the Organizations User Guide.<br>Note:<br>If any one of the tags is not valid or if you exceed the maximum allowed number of tags for an account, then the entire request fails and the account is not created. |

Response (`CreateGovCloudAccountResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CreateAccountStatus` | [CreateAccountStatus](shapes-1.md#createaccountstatus) |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`FinalizingOrganizationException`](shapes-1.md#finalizingorganizationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

### `CreateOrganization`

- Creates an Amazon Web Services organization. The account whose user is calling the `CreateOrganization` operation automatically becomes the [management account](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account) of the new organization.<br>This operation must be called using credentials from the account that is to become the new organization's management account. The principal must also have the relevant IAM permissions.<br>By default (or if you set the `FeatureSet` parameter to `ALL`), the new organization is created with all features enabled and service control policies automatically enabled in the root. If you instead choose to create the organization supporting only the consolidated billing features by setting the `FeatureSet` parameter to `CONSOLIDATED_BILLING`, no policy types are enabled by default and you can't use organization policies.<br>The `AccountJoinedOrganization` event is logged in CloudTrail and is available only in the management account's event history. This event includes `joinedMethod:INVITED` and `joinedTime` fields to provide context on how and when the account joined the organization.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.CreateOrganization`
- CLI: `aws organizations create-organization`
- boto3: `create_organization` (client `organizations`)
- IAM actions: `organizations:CreateOrganization`

Request (`CreateOrganizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeatureSet` | [OrganizationFeatureSet](shapes-1.md#organizationfeatureset) | no |  | Specifies the feature set supported by the new organization. Each feature set supports different levels of functionality.<br>- `CONSOLIDATED_BILLING`: All member accounts have their bills consolidated to and paid by the management account. For more information, see [Consolidated billing](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#feature-set-cb-only) in the Organizations User Guide.<br>The consolidated billing feature subset isn't available for organizations in the Amazon Web Services GovCloud (US) Region.<br>- `ALL`: In addition to all the features supported by the consolidated billing feature set, the management account can also apply any policy type to any member account in the organization. For more information, see [All features](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#feature-set-all) in the Organizations User Guide. |

Response (`CreateOrganizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Organization` | [Organization](shapes-1.md#organization) |  | A structure that contains details about the newly created organization. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccessDeniedForDependencyException`](shapes-1.md#accessdeniedfordependencyexception), [`AlreadyInOrganizationException`](shapes-1.md#alreadyinorganizationexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `CreateOrganization`, lines 3044-3063 of the model file, verbatim): To create a new organization with all features enabled

```json
          {
            "title": "To create a new organization with all features enabled",
            "documentation": "Bill wants to create an organization using credentials from account 111111111111. The following example shows that the account becomes the master account in the new organization. Because he does not specify a feature set, the new organization defaults to all features enabled and service control policies enabled on the root:\n\n",
            "output": {
              "Organization": {
                "AvailablePolicyTypes": [
                  {
                    "Status": "ENABLED",
                    "Type": "SERVICE_CONTROL_POLICY"
                  }
                ],
                "MasterAccountId": "111111111111",
                "MasterAccountArn": "arn:aws:organizations::111111111111:account/o-exampleorgid/111111111111",
                "MasterAccountEmail": "bill@example.com",
                "FeatureSet": "ALL",
                "Id": "o-exampleorgid",
                "Arn": "arn:aws:organizations::111111111111:organization/o-exampleorgid"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateOrganization`, lines 3064-3081 of the model file, verbatim): To create a new organization with consolidated billing features only

```json
          {
            "title": "To create a new organization with consolidated billing features only",
            "documentation": "In the following example, Bill creates an organization using credentials from account 111111111111, and configures the organization to support only the consolidated billing feature set:\n\n",
            "input": {
              "FeatureSet": "CONSOLIDATED_BILLING"
            },
            "output": {
              "Organization": {
                "AvailablePolicyTypes": [],
                "MasterAccountId": "111111111111",
                "MasterAccountArn": "arn:aws:organizations::111111111111:account/o-exampleorgid/111111111111",
                "MasterAccountEmail": "bill@example.com",
                "FeatureSet": "CONSOLIDATED_BILLING",
                "Id": "o-exampleorgid",
                "Arn": "arn:aws:organizations::111111111111:organization/o-exampleorgid"
              }
            }
          }
```

### `CreateOrganizationalUnit`

- Creates an organizational unit (OU) within a root or parent OU. An OU is a container for accounts that enables you to organize your accounts to apply policies according to your business requirements. The number of levels deep that you can nest OUs is dependent upon the policy types enabled for that root. For service control policies, the limit is five.<br>For more information about OUs, see [Managing organizational units (OUs)](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_ous.html) in the Organizations User Guide.<br>If the request includes tags, then the requester must have the `organizations:TagResource` permission.<br>You can only call this operation from the management account.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.CreateOrganizationalUnit`
- CLI: `aws organizations create-organizational-unit`
- boto3: `create_organizational_unit` (client `organizations`)
- IAM actions: `organizations:CreateOrganizationalUnit`, `organizations:TagResource`

Request (`CreateOrganizationalUnitRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParentId` | string | yes | length 0..100; pattern `^(r-[0-9a-z]{4,32})\|(ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | ID for the parent root or OU that you want to create the new OU in.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for a parent ID string requires one of the following:<br>- Root - A string that begins with "r-" followed by from 4 to 32 lowercase letters or digits.<br>- Organizational unit (OU) - A string that begins with "ou-" followed by from 4 to 32 lowercase letters or digits (the ID of the root that the OU is in). This string is followed by a second "-" dash and from 8 to 32 additional lowercase letters or digits. |
| `Name` | string | yes | length 1..128; pattern `^[\s\S]*$` | The friendly name to assign to the new OU. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of tags that you want to attach to the newly created OU. For each tag in the list, you must specify both a tag key and a value. You can set the value to an empty string, but you can't set it to `null`. For more information about tagging, see [Tagging Organizations resources](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_tagging.html) in the Organizations User Guide.<br>Note:<br>If any one of the tags is not valid or if you exceed the allowed number of tags for an OU, then the entire request fails and the OU is not created. |

Response (`CreateOrganizationalUnitResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrganizationalUnit` | [OrganizationalUnit](shapes-1.md#organizationalunit) |  | A structure that contains details about the newly created OU. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`DuplicateOrganizationalUnitException`](shapes-1.md#duplicateorganizationalunitexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ParentNotFoundException`](shapes-1.md#parentnotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `CreateOrganizationalUnit`, lines 3153-3167 of the model file, verbatim): To create a new organization unit

```json
          {
            "title": "To create a new organization unit",
            "documentation": "The following example shows how to create an OU that is named AccountingOU. The new OU is directly under the root.:\n\n",
            "input": {
              "ParentId": "r-examplerootid111",
              "Name": "AccountingOU"
            },
            "output": {
              "OrganizationalUnit": {
                "Id": "ou-examplerootid111-exampleouid111",
                "Arn": "arn:aws:organizations::111111111111:ou/o-exampleorgid/ou-examplerootid111-exampleouid111",
                "Name": "AccountingOU"
              }
            }
          }
```

### `CreatePolicy`

- Creates a policy of a specified type that you can attach to a root, an organizational unit (OU), or an individual Amazon Web Services account.<br>For more information about policies and their use, see [Managing Organizations policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies.html).<br>If the request includes tags, then the requester must have the `organizations:TagResource` permission.<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.CreatePolicy`
- CLI: `aws organizations create-policy`
- boto3: `create_policy` (client `organizations`)
- IAM actions: `organizations:CreatePolicy`, `organizations:TagResource`

Request (`CreatePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Content` | string | yes | length 1..; pattern `^[\s\S]*$` | The policy text content to add to the new policy. The text that you supply must adhere to the rules of the policy type you specify in the `Type` parameter.<br>The maximum size of a policy document depends on the policy's type. For more information, see [Maximum and minimum values](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_reference_limits.html#min-max-values) in the Organizations User Guide. |
| `Description` | string | yes | length 0..512; pattern `^[\s\S]*$` | An optional description to assign to the policy. |
| `Name` | string | yes | length 1..128; pattern `^[\s\S]*$` | The friendly name to assign to the policy.<br>The [regex pattern](http://wikipedia.org/wiki/regex) that is used to validate this parameter is a string of any of the characters in the ASCII character range. |
| `Type` | [PolicyType](shapes-1.md#policytype) | yes |  | The type of policy to create. You can specify one of the following values:<br>- [SERVICE_CONTROL_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scp.html)<br>- [RESOURCE_CONTROL_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps.html)<br>- [DECLARATIVE_POLICY_EC2](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_declarative.html)<br>- [BACKUP_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_backup.html)<br>- [TAG_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_tag-policies.html)<br>- [CHATBOT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_chatbot.html)<br>- [AISERVICES_OPT_OUT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_ai-opt-out.html)<br>- [SECURITYHUB_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_security_hub.html)<br>- [UPGRADE_ROLLOUT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_upgrade_rollout.html)<br>- [INSPECTOR_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_inspector.html)<br>- [BEDROCK_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_bedrock.html)<br>- [S3_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_s3.html)<br>- [NETWORK_SECURITY_DIRECTOR_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_network_security_director.html)<br>- [GUARDDUTY_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_guardduty.html)<br>- [SECURITYHUB_CSPM_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_security_hub_cspm.html) |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of tags that you want to attach to the newly created policy. For each tag in the list, you must specify both a tag key and a value. You can set the value to an empty string, but you can't set it to `null`. For more information about tagging, see [Tagging Organizations resources](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_tagging.html) in the Organizations User Guide.<br>Note:<br>If any one of the tags is not valid or if you exceed the allowed number of tags for a policy, then the entire request fails and the policy is not created. |

Response (`CreatePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Policy` | [Policy](shapes-1.md#policy) |  | A structure that contains details about the newly created policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`DuplicatePolicyException`](shapes-1.md#duplicatepolicyexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`PolicyTypeNotAvailableForOrganizationException`](shapes-1.md#policytypenotavailablefororganizationexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

Example from the model (`smithy.api#examples` of `CreatePolicy`, lines 3259-3279 of the model file, verbatim): To create a service control policy

```json
          {
            "title": "To create a service control policy",
            "documentation": "The following example shows how to create a service control policy (SCP) that is named AllowAllS3Actions. The JSON string in the content parameter specifies the content in the policy. The parameter string is escaped with backslashes to ensure that the embedded double quotes in the JSON policy are treated as literals in the parameter, which itself is surrounded by double quotes:\n\n",
            "input": {
              "Content": "{\\\"Version\\\":\\\"2012-10-17\\\",\\\"Statement\\\":{\\\"Effect\\\":\\\"Allow\\\",\\\"Action\\\":\\\"s3:*\\\"}}",
              "Type": "SERVICE_CONTROL_POLICY",
              "Description": "Enables admins of attached accounts to delegate all S3 permissions",
              "Name": "AllowAllS3Actions"
            },
            "output": {
              "Policy": {
                "Content": "{\"Version\":\"2012-10-17\",\"Statement\":{\"Effect\":\"Allow\",\"Action\":\"s3:*\"}}",
                "PolicySummary": {
                  "Arn": "arn:aws:organizations::111111111111:policy/o-exampleorgid/service_control_policy/p-examplepolicyid111",
                  "Description": "Allows delegation of all S3 actions",
                  "Name": "AllowAllS3Actions",
                  "Type": "SERVICE_CONTROL_POLICY"
                }
              }
            }
          }
```

### `DeclineHandshake`

- Declines a Handshake.<br>Only the account that receives a handshake can call this operation. The sender of the handshake can use CancelHandshake to cancel if the handshake hasn't yet been responded to.<br>You can view canceled handshakes in API responses for 30 days before they are deleted.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.DeclineHandshake`
- CLI: `aws organizations decline-handshake`
- boto3: `decline_handshake` (client `organizations`)
- IAM actions: `organizations:DeclineHandshake`

Request (`DeclineHandshakeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HandshakeId` | string | yes | length 0..34; pattern `^h-[0-9a-z]{8,32}$` | ID for the handshake that you want to decline. You can get the ID from the ListHandshakesForAccount operation.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for handshake ID string requires "h-" followed by from 8 to 32 lowercase letters or digits. |

Response (`DeclineHandshakeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Handshake` | [Handshake](shapes-1.md#handshake) |  | A `Handshake` object. Contains details for the declined handshake. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`HandshakeAlreadyInStateException`](shapes-1.md#handshakealreadyinstateexception), [`HandshakeNotFoundException`](shapes-1.md#handshakenotfoundexception), [`InvalidHandshakeTransitionException`](shapes-1.md#invalidhandshaketransitionexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `DeclineHandshake`, lines 3376-3426 of the model file, verbatim): To decline a handshake sent from the master account

```json
          {
            "title": "To decline a handshake sent from the master account",
            "documentation": "The following example shows Susan declining an invitation to join Bill's organization. The DeclineHandshake operation returns a handshake object, showing that the state is now DECLINED:",
            "input": {
              "HandshakeId": "h-examplehandshakeid111"
            },
            "output": {
              "Handshake": {
                "Id": "h-examplehandshakeid111",
                "State": "DECLINED",
                "Resources": [
                  {
                    "Type": "ORGANIZATION",
                    "Value": "o-exampleorgid",
                    "Resources": [
                      {
                        "Type": "MASTER_EMAIL",
                        "Value": "bill@example.com"
                      },
                      {
                        "Type": "MASTER_NAME",
                        "Value": "Master Account"
                      }
                    ]
                  },
                  {
                    "Type": "ACCOUNT",
                    "Value": "222222222222"
                  },
                  {
                    "Type": "NOTES",
                    "Value": "This is an invitation to Susan's account to join the Bill's organization."
                  }
                ],
                "Parties": [
                  {
                    "Type": "ACCOUNT",
                    "Id": "222222222222"
                  },
                  {
                    "Type": "ORGANIZATION",
                    "Id": "o-exampleorgid"
                  }
                ],
                "Action": "INVITE",
                "RequestedTimestamp": "2016-11-30T19:27:58Z",
                "ExpirationTimestamp": "2016-12-15T19:27:58Z",
                "Arn": "arn:aws:organizations::111111111111:handshake/o-exampleorgid/invite/h-examplehandshakeid111"
              }
            }
          }
```

### `DeleteOrganization`

- Deletes the organization. You can delete an organization only by using credentials from the management account. The organization must be empty of member accounts.<br>When an organization is deleted, Organizations logs a membership event in CloudTrail. The event is an `AccountDepartedOrganization` event with `departureMethod:LEFT` and `departureTime`. This event is available only in the management account's event history.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.DeleteOrganization`
- CLI: `aws organizations delete-organization`
- boto3: `delete_organization` (client `organizations`)
- IAM actions: `organizations:DeleteOrganization`

Request: none

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OrganizationNotEmptyException`](shapes-1.md#organizationnotemptyexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteOrganizationalUnit`

- Deletes an organizational unit (OU) from a root or another OU. You must first remove all accounts and child OUs from the OU that you want to delete.<br>You can only call this operation from the management account.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.DeleteOrganizationalUnit`
- CLI: `aws organizations delete-organizational-unit`
- boto3: `delete_organizational_unit` (client `organizations`)
- IAM actions: `organizations:DeleteOrganizationalUnit`

Request (`DeleteOrganizationalUnitRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationalUnitId` | string | yes | length 0..68; pattern `^ou-[0-9a-z]{4,32}-[a-z0-9]{8,32}$` | ID for the organizational unit that you want to delete. You can get the ID from the ListOrganizationalUnitsForParent operation.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for an organizational unit ID string requires "ou-" followed by from 4 to 32 lowercase letters or digits (the ID of the root that contains the OU). This string is followed by a second "-" dash and from 8 to 32 additional lowercase letters or digits. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OrganizationalUnitNotEmptyException`](shapes-1.md#organizationalunitnotemptyexception), [`OrganizationalUnitNotFoundException`](shapes-1.md#organizationalunitnotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `DeleteOrganizationalUnit`, lines 3628-3634 of the model file, verbatim): To delete an organization unit

```json
          {
            "title": "To delete an organization unit",
            "documentation": "The following example shows how to delete an OU. The example assumes that you previously removed all accounts and other OUs from the OU:\n\n",
            "input": {
              "OrganizationalUnitId": "ou-examplerootid111-exampleouid111"
            }
          }
```

### `DeletePolicy`

- Deletes the specified policy from your organization. Before you perform this operation, you must first detach the policy from all organizational units (OUs), roots, and accounts.<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.DeletePolicy`
- CLI: `aws organizations delete-policy`
- boto3: `delete_policy` (client `organizations`)
- IAM actions: `organizations:DeletePolicy`

Request (`DeletePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyId` | string | yes | length 0..130; pattern `^p-[0-9a-zA-Z_]{8,128}$` | ID for the policy that you want to delete. You can get the ID from the ListPolicies or ListPoliciesForTarget operations.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for a policy ID string requires "p-" followed by from 8 to 128 lowercase or uppercase letters, digits, or the underscore character (\_). |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`PolicyInUseException`](shapes-1.md#policyinuseexception), [`PolicyNotFoundException`](shapes-1.md#policynotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

Example from the model (`smithy.api#examples` of `DeletePolicy`, lines 3693-3699 of the model file, verbatim): To delete a policy

```json
          {
            "title": "To delete a policy",
            "documentation": "The following example shows how to delete a policy from an organization. The example assumes that you previously detached the policy from all entities:\n\n",
            "input": {
              "PolicyId": "p-examplepolicyid111"
            }
          }
```

### `DeleteResourcePolicy`

- Deletes the resource policy from your organization.<br>You can only call this operation from the management account.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.DeleteResourcePolicy`
- CLI: `aws organizations delete-resource-policy`
- boto3: `delete_resource_policy` (client `organizations`)
- IAM actions: `organizations:DeleteResourcePolicy`

Request: none

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`ResourcePolicyNotFoundException`](shapes-1.md#resourcepolicynotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

### `DeregisterDelegatedAdministrator`

- Removes the specified member Amazon Web Services account as a delegated administrator for the specified Amazon Web Services service.<br>Important:<br>Deregistering a delegated administrator can have unintended impacts on the functionality of the enabled Amazon Web Services service. See the documentation for the enabled service before you deregister a delegated administrator so that you understand any potential impacts.<br>You can run this action only for Amazon Web Services services that support this feature. For a current list of services that support it, see the column Supports Delegated Administrator in the table at [Amazon Web Services Services that you can use with Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services_list.html) in the Organizations User Guide.<br>You can only call this operation from the management account.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.DeregisterDelegatedAdministrator`
- CLI: `aws organizations deregister-delegated-administrator`
- boto3: `deregister_delegated_administrator` (client `organizations`)
- IAM actions: `organizations:DeregisterDelegatedAdministrator`

Request (`DeregisterDelegatedAdministratorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 0..12; pattern `^\d{12}$` | The account ID number of the member account in the organization that you want to deregister as a delegated administrator. |
| `ServicePrincipal` | string | yes | length 1..128; pattern `^[\w+=,.@-]*$` | The service principal name of an Amazon Web Services service for which the account is a delegated administrator.<br>Delegated administrator privileges are revoked for only the specified Amazon Web Services service from the member account. If the specified service is the only service for which the member account is a delegated administrator, the operation also revokes Organizations read action permissions. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountNotFoundException`](shapes-1.md#accountnotfoundexception), [`AccountNotRegisteredException`](shapes-1.md#accountnotregisteredexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

### `DescribeAccount`

- Retrieves Organizations-related information about the specified account.<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.DescribeAccount`
- CLI: `aws organizations describe-account`
- boto3: `describe_account` (client `organizations`)
- IAM actions: `organizations:DescribeAccount`

Request (`DescribeAccountRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 0..12; pattern `^\d{12}$` | The unique identifier (ID) of the Amazon Web Services account that you want information about. You can get the ID from the ListAccounts or ListAccountsForParent operations.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for an account ID string requires exactly 12 digits. |

Response (`DescribeAccountResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Account` | [Account](shapes-1.md#account) |  | A structure that contains information about the requested account.<br>Important:<br>The `Status` parameter in the API response will be retired on September 9, 2026. Although both the account `State` and account `Status` parameters are currently available in the Organizations APIs (`DescribeAccount`, `ListAccounts`, `ListAccountsForParent`), we recommend that you update your scripts or other code to use the `State` parameter instead of `Status` before September 9, 2026. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountNotFoundException`](shapes-1.md#accountnotfoundexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `DescribeAccount`, lines 3853-3867 of the model file, verbatim): To get the details about an account

```json
          {
            "title": "To get the details about an account",
            "documentation": "The following example shows a user in the master account (111111111111) asking for details about account 555555555555:",
            "input": {
              "AccountId": "555555555555"
            },
            "output": {
              "Account": {
                "Arn": "arn:aws:organizations::111111111111:account/o-exampleorgid/555555555555",
                "Id": "555555555555",
                "Email": "anika@example.com",
                "Name": "Beta Account"
              }
            }
          }
```

### `DescribeCreateAccountStatus`

- Retrieves the current status of an asynchronous request to create an account.<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.DescribeCreateAccountStatus`
- CLI: `aws organizations describe-create-account-status`
- boto3: `describe_create_account_status` (client `organizations`)
- IAM actions: `organizations:DescribeCreateAccountStatus`

Request (`DescribeCreateAccountStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreateAccountRequestId` | string | yes | length 0..36; pattern `^car-[a-z0-9]{8,32}$` | Specifies the `Id` value that uniquely identifies the `CreateAccount` request. You can get the value from the `CreateAccountStatus.Id` response in an earlier CreateAccount request, or from the ListCreateAccountStatus operation.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for a create account request ID string requires "car-" followed by from 8 to 32 lowercase letters or digits. |

Response (`DescribeCreateAccountStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CreateAccountStatus` | [CreateAccountStatus](shapes-1.md#createaccountstatus) |  | A structure that contains the current status of an account creation request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`CreateAccountStatusNotFoundException`](shapes-1.md#createaccountstatusnotfoundexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

Example from the model (`smithy.api#examples` of `DescribeCreateAccountStatus`, lines 3934-3947 of the model file, verbatim): To get information about a request to create an account

```json
          {
            "title": "To get information about a request to create an account",
            "documentation": "The following example shows how to request the status about a previous request to create an account in an organization. This operation can be called only by a principal from the organization's master account. In the example, the specified \"createAccountRequestId\" comes from the response of the original call to \"CreateAccount\":",
            "input": {
              "CreateAccountRequestId": "car-exampleaccountcreationrequestid"
            },
            "output": {
              "CreateAccountStatus": {
                "State": "SUCCEEDED",
                "AccountId": "333333333333",
                "Id": "car-exampleaccountcreationrequestid"
              }
            }
          }
```

### `DescribeEffectivePolicy`

- Returns the contents of the effective policy for specified policy type and account. The effective policy is the aggregation of any policies of the specified type that the account inherits, plus any policy of that type that is directly attached to the account.<br>This operation applies only to management policies. It does not apply to authorization policies: service control policies (SCPs) and resource control policies (RCPs).<br>For more information about policy inheritance, see [Understanding management policy inheritance](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_inheritance_mgmt.html) in the Organizations User Guide.<br>You can call this operation from any account in a organization.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.DescribeEffectivePolicy`
- CLI: `aws organizations describe-effective-policy`
- boto3: `describe_effective_policy` (client `organizations`)
- IAM actions: `organizations:DescribeEffectivePolicy`

Request (`DescribeEffectivePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyType` | [EffectivePolicyType](shapes-1.md#effectivepolicytype) | yes |  | The type of policy that you want information about. You can specify one of the following values:<br>- [DECLARATIVE_POLICY_EC2](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_declarative.html)<br>- [BACKUP_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_backup.html)<br>- [TAG_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_tag-policies.html)<br>- [CHATBOT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_chatbot.html)<br>- [AISERVICES_OPT_OUT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_ai-opt-out.html)<br>- [SECURITYHUB_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_security_hub.html)<br>- [UPGRADE_ROLLOUT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_upgrade_rollout.html)<br>- [INSPECTOR_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_inspector.html)<br>- [BEDROCK_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_bedrock.html)<br>- [S3_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_s3.html)<br>- [NETWORK_SECURITY_DIRECTOR_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_network_security_director.html)<br>- [GUARDDUTY_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_guardduty.html)<br>- [SECURITYHUB_CSPM_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_security_hub_cspm.html) |
| `TargetId` | string | no | length 0..100; pattern `^(r-[0-9a-z]{4,32})\|(\d{12})\|(ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | When you're signed in as the management account, specify the ID of the account that you want details about. Specifying an organization root or organizational unit (OU) as the target is not supported. |

Response (`DescribeEffectivePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EffectivePolicy` | [EffectivePolicy](shapes-1.md#effectivepolicy) |  | The contents of the effective policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`EffectivePolicyNotFoundException`](shapes-1.md#effectivepolicynotfoundexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TargetNotFoundException`](shapes-1.md#targetnotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

### `DescribeHandshake`

- Returns details for a handshake. A handshake is the secure exchange of information between two Amazon Web Services accounts: a sender and a recipient.<br>You can view `ACCEPTED`, `DECLINED`, or `CANCELED` handshakes in API Responses for 30 days before they are deleted.<br>You can call this operation from any account in a organization.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.DescribeHandshake`
- CLI: `aws organizations describe-handshake`
- boto3: `describe_handshake` (client `organizations`)
- IAM actions: `organizations:DescribeHandshake`

Request (`DescribeHandshakeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HandshakeId` | string | yes | length 0..34; pattern `^h-[0-9a-z]{8,32}$` | ID for the handshake that you want information about.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for handshake ID string requires "h-" followed by from 8 to 32 lowercase letters or digits. |

Response (`DescribeHandshakeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Handshake` | [Handshake](shapes-1.md#handshake) |  | A `Handshake` object. Contains details for the handshake. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`HandshakeNotFoundException`](shapes-1.md#handshakenotfoundexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `DescribeHandshake`, lines 4087-4133 of the model file, verbatim): To get information about a handshake

```json
          {
            "title": "To get information about a handshake",
            "documentation": "The following example shows you how to request details about a handshake. The handshake ID comes either from the original call to \"InviteAccountToOrganization\", or from a call to \"ListHandshakesForAccount\" or \"ListHandshakesForOrganization\":",
            "input": {
              "HandshakeId": "h-examplehandshakeid111"
            },
            "output": {
              "Handshake": {
                "Id": "h-examplehandshakeid111",
                "State": "OPEN",
                "Resources": [
                  {
                    "Type": "ORGANIZATION",
                    "Value": "o-exampleorgid",
                    "Resources": [
                      {
                        "Type": "MASTER_EMAIL",
                        "Value": "bill@example.com"
                      },
                      {
                        "Type": "MASTER_NAME",
                        "Value": "Master Account"
                      }
                    ]
                  },
                  {
                    "Type": "ACCOUNT",
                    "Value": "333333333333"
                  }
                ],
                "Parties": [
                  {
                    "Type": "ORGANIZATION",
                    "Id": "o-exampleorgid"
                  },
                  {
                    "Type": "ACCOUNT",
                    "Id": "333333333333"
                  }
                ],
                "Action": "INVITE",
                "RequestedTimestamp": "2016-11-30T17:24:58.046Z",
                "ExpirationTimestamp": "2016-11-30T17:24:58.046Z",
                "Arn": "arn:aws:organizations::111111111111:handshake/o-exampleorgid/invite/h-examplehandshakeid111"
              }
            }
          }
```

### `DescribeOrganization`

- Retrieves information about the organization that the user's account belongs to.<br>You can call this operation from any account in a organization.<br>Note:<br>Even if a policy type is shown as available in the organization, you can disable it separately at the root level with DisablePolicyType. Use ListRoots to see the status of policy types for a specified root.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.DescribeOrganization`
- CLI: `aws organizations describe-organization`
- boto3: `describe_organization` (client `organizations`)
- IAM actions: `organizations:DescribeOrganization`

Request: none

Response (`DescribeOrganizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Organization` | [Organization](shapes-1.md#organization) |  | A structure that contains information about the organization.<br>Important:<br>The `AvailablePolicyTypes` part of the response is deprecated, and you shouldn't use it in your apps. It doesn't include any policy type supported by Organizations other than SCPs. In the China (Ningxia) Region, no policy type is included. To determine which policy types are enabled in your organization, use the `ListRoots` operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `DescribeOrganization`, lines 4194-4212 of the model file, verbatim): To get information about an organization

```json
          {
            "title": "To get information about an organization",
            "documentation": "The following example shows how to request information about the current user's organization:/n/n",
            "output": {
              "Organization": {
                "MasterAccountArn": "arn:aws:organizations::111111111111:account/o-exampleorgid/111111111111",
                "MasterAccountEmail": "bill@example.com",
                "Id": "o-exampleorgid",
                "FeatureSet": "ALL",
                "Arn": "arn:aws:organizations::111111111111:organization/o-exampleorgid",
                "AvailablePolicyTypes": [
                  {
                    "Status": "ENABLED",
                    "Type": "SERVICE_CONTROL_POLICY"
                  }
                ]
              }
            }
          }
```

### `DescribeOrganizationalUnit`

- Retrieves information about an organizational unit (OU).<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.DescribeOrganizationalUnit`
- CLI: `aws organizations describe-organizational-unit`
- boto3: `describe_organizational_unit` (client `organizations`)
- IAM actions: `organizations:DescribeOrganizationalUnit`

Request (`DescribeOrganizationalUnitRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationalUnitId` | string | yes | length 0..68; pattern `^ou-[0-9a-z]{4,32}-[a-z0-9]{8,32}$` | ID for the organizational unit that you want details about. You can get the ID from the ListOrganizationalUnitsForParent operation.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for an organizational unit ID string requires "ou-" followed by from 4 to 32 lowercase letters or digits (the ID of the root that contains the OU). This string is followed by a second "-" dash and from 8 to 32 additional lowercase letters or digits. |

Response (`DescribeOrganizationalUnitResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrganizationalUnit` | [OrganizationalUnit](shapes-1.md#organizationalunit) |  | A structure that contains details about the specified OU. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OrganizationalUnitNotFoundException`](shapes-1.md#organizationalunitnotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `DescribeOrganizationalUnit`, lines 4261-4274 of the model file, verbatim): To get information about an organizational unit

```json
          {
            "title": "To get information about an organizational unit",
            "documentation": "The following example shows how to request details about an OU:",
            "input": {
              "OrganizationalUnitId": "ou-examplerootid111-exampleouid111"
            },
            "output": {
              "OrganizationalUnit": {
                "Name": "Accounting Group",
                "Arn": "arn:aws:organizations::111111111111:ou/o-exampleorgid/ou-examplerootid111-exampleouid111",
                "Id": "ou-examplerootid111-exampleouid111"
              }
            }
          }
```

### `DescribePolicy`

- Retrieves information about a policy.<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.DescribePolicy`
- CLI: `aws organizations describe-policy`
- boto3: `describe_policy` (client `organizations`)
- IAM actions: `organizations:DescribePolicy`

Request (`DescribePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyId` | string | yes | length 0..130; pattern `^p-[0-9a-zA-Z_]{8,128}$` | ID for the policy that you want details about. You can get the ID from the ListPolicies or ListPoliciesForTarget operations.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for a policy ID string requires "p-" followed by from 8 to 128 lowercase or uppercase letters, digits, or the underscore character (\_). |

Response (`DescribePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Policy` | [Policy](shapes-1.md#policy) |  | A structure that contains details about the specified policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`PolicyNotFoundException`](shapes-1.md#policynotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

Example from the model (`smithy.api#examples` of `DescribePolicy`, lines 4341-4360 of the model file, verbatim): To get information about a policy

```json
          {
            "title": "To get information about a policy",
            "documentation": "The following example shows how to request information about a policy:/n/n",
            "input": {
              "PolicyId": "p-examplepolicyid111"
            },
            "output": {
              "Policy": {
                "Content": "{\\n  \\\"Version\\\": \\\"2012-10-17\\\",\\n  \\\"Statement\\\": [\\n    {\\n      \\\"Effect\\\": \\\"Allow\\\",\\n      \\\"Action\\\": \\\"*\\\",\\n      \\\"Resource\\\": \\\"*\\\"\\n    }\\n  ]\\n}",
                "PolicySummary": {
                  "Arn": "arn:aws:organizations::111111111111:policy/o-exampleorgid/service_control_policy/p-examplepolicyid111",
                  "Type": "SERVICE_CONTROL_POLICY",
                  "Id": "p-examplepolicyid111",
                  "AwsManaged": false,
                  "Name": "AllowAllS3Actions",
                  "Description": "Enables admins to delegate S3 permissions"
                }
              }
            }
          }
```

### `DescribeResourcePolicy`

- Retrieves information about a resource policy.<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.DescribeResourcePolicy`
- CLI: `aws organizations describe-resource-policy`
- boto3: `describe_resource_policy` (client `organizations`)
- IAM actions: `organizations:DescribeResourcePolicy`

Request: none

Response (`DescribeResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourcePolicy` | [ResourcePolicy](shapes-1.md#resourcepolicy) |  | A structure that contains details about the resource policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`ResourcePolicyNotFoundException`](shapes-1.md#resourcepolicynotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

### `DescribeResponsibilityTransfer`

- Returns details for a transfer. A transfer is an arrangement between two management accounts where one account designates the other with specified responsibilities for their organization.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.DescribeResponsibilityTransfer`
- CLI: `aws organizations describe-responsibility-transfer`
- boto3: `describe_responsibility_transfer` (client `organizations`)
- IAM actions: `organizations:DescribeResponsibilityTransfer`

Request (`DescribeResponsibilityTransferRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | pattern `^rt-[0-9a-z]{8,32}$` | ID for the transfer. |

Response (`DescribeResponsibilityTransferResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResponsibilityTransfer` | [ResponsibilityTransfer](shapes-1.md#responsibilitytransfer) |  | A `ResponsibilityTransfer` object. Contains details for a transfer. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResponsibilityTransferNotFoundException`](shapes-1.md#responsibilitytransfernotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

### `DetachPolicy`

- Detaches a policy from a target root, organizational unit (OU), or account.<br>Important:<br>If the policy being detached is a service control policy (SCP), the changes to permissions for Identity and Access Management (IAM) users and roles in affected accounts are immediate.<br>Every root, OU, and account must have at least one SCP attached. If you want to replace the default `FullAWSAccess` policy with an SCP that limits the permissions that can be delegated, you must attach the replacement SCP before you can remove the default SCP. This is the authorization strategy of an "[allow list](https://docs.aws.amazon.com/organizations/latest/userguide/SCP_strategies.html#orgs_policies_allowlist)". If you instead attach a second SCP and leave the `FullAWSAccess` SCP still attached, and specify `"Effect": "Deny"` in the second SCP to override the `"Effect": "Allow"` in the `FullAWSAccess` policy (or any other attached SCP), you're using the authorization strategy of a "[deny list](https://docs.aws.amazon.com/organizations/latest/userguide/SCP_strategies.html#orgs_policies_denylist)".<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.DetachPolicy`
- CLI: `aws organizations detach-policy`
- boto3: `detach_policy` (client `organizations`)
- IAM actions: `organizations:DetachPolicy`

Request (`DetachPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyId` | string | yes | length 0..130; pattern `^p-[0-9a-zA-Z_]{8,128}$` | ID for the policy you want to detach. You can get the ID from the ListPolicies or ListPoliciesForTarget operations.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for a policy ID string requires "p-" followed by from 8 to 128 lowercase or uppercase letters, digits, or the underscore character (\_). |
| `TargetId` | string | yes | length 0..100; pattern `^(r-[0-9a-z]{4,32})\|(\d{12})\|(ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | ID for the root, OU, or account that you want to detach the policy from. You can get the ID from the ListRoots, ListOrganizationalUnitsForParent, or ListAccounts operations.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for a target ID string requires one of the following:<br>- Root - A string that begins with "r-" followed by from 4 to 32 lowercase letters or digits.<br>- Account - A string that consists of exactly 12 digits.<br>- Organizational unit (OU) - A string that begins with "ou-" followed by from 4 to 32 lowercase letters or digits (the ID of the root that the OU is in). This string is followed by a second "-" dash and from 8 to 32 additional lowercase letters or digits. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`PolicyChangesInProgressException`](shapes-1.md#policychangesinprogressexception), [`PolicyNotAttachedException`](shapes-1.md#policynotattachedexception), [`PolicyNotFoundException`](shapes-1.md#policynotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TargetNotFoundException`](shapes-1.md#targetnotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

Example from the model (`smithy.api#examples` of `DetachPolicy`, lines 4568-4575 of the model file, verbatim): To detach a policy from a root, OU, or account

```json
          {
            "title": "To detach a policy from a root, OU, or account",
            "documentation": "The following example shows how to detach a policy from an OU:/n/n",
            "input": {
              "TargetId": "ou-examplerootid111-exampleouid111",
              "PolicyId": "p-examplepolicyid111"
            }
          }
```

### `DisableAWSServiceAccess`

- Disables the integration of an Amazon Web Services service (the service that is specified by `ServicePrincipal`) with Organizations. When you disable integration, the specified service no longer can create a [service-linked role](https://docs.aws.amazon.com/IAM/latest/UserGuide/using-service-linked-roles.html) in new accounts in your organization. This means the service can't perform operations on your behalf on any new accounts in your organization. The service can still perform operations in older accounts until the service completes its clean-up from Organizations.<br>Important:<br>We strongly recommend that you don't use this command to disable integration between Organizations and the specified Amazon Web Services service. Instead, use the console or commands that are provided by the specified service. This lets the trusted service perform any required initialization when enabling trusted access, such as creating any required resources and any required clean up of resources when disabling trusted access.<br>For information about how to disable trusted service access to your organization using the trusted service, see the Learn more link under the Supports Trusted Access column at [Amazon Web Services services that you can use with Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services_list.html). on this page.<br>If you disable access by using this command, it causes the following actions to occur:<br>- The service can no longer create a service-linked role in the accounts in your organization. This means that the service can't perform operations on your behalf on any new accounts in your organization. The service can still perform operations in older accounts until the service completes its clean-up from Organizations.<br>- The service can no longer perform tasks in the member accounts in the organization, unless those operations are explicitly permitted by the IAM policies that are attached to your roles. This includes any data aggregation from the member accounts to the management account, or to a delegated administrator account, where relevant.<br>- Some services detect this and clean up any remaining data or resources related to the integration, while other services stop accessing the organization but leave any historical data and configuration in place to support a possible re-enabling of the integration.<br>Using the other service's console or commands to disable the integration ensures that the other service is aware that it can clean up any resources that are required only for the integration. How the service cleans up its resources in the organization's accounts depends on that service. For more information, see the documentation for the other Amazon Web Services service.<br>After you perform the `DisableAWSServiceAccess` operation, the specified service can no longer perform operations in your organization's accounts<br>For more information about integrating other services with Organizations, including the list of services that work with Organizations, see [Using Organizations with other Amazon Web Services services](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html) in the Organizations User Guide.<br>You can only call this operation from the management account.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.DisableAWSServiceAccess`
- CLI: `aws organizations disable-aws-service-access`
- boto3: `disable_aws_service_access` (client `organizations`)
- IAM actions: `organizations:DisableAWSServiceAccess`

Request (`DisableAWSServiceAccessRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServicePrincipal` | string | yes | length 1..128; pattern `^[\w+=,.@-]*$` | The service principal name of the Amazon Web Services service for which you want to disable integration with your organization. This is typically in the form of a URL, such as `service-abbreviation.amazonaws.com`. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

### `DisablePolicyType`

- Disables an organizational policy type in a root. A policy of a certain type can be attached to entities in a root only if that type is enabled in the root. After you perform this operation, you no longer can attach policies of the specified type to that root or to any organizational unit (OU) or account in that root. You can undo this by using the EnablePolicyType operation.<br>This is an asynchronous request that Amazon Web Services performs in the background. If you disable a policy type for a root, it still appears enabled for the organization if [all features](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html) are enabled for the organization. Amazon Web Services recommends that you first use ListRoots to see the status of policy types for a specified root, and then use this operation.<br>You can only call this operation from the management account or a member account that is a delegated administrator.<br>To view the status of available policy types in the organization, use ListRoots.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.DisablePolicyType`
- CLI: `aws organizations disable-policy-type`
- boto3: `disable_policy_type` (client `organizations`)
- IAM actions: `organizations:DisablePolicyType`

Request (`DisablePolicyTypeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RootId` | string | yes | length 0..34; pattern `^r-[0-9a-z]{4,32}$` | ID for the root in which you want to disable a policy type. You can get the ID from the ListRoots operation.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for a root ID string requires "r-" followed by from 4 to 32 lowercase letters or digits. |
| `PolicyType` | [PolicyType](shapes-1.md#policytype) | yes |  | The policy type that you want to disable in this root. You can specify one of the following values:<br>- [SERVICE_CONTROL_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scp.html)<br>- [RESOURCE_CONTROL_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps.html)<br>- [DECLARATIVE_POLICY_EC2](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_declarative.html)<br>- [BACKUP_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_backup.html)<br>- [TAG_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_tag-policies.html)<br>- [CHATBOT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_chatbot.html)<br>- [AISERVICES_OPT_OUT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_ai-opt-out.html)<br>- [SECURITYHUB_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_security_hub.html)<br>- [UPGRADE_ROLLOUT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_upgrade_rollout.html)<br>- [INSPECTOR_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_inspector.html)<br>- [BEDROCK_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_bedrock.html)<br>- [S3_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_s3.html)<br>- [NETWORK_SECURITY_DIRECTOR_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_network_security_director.html)<br>- [GUARDDUTY_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_guardduty.html)<br>- [SECURITYHUB_CSPM_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_security_hub_cspm.html) |

Response (`DisablePolicyTypeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Root` | [Root](shapes-1.md#root) |  | A structure that shows the root with the updated list of enabled policy types. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`PolicyChangesInProgressException`](shapes-1.md#policychangesinprogressexception), [`PolicyTypeNotEnabledException`](shapes-1.md#policytypenotenabledexception), [`RootNotFoundException`](shapes-1.md#rootnotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

Example from the model (`smithy.api#examples` of `DisablePolicyType`, lines 4700-4715 of the model file, verbatim): To disable a policy type in a root

```json
          {
            "title": "To disable a policy type in a root",
            "documentation": "The following example shows how to disable the service control policy (SCP) policy type in a root. The response shows that the PolicyTypes response element no longer includes SERVICE_CONTROL_POLICY:/n/n",
            "input": {
              "RootId": "r-examplerootid111",
              "PolicyType": "SERVICE_CONTROL_POLICY"
            },
            "output": {
              "Root": {
                "PolicyTypes": [],
                "Name": "Root",
                "Id": "r-examplerootid111",
                "Arn": "arn:aws:organizations::111111111111:root/o-exampleorgid/r-examplerootid111"
              }
            }
          }
```

### `EnableAWSServiceAccess`

- Provides an Amazon Web Services service (the service that is specified by `ServicePrincipal`) with permissions to view the structure of an organization, create a [service-linked role](https://docs.aws.amazon.com/IAM/latest/UserGuide/using-service-linked-roles.html) in all the accounts in the organization, and allow the service to perform operations on behalf of the organization and its accounts. Establishing these permissions can be a first step in enabling the integration of an Amazon Web Services service with Organizations.<br>Important:<br>We recommend that you enable integration between Organizations and the specified Amazon Web Services service by using the console or commands that are provided by the specified service. Doing so ensures that the service is aware that it can create the resources that are required for the integration. How the service creates those resources in the organization's accounts depends on that service. For more information, see the documentation for the other Amazon Web Services service.<br>For more information about enabling services to integrate with Organizations, see [Using Organizations with other Amazon Web Services services](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html) in the Organizations User Guide.<br>You can only call this operation from the management account.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.EnableAWSServiceAccess`
- CLI: `aws organizations enable-aws-service-access`
- boto3: `enable_aws_service_access` (client `organizations`)
- IAM actions: `organizations:EnableAWSServiceAccess`

Request (`EnableAWSServiceAccessRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServicePrincipal` | string | yes | length 1..128; pattern `^[\w+=,.@-]*$` | The service principal name of the Amazon Web Services service for which you want to enable integration with your organization. This is typically in the form of a URL, such as `service-abbreviation.amazonaws.com`. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

### `EnableAllFeatures`

- Enables all features in an organization. This enables the use of organization policies that can restrict the services and actions that can be called in each account. Until you enable all features, you have access only to consolidated billing, and you can't use any of the advanced account administration features that Organizations supports. For more information, see [Enabling all features in your organization](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html) in the Organizations User Guide.<br>Important:<br>This operation is required only for organizations that were created explicitly with only the consolidated billing features enabled. Calling this operation sends a handshake to every invited account in the organization. The feature set change can be finalized and the additional features enabled only after all administrators in the invited accounts approve the change by accepting the handshake.<br>After you enable all features, you can separately enable or disable individual policy types in a root using EnablePolicyType and DisablePolicyType. To see the status of policy types in a root, use ListRoots.<br>After all invited member accounts accept the handshake, you finalize the feature set change by accepting the handshake that contains `"Action": "ENABLE_ALL_FEATURES"`. This completes the change.<br>After you enable all features in your organization, the management account in the organization can apply policies on all member accounts. These policies can restrict what users and even administrators in those accounts can do. The management account can apply policies that prevent accounts from leaving the organization. Ensure that your account administrators are aware of this.<br>You can only call this operation from the management account.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.EnableAllFeatures`
- CLI: `aws organizations enable-all-features`
- boto3: `enable_all_features` (client `organizations`)
- IAM actions: `organizations:EnableAllFeatures`

Request (`EnableAllFeaturesRequest`):

(no members)

Response (`EnableAllFeaturesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Handshake` | [Handshake](shapes-1.md#handshake) |  | A structure that contains details about the handshake created to support this request to enable all features in the organization. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`HandshakeConstraintViolationException`](shapes-1.md#handshakeconstraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `EnableAllFeatures`, lines 5086-5111 of the model file, verbatim): To enable all features in an organization

```json
          {
            "title": "To enable all features in an organization",
            "documentation": "This example shows the administrator asking all the invited accounts in the organization to approve enabling all features in the organization. AWS Organizations sends an email to the address that is registered with every invited member account asking the owner to approve the change by accepting the handshake that is sent. After all invited member accounts accept the handshake, the organization administrator can finalize the change to enable all features, and those with appropriate permissions can create policies and apply them to roots, OUs, and accounts:/n/n",
            "output": {
              "Handshake": {
                "Action": "ENABLE_ALL_FEATURES",
                "Arn": "arn:aws:organizations::111111111111:handshake/o-exampleorgid/enable_all_features/h-examplehandshakeid111",
                "ExpirationTimestamp": "2017-02-28T09:35:40.05Z",
                "Id": "h-examplehandshakeid111",
                "Parties": [
                  {
                    "Id": "o-exampleorgid",
                    "Type": "ORGANIZATION"
                  }
                ],
                "RequestedTimestamp": "2017-02-13T09:35:40.05Z",
                "Resources": [
                  {
                    "Type": "ORGANIZATION",
                    "Value": "o-exampleorgid"
                  }
                ],
                "State": "REQUESTED"
              }
            }
          }
```

### `EnablePolicyType`

- Enables a policy type in a root. After you enable a policy type in a root, you can attach policies of that type to the root, any organizational unit (OU), or account in that root. You can undo this by using the DisablePolicyType operation.<br>This is an asynchronous request that Amazon Web Services performs in the background. Amazon Web Services recommends that you first use ListRoots to see the status of policy types for a specified root, and then use this operation.<br>You can only call this operation from the management account or a member account that is a delegated administrator.<br>You can enable a policy type in a root only if that policy type is available in the organization. To view the status of available policy types in the organization, use ListRoots.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.EnablePolicyType`
- CLI: `aws organizations enable-policy-type`
- boto3: `enable_policy_type` (client `organizations`)
- IAM actions: `organizations:EnablePolicyType`

Request (`EnablePolicyTypeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RootId` | string | yes | length 0..34; pattern `^r-[0-9a-z]{4,32}$` | ID for the root in which you want to enable a policy type. You can get the ID from the ListRoots operation.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for a root ID string requires "r-" followed by from 4 to 32 lowercase letters or digits. |
| `PolicyType` | [PolicyType](shapes-1.md#policytype) | yes |  | The policy type that you want to enable. You can specify one of the following values:<br>- [SERVICE_CONTROL_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scp.html)<br>- [RESOURCE_CONTROL_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps.html)<br>- [DECLARATIVE_POLICY_EC2](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_declarative.html)<br>- [BACKUP_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_backup.html)<br>- [TAG_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_tag-policies.html)<br>- [CHATBOT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_chatbot.html)<br>- [AISERVICES_OPT_OUT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_ai-opt-out.html)<br>- [SECURITYHUB_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_security_hub.html)<br>- [UPGRADE_ROLLOUT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_upgrade_rollout.html)<br>- [INSPECTOR_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_inspector.html)<br>- [BEDROCK_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_bedrock.html)<br>- [S3_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_s3.html)<br>- [NETWORK_SECURITY_DIRECTOR_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_network_security_director.html)<br>- [GUARDDUTY_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_guardduty.html)<br>- [SECURITYHUB_CSPM_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_security_hub_cspm.html) |

Response (`EnablePolicyTypeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Root` | [Root](shapes-1.md#root) |  | A structure that shows the root with the updated list of enabled policy types. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`PolicyChangesInProgressException`](shapes-1.md#policychangesinprogressexception), [`PolicyTypeAlreadyEnabledException`](shapes-1.md#policytypealreadyenabledexception), [`PolicyTypeNotAvailableForOrganizationException`](shapes-1.md#policytypenotavailablefororganizationexception), [`RootNotFoundException`](shapes-1.md#rootnotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

Example from the model (`smithy.api#examples` of `EnablePolicyType`, lines 5185-5205 of the model file, verbatim): To enable a policy type in a root

```json
          {
            "title": "To enable a policy type in a root",
            "documentation": "The following example shows how to enable the service control policy (SCP) policy type in a root. The output shows a root object with a PolicyTypes response element showing that SCPs are now enabled:/n/n",
            "input": {
              "RootId": "r-examplerootid111",
              "PolicyType": "SERVICE_CONTROL_POLICY"
            },
            "output": {
              "Root": {
                "PolicyTypes": [
                  {
                    "Status": "ENABLED",
                    "Type": "SERVICE_CONTROL_POLICY"
                  }
                ],
                "Name": "Root",
                "Id": "r-examplerootid111",
                "Arn": "arn:aws:organizations::111111111111:root/o-exampleorgid/r-examplerootid111"
              }
            }
          }
```

### `InviteAccountToOrganization`

- Sends an invitation to another account to join your organization as a member account. Organizations sends email on your behalf to the email address that is associated with the other account's owner. The invitation is implemented as a Handshake whose details are in the response.<br>Important:<br>If you receive an exception that indicates that you exceeded your account limits for the organization or that the operation failed because your organization is still initializing, wait one hour and then try again. If the error persists after an hour, contact [Amazon Web Services Support](https://console.aws.amazon.com/support/home#/).<br>If the request includes tags, then the requester must have the `organizations:TagResource` permission.<br>You can only call this operation from the management account.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.InviteAccountToOrganization`
- CLI: `aws organizations invite-account-to-organization`
- boto3: `invite_account_to_organization` (client `organizations`)
- IAM actions: `organizations:InviteAccountToOrganization`, `organizations:TagResource`

Request (`InviteAccountToOrganizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Target` | [HandshakeParty](shapes-1.md#handshakeparty) | yes |  | The identifier (ID) of the Amazon Web Services account that you want to invite to join your organization. This is a JSON object that contains the following elements:<br>`{ "Type": "ACCOUNT", "Id": "< account id number >" }`<br>If you use the CLI, you can submit this as a single string, similar to the following example:<br>`--target Id=123456789012,Type=ACCOUNT`<br>If you specify `"Type": "ACCOUNT"`, you must provide the Amazon Web Services account ID number as the `Id`. If you specify `"Type": "EMAIL"`, you must specify the email address that is associated with the account.<br>`--target Id=diego@example.com,Type=EMAIL` |
| `Notes` | string | no | length 0..1024; pattern `^[\s\S]*$`; sensitive | Additional information that you want to include in the generated email to the recipient account owner. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of tags that you want to attach to the account when it becomes a member of the organization. For each tag in the list, you must specify both a tag key and a value. You can set the value to an empty string, but you can't set it to `null`. For more information about tagging, see [Tagging Organizations resources](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_tagging.html) in the Organizations User Guide.<br>Important:<br>Any tags in the request are checked for compliance with any applicable tag policies when the request is made. The request is rejected if the tags in the request don't match the requirements of the policy at that time. Tag policy compliance is not checked again when the invitation is accepted and the tags are actually attached to the account. That means that if the tag policy changes between the invitation and the acceptance, then that tags could potentially be non-compliant.<br>Note:<br>If any one of the tags is not valid or if you exceed the allowed number of tags for an account, then the entire request fails and invitations are not sent. |

Response (`InviteAccountToOrganizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Handshake` | [Handshake](shapes-1.md#handshake) |  | A structure that contains details about the handshake that is created to support this invitation request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountOwnerNotVerifiedException`](shapes-1.md#accountownernotverifiedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`DuplicateHandshakeException`](shapes-1.md#duplicatehandshakeexception), [`FinalizingOrganizationException`](shapes-1.md#finalizingorganizationexception), [`HandshakeConstraintViolationException`](shapes-1.md#handshakeconstraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `InviteAccountToOrganization`, lines 6146-6200 of the model file, verbatim): To invite an account to join an organization

```json
          {
            "title": "To invite an account to join an organization",
            "documentation": "The following example shows the admin of the master account owned by bill@example.com inviting the account owned by juan@example.com to join an organization.",
            "input": {
              "Notes": "This is a request for Juan's account to join Bill's organization",
              "Target": {
                "Type": "EMAIL",
                "Id": "juan@example.com"
              }
            },
            "output": {
              "Handshake": {
                "Action": "INVITE",
                "Arn": "arn:aws:organizations::111111111111:handshake/o-exampleorgid/invite/h-examplehandshakeid111",
                "ExpirationTimestamp": "2017-02-16T09:36:05.02Z",
                "Id": "h-examplehandshakeid111",
                "Parties": [
                  {
                    "Id": "o-exampleorgid",
                    "Type": "ORGANIZATION"
                  },
                  {
                    "Id": "juan@example.com",
                    "Type": "EMAIL"
                  }
                ],
                "RequestedTimestamp": "2017-02-01T09:36:05.02Z",
                "Resources": [
                  {
                    "Resources": [
                      {
                        "Type": "MASTER_EMAIL",
                        "Value": "bill@amazon.com"
                      },
                      {
                        "Type": "MASTER_NAME",
                        "Value": "Org Master Account"
                      },
                      {
                        "Type": "ORGANIZATION_FEATURE_SET",
                        "Value": "FULL"
                      }
                    ],
                    "Type": "ORGANIZATION",
                    "Value": "o-exampleorgid"
                  },
                  {
                    "Type": "EMAIL",
                    "Value": "juan@example.com"
                  }
                ],
                "State": "OPEN"
              }
            }
          }
```

### `InviteOrganizationToTransferResponsibility`

- Sends an invitation to another organization's management account to designate your account with the specified responsibilities for their organization. The invitation is implemented as a Handshake whose details are in the response.<br>You can only call this operation from the management account.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.InviteOrganizationToTransferResponsibility`
- CLI: `aws organizations invite-organization-to-transfer-responsibility`
- boto3: `invite_organization_to_transfer_responsibility` (client `organizations`)
- IAM actions: `organizations:InviteOrganizationToTransferResponsibility`, `organizations:TagResource`

Request (`InviteOrganizationToTransferResponsibilityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ResponsibilityTransferType](shapes-1.md#responsibilitytransfertype) | yes |  | The type of responsibility you want to designate to your organization. Currently, only `BILLING` is supported. |
| `Target` | [HandshakeParty](shapes-1.md#handshakeparty) | yes |  | A `HandshakeParty` object. Contains details for the account you want to invite. Currently, only `ACCOUNT` and `EMAIL` are supported. |
| `Notes` | string | no | length 0..1024; pattern `^[\s\S]*$`; sensitive | Additional information that you want to include in the invitation. |
| `StartTimestamp` | timestamp | yes |  | Timestamp when the recipient will begin managing the specified responsibilities. |
| `SourceName` | string | yes | length 1..128; pattern `^[ -~]+$`; sensitive | Name you want to assign to the transfer. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of tags that you want to attach to the transfer. For each tag in the list, you must specify both a tag key and a value. You can set the value to an empty string, but you can't set it to `null`. For more information about tagging, see [Tagging Organizations resources](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_tagging.html) in the Organizations User Guide.<br>Important:<br>Any tags in the request are checked for compliance with any applicable tag policies when the request is made. The request is rejected if the tags in the request don't match the requirements of the policy at that time. Tag policy compliance is not checked again when the invitation is accepted and the tags are actually attached to the transfer. That means that if the tag policy changes between the invitation and the acceptance, then that tags could potentially be non-compliant.<br>Note:<br>If any one of the tags is not valid or if you exceed the allowed number of tags for a transfer, then the entire request fails and invitations are not sent. |

Response (`InviteOrganizationToTransferResponsibilityResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Handshake` | [Handshake](shapes-1.md#handshake) |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`DuplicateHandshakeException`](shapes-1.md#duplicatehandshakeexception), [`HandshakeConstraintViolationException`](shapes-1.md#handshakeconstraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

### `LeaveOrganization`

- Removes a member account from its parent organization. This version of the operation is performed by the account that wants to leave. To remove a member account as a user in the management account, use RemoveAccountFromOrganization instead.<br>You can only call from operation from a member account.<br>When an account leaves an organization, Organizations logs a membership event in CloudTrail. The event is an `AccountDepartedOrganization` event with `departureMethod:LEFT` and `departureTime`. This event is available only in the management account's event history.<br>Important:<br>- The management account in an organization with all features enabled can set service control policies (SCPs) that can restrict what administrators of member accounts can do. This includes preventing them from successfully calling `LeaveOrganization` and leaving the organization.<br>- You can leave an organization as a member account only if the account is configured with the information required to operate as a standalone account. When you create an account in an organization using the Organizations console, API, or CLI commands, the information required of standalone accounts is not automatically collected. For each account that you want to make standalone, you must perform the following steps. If any of the steps are already completed for this account, that step doesn't appear.<br>- Choose a support plan<br>- Provide and verify the required contact information<br>- Provide a current payment method<br>Amazon Web Services uses the payment method to charge for any billable (not free tier) Amazon Web Services activity that occurs while the account isn't attached to an organization. For more information, see [Considerations before removing an account from an organization](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_account-before-remove.html) in the Organizations User Guide.<br>- The account that you want to leave must not be a delegated administrator account for any Amazon Web Services service enabled for your organization. If the account is a delegated administrator, you must first change the delegated administrator account to another account that is remaining in the organization.<br>- After the account leaves the organization, all tags that were attached to the account object in the organization are deleted. Amazon Web Services accounts outside of an organization do not support tags.<br>- A newly created account has a waiting period before it can be removed from its organization. You must wait until at least four days after the account was created. Invited accounts aren't subject to this waiting period.<br>- If you are using an organization principal to call `LeaveOrganization` across multiple accounts, you can only do this up to 5 accounts per second in a single organization.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.LeaveOrganization`
- CLI: `aws organizations leave-organization`
- boto3: `leave_organization` (client `organizations`)
- IAM actions: `organizations:LeaveOrganization`

Request: none

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountNotFoundException`](shapes-1.md#accountnotfoundexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`MasterCannotLeaveOrganizationException`](shapes-1.md#mastercannotleaveorganizationexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `LeaveOrganization`, lines 6388-6391 of the model file, verbatim): To leave an organization as a member account

```json
          {
            "title": "To leave an organization as a member account",
            "documentation": "TThe following example shows how to remove your member account from an organization:"
          }
```

### `ListAWSServiceAccessForOrganization`

- Returns a list of the Amazon Web Services services that you enabled to integrate with your organization. After a service on this list creates the resources that it requires for the integration, it can perform operations on your organization and its accounts.<br>For more information about integrating other services with Organizations, including the list of services that currently work with Organizations, see [Using Organizations with other Amazon Web Services services](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html) in the Organizations User Guide.<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.ListAWSServiceAccessForOrganization`
- CLI: `aws organizations list-aws-service-access-for-organization`
- boto3: `list_aws_service_access_for_organization` (client `organizations`)
- IAM actions: `organizations:ListAWSServiceAccessForOrganization`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListAWSServiceAccessForOrganizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..100000; pattern `^[\s\S]*$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..20 | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |

Response (`ListAWSServiceAccessForOrganizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EnabledServicePrincipals` | list<[EnabledServicePrincipal](shapes-1.md#enabledserviceprincipal)> |  | A list of the service principals for the services that are enabled to integrate with your organization. Each principal is a structure that includes the name and the date that it was enabled for integration with Organizations. |
| `NextToken` | string | length 0..100000; pattern `^[\s\S]*$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

### `ListAccounts`

- Lists all the accounts in the organization. To request only the accounts in a specified root or organizational unit (OU), use the ListAccountsForParent operation instead.<br>Note:<br>When calling List\* operations, always check the `NextToken` response parameter value, even if you receive an empty result set. These operations can occasionally return an empty set of results even when more results are available. Continue making requests until `NextToken` returns null. A null `NextToken` value indicates that you have retrieved all available results.<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.ListAccounts`
- CLI: `aws organizations list-accounts`
- boto3: `list_accounts` (client `organizations`)
- IAM actions: `organizations:ListAccounts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListAccountsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..100000; pattern `^[\s\S]*$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..20 | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |

Response (`ListAccountsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Accounts` | list<[Account](shapes-1.md#account)> |  | A list of objects in the organization.<br>Important:<br>The `Status` parameter in the API response will be retired on September 9, 2026. Although both the account `State` and account `Status` parameters are currently available in the Organizations APIs (`DescribeAccount`, `ListAccounts`, `ListAccountsForParent`), we recommend that you update your scripts or other code to use the `State` parameter instead of `Status` before September 9, 2026. |
| `NextToken` | string | length 0..100000; pattern `^[\s\S]*$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListAccountsForParent`

- Lists the accounts in an organization that are contained by the specified target root or organizational unit (OU). If you specify the root, you get a list of all the accounts that aren't in any OU. If you specify an OU, you get a list of all the accounts in only that OU and not in any child OUs. To get a list of all accounts in the organization, use the ListAccounts operation.<br>Note:<br>When calling List\* operations, always check the `NextToken` response parameter value, even if you receive an empty result set. These operations can occasionally return an empty set of results even when more results are available. Continue making requests until `NextToken` returns null. A null `NextToken` value indicates that you have retrieved all available results.<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.ListAccountsForParent`
- CLI: `aws organizations list-accounts-for-parent`
- boto3: `list_accounts_for_parent` (client `organizations`)
- IAM actions: `organizations:ListAccountsForParent`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListAccountsForParentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParentId` | string | yes | length 0..100; pattern `^(r-[0-9a-z]{4,32})\|(ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | The unique identifier (ID) for the parent root or organization unit (OU) whose accounts you want to list. |
| `NextToken` | string | no | length 0..100000; pattern `^[\s\S]*$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..20 | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |

Response (`ListAccountsForParentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Accounts` | list<[Account](shapes-1.md#account)> |  | A list of the accounts in the specified root or OU.<br>Important:<br>The `Status` parameter in the API response will be retired on September 9, 2026. Although both the account `State` and account `Status` parameters are currently available in the Organizations APIs (`DescribeAccount`, `ListAccounts`, `ListAccountsForParent`), we recommend that you update your scripts or other code to use the `State` parameter instead of `Status` before September 9, 2026. |
| `NextToken` | string | length 0..100000; pattern `^[\s\S]*$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ParentNotFoundException`](shapes-1.md#parentnotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `ListAccountsForParent`, lines 6540-6568 of the model file, verbatim): To retrieve a list of all of the accounts in a root or OU

```json
          {
            "title": "To retrieve a list of all of the accounts in a root or OU",
            "documentation": "The following example shows how to request a list of the accounts in an OU:/n/n",
            "input": {
              "ParentId": "ou-examplerootid111-exampleouid111"
            },
            "output": {
              "Accounts": [
                {
                  "Arn": "arn:aws:organizations::111111111111:account/o-exampleorgid/333333333333",
                  "JoinedMethod": "INVITED",
                  "JoinedTimestamp": 1481835795.536,
                  "Id": "333333333333",
                  "Name": "Development Account",
                  "Email": "juan@example.com",
                  "Status": "ACTIVE"
                },
                {
                  "Arn": "arn:aws:organizations::111111111111:account/o-exampleorgid/444444444444",
                  "JoinedMethod": "INVITED",
                  "JoinedTimestamp": 1481835812.143,
                  "Id": "444444444444",
                  "Name": "Test Account",
                  "Email": "anika@example.com",
                  "Status": "ACTIVE"
                }
              ]
            }
          }
```

### `ListAccountsWithInvalidEffectivePolicy`

- Lists all the accounts in an organization that have invalid effective policies. An invalid effective policy is an [effective policy](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_effective.html) that fails validation checks, resulting in the effective policy not being fully enforced on all the intended accounts within an organization.<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.ListAccountsWithInvalidEffectivePolicy`
- CLI: `aws organizations list-accounts-with-invalid-effective-policy`
- boto3: `list_accounts_with_invalid_effective_policy` (client `organizations`)
- IAM actions: `organizations:ListAccountsWithInvalidEffectivePolicy`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Accounts`, pageSize `MaxResults`

Request (`ListAccountsWithInvalidEffectivePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyType` | [EffectivePolicyType](shapes-1.md#effectivepolicytype) | yes |  | The type of policy that you want information about. You can specify one of the following values:<br>- [DECLARATIVE_POLICY_EC2](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_declarative.html)<br>- [BACKUP_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_backup.html)<br>- [TAG_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_tag-policies.html)<br>- [CHATBOT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_chatbot.html)<br>- [AISERVICES_OPT_OUT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_ai-opt-out.html)<br>- [SECURITYHUB_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_security_hub.html)<br>- [UPGRADE_ROLLOUT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_upgrade_rollout.html)<br>- [INSPECTOR_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_inspector.html)<br>- [BEDROCK_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_bedrock.html)<br>- [S3_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_s3.html)<br>- [NETWORK_SECURITY_DIRECTOR_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_network_security_director.html)<br>- [GUARDDUTY_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_guardduty.html)<br>- [SECURITYHUB_CSPM_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_security_hub_cspm.html) |
| `NextToken` | string | no | length 0..100000; pattern `^[\s\S]*$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..20 | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |

Response (`ListAccountsWithInvalidEffectivePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Accounts` | list<[Account](shapes-1.md#account)> |  | The accounts in the organization which have an invalid effective policy for the specified policy type. |
| `PolicyType` | [EffectivePolicyType](shapes-1.md#effectivepolicytype) |  | The specified policy type. One of the following values:<br>- [DECLARATIVE_POLICY_EC2](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_declarative.html)<br>- [BACKUP_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_backup.html)<br>- [TAG_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_tag-policies.html)<br>- [CHATBOT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_chatbot.html)<br>- [AISERVICES_OPT_OUT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_ai-opt-out.html)<br>- [SECURITYHUB_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_security_hub.html)<br>- [UPGRADE_ROLLOUT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_upgrade_rollout.html)<br>- [INSPECTOR_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_inspector.html)<br>- [BEDROCK_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_bedrock.html)<br>- [S3_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_s3.html)<br>- [NETWORK_SECURITY_DIRECTOR_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_network_security_director.html)<br>- [GUARDDUTY_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_guardduty.html)<br>- [SECURITYHUB_CSPM_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_security_hub_cspm.html) |
| `NextToken` | string | length 0..100000; pattern `^[\s\S]*$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`EffectivePolicyNotFoundException`](shapes-1.md#effectivepolicynotfoundexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

Example from the model (`smithy.api#examples` of `ListAccountsWithInvalidEffectivePolicy`, lines 6701-6731 of the model file, verbatim): To list all accounts in an organization with invalid effective policy

```json
          {
            "title": "To list all accounts in an organization with invalid effective policy",
            "documentation": "The following example shows you how to request a list of the accounts in an organization having invalid effective policy for a policy type:",
            "input": {
              "PolicyType": "BACKUP_POLICY"
            },
            "output": {
              "Accounts": [
                {
                  "Id": "111111111111",
                  "Name": "Management Account",
                  "Email": "bill@example.com"
                },
                {
                  "Id": "222222222222",
                  "Name": "Developer Account",
                  "Email": "alice@example.com"
                },
                {
                  "Id": "333333333333",
                  "Name": "Test Account",
                  "Email": "juan@example.com"
                },
                {
                  "Id": "444444444444",
                  "Name": "Production Account",
                  "Email": "anika@example.com"
                }
              ]
            }
          }
```

### `ListChildren`

- Lists all of the organizational units (OUs) or accounts that are contained in the specified parent OU or root. This operation, along with ListParents enables you to traverse the tree structure that makes up this root.<br>Note:<br>When calling List\* operations, always check the `NextToken` response parameter value, even if you receive an empty result set. These operations can occasionally return an empty set of results even when more results are available. Continue making requests until `NextToken` returns null. A null `NextToken` value indicates that you have retrieved all available results.<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.ListChildren`
- CLI: `aws organizations list-children`
- boto3: `list_children` (client `organizations`)
- IAM actions: `organizations:ListChildren`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListChildrenRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParentId` | string | yes | length 0..100; pattern `^(r-[0-9a-z]{4,32})\|(ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | The unique identifier (ID) for the parent root or OU whose children you want to list.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for a parent ID string requires one of the following:<br>- Root - A string that begins with "r-" followed by from 4 to 32 lowercase letters or digits.<br>- Organizational unit (OU) - A string that begins with "ou-" followed by from 4 to 32 lowercase letters or digits (the ID of the root that the OU is in). This string is followed by a second "-" dash and from 8 to 32 additional lowercase letters or digits. |
| `ChildType` | [ChildType](shapes-1.md#childtype) | yes |  | Filters the output to include only the specified child type. |
| `NextToken` | string | no | length 0..100000; pattern `^[\s\S]*$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..20 | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |

Response (`ListChildrenResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Children` | list<[Child](shapes-1.md#child)> |  | The list of children of the specified parent container. |
| `NextToken` | string | length 0..100000; pattern `^[\s\S]*$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ParentNotFoundException`](shapes-1.md#parentnotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `ListChildren`, lines 6825-6844 of the model file, verbatim): To retrieve a list of all of the child accounts and OUs in a parent root or OU

```json
          {
            "title": "To retrieve a list of all of the child accounts and OUs in a parent root or OU",
            "documentation": "The following example shows how to request a list of the child OUs in a parent root or OU:/n/n",
            "input": {
              "ChildType": "ORGANIZATIONAL_UNIT",
              "ParentId": "ou-examplerootid111-exampleouid111"
            },
            "output": {
              "Children": [
                {
                  "Id": "ou-examplerootid111-exampleouid111",
                  "Type": "ORGANIZATIONAL_UNIT"
                },
                {
                  "Id": "ou-examplerootid111-exampleouid222",
                  "Type": "ORGANIZATIONAL_UNIT"
                }
              ]
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/organizations/service/2016-11-28/organizations-2016-11-28.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: output members of the operation `DescribeOrganization`: the model description of `Organization` says "The AvailablePolicyTypes part of the response is deprecated, and you shouldn't use it in your apps. It doesn't include any policy type supported by Organizations other than SCPs. In the China (Ningxia) Region, no policy type is included. To determine which policy types are enabled in your organization, use the ListRoots operation." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_organizations.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/organizations/2016-11-28/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/organizations/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
