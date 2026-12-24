---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/mpa/service/2022-07-26/mpa-2022-07-26.json
---

# AWS Multi-party Approval data types (mpa)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `mpa`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/mpa/service/2022-07-26/mpa-2022-07-26.json#L466-L476 (shape `ActionCompletionStrategy`, lines 466-476 of the model file, verbatim):

```json
    "com.amazonaws.mpa#ActionCompletionStrategy": {
      "type": "enum",
      "members": {
        "AUTO_COMPLETION_UPON_APPROVAL": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "AUTO_COMPLETION_UPON_APPROVAL"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action. Check your permissions, and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length ..1000 | Message for the `AccessDeniedException` error. |

### ActionCompletionStrategy

- Kind: enum

| Value | Description |
|---|---|
| `AUTO_COMPLETION_UPON_APPROVAL` |  |

### AdditionalSecurityRequirement

- Kind: enum
- Additional security requirements applied to a session or invitation<br>- `APPROVER_VERIFICATION_REQUIRED`: Approvers will be required to perform an MFA challenge to vote

| Value | Description |
|---|---|
| `APPROVER_VERIFICATION_REQUIRED` |  |

### ApprovalStrategy

- Kind: union
- Strategy for how an approval team grants approval.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MofN` | [MofNApprovalStrategy](shapes-1.md#mofnapprovalstrategy) | no |  | Minimum number of approvals (M) required for a total number of approvers (N). |

### ApprovalStrategyResponse

- Kind: union
- Contains details for how an approval team grants approval.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MofN` | [MofNApprovalStrategy](shapes-1.md#mofnapprovalstrategy) | no |  | Minimum number of approvals (M) required for a total number of approvers (N). |

### ApprovalTeamRequestApprover

- Kind: structure
- Contains details for an approver.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrimaryIdentityId` | string | yes | length 1..100 | ID for the user. |
| `PrimaryIdentitySourceArn` | string | yes | length ..1000 | Amazon Resource Name (ARN) for the identity source. The identity source manages the user authentication for approvers. |

### ApprovalTeamStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |
| `DELETING` |  |
| `PENDING` |  |

### ApprovalTeamStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `VALIDATING` |  |
| `PENDING_ACTIVATION` |  |
| `FAILED_VALIDATION` |  |
| `FAILED_ACTIVATION` |  |
| `UPDATE_PENDING_APPROVAL` |  |
| `UPDATE_PENDING_ACTIVATION` |  |
| `UPDATE_FAILED_APPROVAL` |  |
| `UPDATE_FAILED_ACTIVATION` |  |
| `UPDATE_FAILED_VALIDATION` |  |
| `DELETE_PENDING_LOCKING` |  |
| `DELETE_PENDING_APPROVAL` |  |
| `DELETE_FAILED_APPROVAL` |  |
| `DELETE_FAILED_VALIDATION` |  |

### ApproverLastActivity

- Kind: enum

| Value | Description |
|---|---|
| `VOTED` |  |
| `BASELINED` |  |
| `RESPONDED_TO_INVITATION` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request cannot be completed because it conflicts with the current state of a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length ..1000 | Message for the `ConflictException` error. |

### DeletionFailureDetail

- Kind: structure
- Contains details about a service that prevented an approval team from being deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceName` | string | no | length ..1000 | The name of the service that prevented the team from being deleted. |

### Filter

- Kind: structure
- Contains the filter to apply to requests. You can specify up to 10 filters for a request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | [FilterField](shapes-1.md#filterfield) | no |  | Name of the filter to use.<br>Note:<br>Supported filters<br>The supported filters for ListSessions are: `ActionName`, `SessionStatus`, and `InitationTime`. |
| `Operator` | [Operator](shapes-1.md#operator) | no |  | Operator to use for filtering.<br>- `EQ`: Equal to the specified value<br>- `NE`: Not equal to the specified value<br>- `GT`: Greater than the specified value<br>- `LT`: Less than the specified value<br>- `GTE`: Greater than or equal to the specified value<br>- `LTE`: Less than or equal to the specified value<br>- `CONTAINS`: Contains the specified value<br>- `NOT_CONTAINS`: Does not contain the specified value<br>- `BETWEEN`: Between two values, inclusive of the specified values.<br>Note:<br>Supported operators for each filter:<br>- `ActionName`: `EQ` \| `NE` \| `CONTAINS` \| `NOT_CONTAINS`<br>- `SessionStatus`: `EQ` \| `NE`<br>- `InitiationTime`: `GT` \| `LT` \| `GTE` \| `LTE` \| `BETWEEN` |
| `Value` | string | no | length ..1000 | Value to use for filtering. For the `BETWEEN` operator, specify values in the format `a AND b` (`AND` is case-insensitive). |

### FilterField

- Kind: enum

| Value | Description |
|---|---|
| `ActionName` |  |
| `ApprovalTeamName` |  |
| `VotingTime` |  |
| `Vote` |  |
| `SessionStatus` |  |
| `InitiationTime` |  |

### GetApprovalTeamResponseApprover

- Kind: structure
- Contains details for an approver.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApproverId` | string | no | length 1..100 | ID for the approver. |
| `ResponseTime` | timestamp | no |  | Timestamp when the approver responded to an approval team invitation. |
| `PrimaryIdentityId` | string | no | length 1..100 | ID for the user. |
| `PrimaryIdentitySourceArn` | string | no | length ..1000 | Amazon Resource Name (ARN) for the identity source. The identity source manages the user authentication for approvers. |
| `PrimaryIdentityStatus` | [IdentityStatus](shapes-1.md#identitystatus) | no |  | Status for the identity source. For example, if an approver has accepted a team invitation with a user authentication method managed by the identity source. |
| `LastActivity` | [ApproverLastActivity](shapes-1.md#approverlastactivity) | no |  | Last Activity performed by the approver. |
| `LastActivityTime` | timestamp | no |  | Timestamp when the approver last responded to an operation or invitation request. |
| `PendingBaselineSessionArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:mpa:[a-z0-9-]{1,20}:[0-9]{12}:session/[a-zA-Z0-9._-]+/[a-zA-Z0-9_-]+$` | Amazon Resource Name (ARN) for the pending baseline session. |
| `MfaMethods` | list<[MfaMethod](shapes-1.md#mfamethod)> | no | length ..5 | Multi-factor authentication configuration for the approver |

### GetSessionResponseApproverResponse

- Kind: structure
- Contains details for an approver response in an approval session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApproverId` | string | no | length 1..100 | ID for the approver. |
| `IdentitySourceArn` | string | no | length ..1000 | Amazon Resource Name (ARN) for the identity source. The identity source manages the user authentication for approvers. |
| `IdentityId` | string | no | length 1..100 | ID for the identity source. The identity source manages the user authentication for approvers. |
| `Response` | [SessionResponse](shapes-1.md#sessionresponse) | no |  | Response to the operation request. |
| `ResponseTime` | timestamp | no |  | Timestamp when a approver responded to the operation request. |

### IamIdentityCenter

- Kind: structure
- IAM Identity Center credentials. For more information see, [IAM Identity Center](http://aws.amazon.com/identity-center/) .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 20..2048; pattern `^arn:.+:sso:::instance/(?:sso)?ins-[a-zA-Z0-9-.]{16}$` | Amazon Resource Name (ARN) for the IAM Identity Center instance. |
| `Region` | string | yes | length ..1000 | Amazon Web Services Region where the IAM Identity Center instance is located. |

### IamIdentityCenterForGet

- Kind: structure
- IAM Identity Center credentials. For more information see, [IAM Identity Center](http://aws.amazon.com/identity-center/) .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | no | length ..1000 | Amazon Resource Name (ARN) for the IAM Identity Center instance. |
| `ApprovalPortalUrl` | string | no | length ..1000 | URL for the approval portal associated with the IAM Identity Center instance. |
| `Region` | string | no | length ..1000 | Amazon Web Services Region where the IAM Identity Center instance is located. |

### IamIdentityCenterForList

- Kind: structure
- IAM Identity Center credentials. For more information see, [IAM Identity Center](http://aws.amazon.com/identity-center/) .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | no | length ..1000 | Amazon Resource Name (ARN) for the IAM Identity Center instance. |
| `ApprovalPortalUrl` | string | no | length ..1000 | URL for the approval portal associated with the IAM Identity Center instance. |
| `Region` | string | no | length ..1000 | Amazon Web Services Region where the IAM Identity Center instance is located. |

### IdentitySourceForList

- Kind: structure
- Contains details for an identity source. For more information, see [Identity source](https://docs.aws.amazon.com/mpa/latest/userguide/mpa-concepts.html) in the Multi-party approval User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentitySourceType` | [IdentitySourceType](shapes-1.md#identitysourcetype) | no |  | The type of resource that provided identities to the identity source. For example, an IAM Identity Center instance. |
| `IdentitySourceParameters` | [IdentitySourceParametersForList](shapes-1.md#identitysourceparametersforlist) | no |  | A `IdentitySourceParametersForList` object. Contains details for the resource that provides identities to the identity source. For example, an IAM Identity Center instance. |
| `IdentitySourceArn` | string | no | length ..1000 | Amazon Resource Name (ARN) for the identity source. |
| `CreationTime` | timestamp | no |  | Timestamp when the identity source was created. |
| `Status` | [IdentitySourceStatus](shapes-1.md#identitysourcestatus) | no |  | Status for the identity source. For example, if the identity source is `ACTIVE`. |
| `StatusCode` | [IdentitySourceStatusCode](shapes-1.md#identitysourcestatuscode) | no |  | Status code of the identity source. |
| `StatusMessage` | string | no | length ..1000 | Message describing the status for the identity source. |

### IdentitySourceParameters

- Kind: structure
- Contains details for the resource that provides identities to the identity source. For example, an IAM Identity Center instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IamIdentityCenter` | [IamIdentityCenter](shapes-1.md#iamidentitycenter) | no |  | IAM Identity Center credentials. |

### IdentitySourceParametersForGet

- Kind: union
- Contains details for the resource that provides identities to the identity source. For example, an IAM Identity Center instance. For more information, see [Identity source](https://docs.aws.amazon.com/mpa/latest/userguide/mpa-concepts.html) in the Multi-party approval User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IamIdentityCenter` | [IamIdentityCenterForGet](shapes-1.md#iamidentitycenterforget) | no |  | IAM Identity Center credentials. |

### IdentitySourceParametersForList

- Kind: union
- Contains details for the resource that provides identities to the identity source. For example, an IAM Identity Center instance. For more information, see [Identity source](https://docs.aws.amazon.com/mpa/latest/userguide/mpa-concepts.html) in the Multi-party approval User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IamIdentityCenter` | [IamIdentityCenterForList](shapes-1.md#iamidentitycenterforlist) | no |  | IAM Identity Center credentials. |

### IdentitySourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `ERROR` |  |

### IdentitySourceStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `ACCESS_DENIED` |  |
| `DELETION_FAILED` |  |
| `IDC_INSTANCE_NOT_FOUND` |  |
| `IDC_INSTANCE_NOT_VALID` |  |

### IdentitySourceType

- Kind: enum

| Value | Description |
|---|---|
| `IAM_IDENTITY_CENTER` |  |

### IdentityStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `ACCEPTED` |  |
| `REJECTED` |  |
| `INVALID` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The service encountered an internal error. Try your request again. If the problem persists, contact Amazon Web Services Support.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length ..1000 | Message for the `InternalServerException` error. |

### InvalidParameterException

- Kind: structure (error, client, HTTP 400)
- The request contains an invalid parameter value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length ..1000 | Message for the `InvalidParameterException` error. |

### ListApprovalTeamsResponseApprovalTeam

- Kind: structure
- Contains details for an approval team

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTime` | timestamp | no |  | Timestamp when the team was created. |
| `ApprovalStrategy` | [ApprovalStrategyResponse](shapes-1.md#approvalstrategyresponse) | no |  | An `ApprovalStrategyResponse` object. Contains details for how an approval team grants approval. |
| `NumberOfApprovers` | integer | no |  | Total number of approvers in the team. |
| `Arn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:mpa:[a-z0-9-]{1,20}:[0-9]{12}:approval-team/[a-zA-Z0-9._-]+$` | Amazon Resource Name (ARN) for the team. |
| `Name` | string | no | length ..64; pattern `^[a-zA-Z0-9._-]+$` | Name of the team. |
| `Description` | string | no | length 1..256; sensitive | Description for the team. |
| `Status` | [ApprovalTeamStatus](shapes-1.md#approvalteamstatus) | no |  | Status for the team. For more information, see [Team health](https://docs.aws.amazon.com/mpa/latest/userguide/mpa-health.html) in the Multi-party approval User Guide. |
| `StatusCode` | [ApprovalTeamStatusCode](shapes-1.md#approvalteamstatuscode) | no |  | Status code for the team. For more information, see [Team health](https://docs.aws.amazon.com/mpa/latest/userguide/mpa-health.html) in the Multi-party approval User Guide. |
| `StatusMessage` | string | no | length ..500 | Message describing the status for the team. |

### ListResourcePoliciesResponseResourcePolicy

- Kind: structure
- Contains details about a policy for a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyArn` | string | no | length ..1000 | Amazon Resource Name (ARN) for policy. |
| `PolicyType` | [PolicyType](shapes-1.md#policytype) | no |  | The type of policy. |
| `PolicyName` | string | no | length ..1000 | Name of the policy. |

### ListSessionsResponseSession

- Kind: structure
- Contains details for an approval session. For more information, see [Session](https://docs.aws.amazon.com/mpa/latest/userguide/mpa-health.html) in the Multi-party approval User Guide

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SessionArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:mpa:[a-z0-9-]{1,20}:[0-9]{12}:session/[a-zA-Z0-9._-]+/[a-zA-Z0-9_-]+$` | Amazon Resource Name (ARN) for the session. |
| `ApprovalTeamName` | string | no | length ..64; pattern `^[a-zA-Z0-9._-]+$` | Name of the approval team. |
| `ApprovalTeamArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:mpa:[a-z0-9-]{1,20}:[0-9]{12}:approval-team/[a-zA-Z0-9._-]+$` | Amazon Resource Name (ARN) for the approval team. |
| `InitiationTime` | timestamp | no |  | Timestamp when the session was initiated. |
| `ExpirationTime` | timestamp | no |  | Timestamp when the session was expire. |
| `CompletionTime` | timestamp | no |  | Timestamp when the session was completed. |
| `Description` | string | no | length 1..256; sensitive | Description for the team. |
| `ActionName` | string | no | length ..500 | Name of the protected operation. |
| `ProtectedResourceArn` | string | no | length ..1000 | Amazon Resource Name (ARN) for the protected operation. |
| `RequesterServicePrincipal` | string | no | length 1..100 | [Service principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#principal-services) for the service associated with the protected operation. |
| `RequesterPrincipalArn` | string | no | length ..1000 | [IAM principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/intro-structure.html#intro-structure-request) that made the operation request. |
| `RequesterRegion` | string | no | length ..100 | Amazon Web Services Region where the operation request originated. |
| `RequesterAccountId` | string | no | length ..12; pattern `^\d{12}$` | ID for the account that made the operation request. |
| `Status` | [SessionStatus](shapes-1.md#sessionstatus) | no |  | Status for the protected operation. For example, if the operation is `PENDING`. |
| `StatusCode` | [SessionStatusCode](shapes-1.md#sessionstatuscode) | no |  | Status code of the session. |
| `StatusMessage` | string | no | length ..500 | Message describing the status for session. |
| `ActionCompletionStrategy` | [ActionCompletionStrategy](shapes-1.md#actioncompletionstrategy) | no |  | Strategy for executing the protected operation. `AUTO_COMPLETION_UPON_APPROVAL` means the operation is executed automatically using the requester's permissions, if approved. |
| `AdditionalSecurityRequirements` | list<[AdditionalSecurityRequirement](shapes-1.md#additionalsecurityrequirement)> | no | length 0..100 | A list of `AdditionalSecurityRequirement` applied to the session. |

### MfaMethod

- Kind: structure
- MFA configuration and sycnronization status for an approver

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [MfaType](shapes-1.md#mfatype) | yes |  | The type of MFA configuration used by the approver |
| `SyncStatus` | [MfaSyncStatus](shapes-1.md#mfasyncstatus) | yes |  | Indicates if the approver's MFA device is in-sync with the Identity Source |

### MfaSyncStatus

- Kind: enum
- Indicates if the approver's MFA device is in-sync with the Identity Source<br>- `IN_SYNC`: The approver's MFA device is in-sync with the Identity Source<br>- `OUT_OF_SYNC`: The approver's MFA device is out-of-sync with the Identity Source

| Value | Description |
|---|---|
| `IN_SYNC` |  |
| `OUT_OF_SYNC` |  |

### MfaType

- Kind: enum
- The type of MFA device used by the approver<br>- `EMAIL_OTP`: The approver will receive emailed one-time passwords to their primary email

| Value | Description |
|---|---|
| `EMAIL_OTP` |  |

### MofNApprovalStrategy

- Kind: structure
- Strategy for how an approval team grants approval.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinApprovalsRequired` | integer | yes | range 1.. | Minimum number of approvals (M) required for a total number of approvers (N). |

### Operator

- Kind: enum

| Value | Description |
|---|---|
| `EQ` |  |
| `NE` |  |
| `GT` |  |
| `LT` |  |
| `GTE` |  |
| `LTE` |  |
| `CONTAINS` |  |
| `NOT_CONTAINS` |  |
| `BETWEEN` |  |

### PendingUpdate

- Kind: structure
- Contains details for the pending updates for an approval team, if applicable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VersionId` | string | no | length ..1000 | Version ID for the team. |
| `Description` | string | no | length ..1000 | Description for the team. |
| `ApprovalStrategy` | [ApprovalStrategyResponse](shapes-1.md#approvalstrategyresponse) | no |  | An `ApprovalStrategyResponse` object. Contains details for how the team grants approval. |
| `NumberOfApprovers` | integer | no |  | Total number of approvers in the team. |
| `Status` | [ApprovalTeamStatus](shapes-1.md#approvalteamstatus) | no |  | Status for the team. For more information, see [Team health](https://docs.aws.amazon.com/mpa/latest/userguide/mpa-health.html) in the Multi-party approval User Guide. |
| `StatusCode` | [ApprovalTeamStatusCode](shapes-1.md#approvalteamstatuscode) | no |  | Status code for the update. For more information, see [Team health](https://docs.aws.amazon.com/mpa/latest/userguide/mpa-health.html) in the Multi-party approval User Guide. |
| `StatusMessage` | string | no | length ..500 | Message describing the status for the team. |
| `Approvers` | list<[GetApprovalTeamResponseApprover](shapes-1.md#getapprovalteamresponseapprover)> | no | length ..20 | An array of `GetApprovalTeamResponseApprover` objects. Contains details for the approvers in the team. |
| `UpdateInitiationTime` | timestamp | no |  | Timestamp when the update request was initiated. |

### Policy

- Kind: structure
- Contains details for a policy. Policies define what operations a team that define the permissions for team resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length ..1224; pattern `^arn:.{1,63}:mpa:::aws:policy/[a-zA-Z0-9_\.-]{1,1023}/[a-zA-Z0-9_\.-]{1,1023}$` | Amazon Resource Name (ARN) for the policy. |
| `DefaultVersion` | integer | yes | range 1.. | Determines if the specified policy is the default for the team. |
| `PolicyType` | [PolicyType](shapes-1.md#policytype) | yes |  | The type of policy. |
| `Name` | string | yes | length ..64 | Name of the policy. |

### PolicyReference

- Kind: structure
- Contains the Amazon Resource Name (ARN) for a policy. Policies define what operations a team that define the permissions for team resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyArn` | string | yes | length ..1224; pattern `^arn:.{1,63}:mpa:::aws:policy/[a-zA-Z0-9_\.-]{1,1023}/[a-zA-Z0-9_\.-]{1,1023}/(?:[\d]+\|\$DEFAULT)$` | Amazon Resource Name (ARN) for the policy. |

### PolicyStatus

- Kind: enum

| Value | Description |
|---|---|
| `ATTACHABLE` |  |
| `DEPRECATED` |  |

### PolicyType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_MANAGED` |  |
| `AWS_RAM` |  |

### PolicyVersion

- Kind: structure
- Contains details for the version of a policy. Policies define what operations a team that define the permissions for team resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length ..1224; pattern `^arn:.{1,63}:mpa:::aws:policy/[a-zA-Z0-9_\.-]{1,1023}/[a-zA-Z0-9_\.-]{1,1023}/(?:[\d]+\|\$DEFAULT)$` | Amazon Resource Name (ARN) for the team. |
| `PolicyArn` | string | yes | length ..1224; pattern `^arn:.{1,63}:mpa:::aws:policy/[a-zA-Z0-9_\.-]{1,1023}/[a-zA-Z0-9_\.-]{1,1023}$` | Amazon Resource Name (ARN) for the policy. |
| `VersionId` | integer | yes | range 1.. | Verison ID |
| `PolicyType` | [PolicyType](shapes-1.md#policytype) | yes |  | The type of policy. |
| `IsDefault` | boolean | yes |  | Determines if the specified policy is the default for the team. |
| `Name` | string | yes | length ..64 | Name of the policy. |
| `Status` | [PolicyStatus](shapes-1.md#policystatus) | yes |  | Status for the policy. For example, if the policy is [attachable](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_groups_manage_attach-policy.html) or [deprecated](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-deprecated.html). |
| `CreationTime` | timestamp | yes |  | Timestamp when the policy was created. |
| `LastUpdatedTime` | timestamp | yes |  | Timestamp when the policy was last updated. |
| `Document` | string | yes | length ..400000; sensitive | Document that contains the policy contents. |

### PolicyVersionSummary

- Kind: structure
- Contains details for the version of a policy. Policies define what operations a team that define the permissions for team resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length ..1224; pattern `^arn:.{1,63}:mpa:::aws:policy/[a-zA-Z0-9_\.-]{1,1023}/[a-zA-Z0-9_\.-]{1,1023}/(?:[\d]+\|\$DEFAULT)$` | Amazon Resource Name (ARN) for the team. |
| `PolicyArn` | string | yes | length ..1224; pattern `^arn:.{1,63}:mpa:::aws:policy/[a-zA-Z0-9_\.-]{1,1023}/[a-zA-Z0-9_\.-]{1,1023}$` | Amazon Resource Name (ARN) for the policy. |
| `VersionId` | integer | yes | range 1.. | Version ID for the policy. |
| `PolicyType` | [PolicyType](shapes-1.md#policytype) | yes |  | The type of policy. |
| `IsDefault` | boolean | yes |  | Determines if the specified policy is the default for the team. |
| `Name` | string | yes | length ..64 | Name of the policy |
| `Status` | [PolicyStatus](shapes-1.md#policystatus) | yes |  | Status for the policy. For example, if the policy is [attachable](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_groups_manage_attach-policy.html) or [deprecated](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-deprecated.html). |
| `CreationTime` | timestamp | yes |  | Timestamp when the policy was created. |
| `LastUpdatedTime` | timestamp | yes |  | Timestamp when the policy was last updated. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource doesn't exist. Check the resource ID, and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length ..1000 | Message for the `ResourceNotFoundException` error. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request exceeds the service quota for your account. Request a quota increase or reduce your request size.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length ..1000 | Message for the `ServiceQuotaExceededException` error. |

### SessionExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `EXECUTED` |  |
| `FAILED` |  |
| `PENDING` |  |

### SessionResponse

- Kind: enum

| Value | Description |
|---|---|
| `APPROVED` |  |
| `REJECTED` |  |
| `NO_RESPONSE` |  |

### SessionStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `CANCELLED` |  |
| `APPROVED` |  |
| `FAILED` |  |
| `CREATING` |  |

### SessionStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `REJECTED` |  |
| `EXPIRED` |  |
| `CONFIGURATION_CHANGED` |  |
| `ALL_APPROVERS_IN_SESSION` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length ..1000 | Message for the `ThrottlingException` error. |

### TooManyTagsException

- Kind: structure (error, client, HTTP 400)
- The request exceeds the maximum number of tags allowed for this resource. Remove some tags, and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length ..1000 | Message for the `TooManyTagsException` error. |
| `ResourceName` | string | no | length ..1000 | Name of the resource for the `TooManyTagsException` error. |

### UpdateAction

- Kind: enum
- Actions that can be taken when updating an approval team<br>- `SYNCHRONIZE_MFA_DEVICES`: Synchronize MFA devices for all approvers on the team

| Value | Description |
|---|---|
| `SYNCHRONIZE_MFA_DEVICES` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length ..1000 | Message for the `ValidationException` error. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/mpa/service/2022-07-26/mpa-2022-07-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Mentions deprecation: members of the data type `PolicyVersion`: the model description of `Status` says "Status for the policy. For example, if the policy is attachable or deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `PolicyVersionSummary`: the model description of `Status` says "Status for the policy. For example, if the policy is attachable or deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
