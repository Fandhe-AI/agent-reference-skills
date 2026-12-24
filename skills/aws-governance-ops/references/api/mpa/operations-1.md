---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/mpa/service/2022-07-26/mpa-2022-07-26.json
---

# AWS Multi-party Approval operations (mpa)

## Signature / Usage

Operations of `mpa` (sdkId `MPA`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CancelSession`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /sessions/{SessionArn} HTTP/1.1
```

## Options / Props

### `CancelSession`

- Cancels an approval session. For more information, see [Session](https://docs.aws.amazon.com/mpa/latest/userguide/mpa-concepts.html) in the Multi-party approval User Guide.
- HTTP: `PUT /sessions/{SessionArn}` (success 200)
- CLI: `aws mpa cancel-session`
- boto3: `cancel_session` (client `mpa`)
- IAM actions: `mpa:CancelSession`
- Idempotent

Request (`CancelSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SessionArn` | string | uri | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:mpa:[a-z0-9-]{1,20}:[0-9]{12}:session/[a-zA-Z0-9._-]+/[a-zA-Z0-9_-]+$` | Amazon Resource Name (ARN) for the session. |

Response (`CancelSessionResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateApprovalTeam`

- Creates a new approval team. For more information, see [Approval team](https://docs.aws.amazon.com/mpa/latest/userguide/mpa-concepts.html) in the Multi-party approval User Guide.
- HTTP: `POST /approval-teams` (success 200)
- CLI: `aws mpa create-approval-team`
- boto3: `create_approval_team` (client `mpa`)
- IAM actions: `mpa:CreateApprovalTeam`, `mpa:TagResource`
- Idempotent

Request (`CreateApprovalTeamRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClientToken` | string | body | no | length ..4096 | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided, the Amazon Web Services populates this field.<br>Note:<br>What is idempotency?<br>When you make a mutating API request, the request typically returns a result before the operation's asynchronous workflows have completed. Operations might also time out or encounter other server issues before they complete, even though the request has already returned a result. This could make it difficult to determine whether the request succeeded or not, and could lead to multiple retries to ensure that the operation completes successfully. However, if the original request and the subsequent retries are successful, the operation is completed multiple times. This means that you might create more resources than you intended.<br>Idempotency ensures that an API request completes no more than one time. With an idempotent request, if the original request completes successfully, any subsequent retries complete successfully without performing any further actions. |
| `ApprovalStrategy` | [ApprovalStrategy](shapes-1.md#approvalstrategy) | body | yes |  | An `ApprovalStrategy` object. Contains details for how the team grants approval. |
| `Approvers` | list<[ApprovalTeamRequestApprover](shapes-1.md#approvalteamrequestapprover)> | body | yes | length 1..20 | An array of `ApprovalTeamRequesterApprovers` objects. Contains details for the approvers in the team. |
| `Description` | string | body | yes | length 1..256; sensitive | Description for the team. |
| `Policies` | list<[PolicyReference](shapes-1.md#policyreference)> | body | yes | length 1..10 | An array of `PolicyReference` objects. Contains a list of policies that define the permissions for team resources. |
| `Name` | string | body | yes | length ..64; pattern `^[a-zA-Z0-9._-]+$` | Name of the team. |
| `Tags` | map<string, string> | body | no | sensitive | Tags you want to attach to the team. |

Response (`CreateApprovalTeamResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CreationTime` | timestamp | body |  | Timestamp when the team was created. |
| `Arn` | string | body | length 20..2048; pattern `^arn:aws(-[^:]+)?:mpa:[a-z0-9-]{1,20}:[0-9]{12}:approval-team/[a-zA-Z0-9._-]+$` | Amazon Resource Name (ARN) for the team that was created. |
| `Name` | string | body | length ..1000 | Name of the team that was created. |
| `VersionId` | string | body | length ..1000 | Version ID for the team that was created. When a team is updated, the version ID changes. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateIdentitySource`

- Creates a new identity source. For more information, see [Identity Source](https://docs.aws.amazon.com/mpa/latest/userguide/mpa-concepts.html) in the Multi-party approval User Guide.
- HTTP: `POST /identity-sources` (success 200)
- CLI: `aws mpa create-identity-source`
- boto3: `create_identity_source` (client `mpa`)
- IAM actions: `mpa:CreateIdentitySource`, `mpa:TagResource`
- Idempotent

Request (`CreateIdentitySourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IdentitySourceParameters` | [IdentitySourceParameters](shapes-1.md#identitysourceparameters) | body | yes |  | A `IdentitySourceParameters` object. Contains details for the resource that provides identities to the identity source. For example, an IAM Identity Center instance. |
| `ClientToken` | string | body | no | length ..4096 | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided, the Amazon Web Services populates this field.<br>Note:<br>What is idempotency?<br>When you make a mutating API request, the request typically returns a result before the operation's asynchronous workflows have completed. Operations might also time out or encounter other server issues before they complete, even though the request has already returned a result. This could make it difficult to determine whether the request succeeded or not, and could lead to multiple retries to ensure that the operation completes successfully. However, if the original request and the subsequent retries are successful, the operation is completed multiple times. This means that you might create more resources than you intended.<br>Idempotency ensures that an API request completes no more than one time. With an idempotent request, if the original request completes successfully, any subsequent retries complete successfully without performing any further actions. |
| `Tags` | map<string, string> | body | no | sensitive | Tag you want to attach to the identity source. |

Response (`CreateIdentitySourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IdentitySourceType` | [IdentitySourceType](shapes-1.md#identitysourcetype) | body |  | The type of resource that provided identities to the identity source. For example, an IAM Identity Center instance. |
| `IdentitySourceArn` | string | body | length ..1000 | Amazon Resource Name (ARN) for the identity source that was created. |
| `CreationTime` | timestamp | body |  | Timestamp when the identity source was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteIdentitySource`

- Deletes an identity source. For more information, see [Identity Source](https://docs.aws.amazon.com/mpa/latest/userguide/mpa-concepts.html) in the Multi-party approval User Guide.
- HTTP: `DELETE /identity-sources/{IdentitySourceArn}` (success 200)
- CLI: `aws mpa delete-identity-source`
- boto3: `delete_identity_source` (client `mpa`)
- IAM actions: `mpa:DeleteIdentitySource`
- Idempotent

Request (`DeleteIdentitySourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IdentitySourceArn` | string | uri | yes | length ..1000 | Amazon Resource Name (ARN) for identity source. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteInactiveApprovalTeamVersion`

- Deletes an inactive approval team. For more information, see [Team health](https://docs.aws.amazon.com/mpa/latest/userguide/mpa-health.html) in the Multi-party approval User Guide.<br>You can also use this operation to delete a team draft. For more information, see [Interacting with drafts](https://docs.aws.amazon.com/mpa/latest/userguide/update-team.html#update-team-draft-status) in the Multi-party approval User Guide.
- HTTP: `DELETE /approval-teams/{Arn}/{VersionId}` (success 200)
- CLI: `aws mpa delete-inactive-approval-team-version`
- boto3: `delete_inactive_approval_team_version` (client `mpa`)
- IAM actions: `mpa:DeleteInactiveApprovalTeamVersion`
- Idempotent

Request (`DeleteInactiveApprovalTeamVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:mpa:[a-z0-9-]{1,20}:[0-9]{12}:approval-team/[a-zA-Z0-9._-]+$` | Amaazon Resource Name (ARN) for the team. |
| `VersionId` | string | uri | yes | length ..1000 | Version ID for the team. |

Response (`DeleteInactiveApprovalTeamVersionResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetApprovalTeam`

- Returns details for an approval team.
- HTTP: `GET /approval-teams/{Arn}` (success 200)
- CLI: `aws mpa get-approval-team`
- boto3: `get_approval_team` (client `mpa`)
- IAM actions: `mpa:GetApprovalTeam`
- Read-only

Request (`GetApprovalTeamRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:mpa:[a-z0-9-]{1,20}:[0-9]{12}:approval-team/[a-zA-Z0-9._-]+$` | Amazon Resource Name (ARN) for the team. |

Response (`GetApprovalTeamResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CreationTime` | timestamp | body |  | Timestamp when the team was created. |
| `ApprovalStrategy` | [ApprovalStrategyResponse](shapes-1.md#approvalstrategyresponse) | body |  | An `ApprovalStrategyResponse` object. Contains details for how the team grants approval. |
| `NumberOfApprovers` | integer | body |  | Total number of approvers in the team. |
| `Approvers` | list<[GetApprovalTeamResponseApprover](shapes-1.md#getapprovalteamresponseapprover)> | body | length ..20 | An array of `GetApprovalTeamResponseApprover` objects. Contains details for the approvers in the team. |
| `Arn` | string | body | length ..1000 | Amazon Resource Name (ARN) for the team. |
| `Description` | string | body | length 1..256; sensitive | Description for the team. |
| `Name` | string | body | length ..1000 | Name of the approval team. |
| `Status` | [ApprovalTeamStatus](shapes-1.md#approvalteamstatus) | body |  | Status for the team. For more information, see [Team health](https://docs.aws.amazon.com/mpa/latest/userguide/mpa-health.html) in the Multi-party approval User Guide. |
| `StatusCode` | [ApprovalTeamStatusCode](shapes-1.md#approvalteamstatuscode) | body |  | Status code for the approval team. For more information, see [Team health](https://docs.aws.amazon.com/mpa/latest/userguide/mpa-health.html) in the Multi-party approval User Guide. |
| `StatusMessage` | string | body | length ..500 | Message describing the status for the team. |
| `UpdateSessionArn` | string | body | length ..1000 | Amazon Resource Name (ARN) for the session. |
| `VersionId` | string | body | length ..1000 | Version ID for the team. |
| `Policies` | list<[PolicyReference](shapes-1.md#policyreference)> | body | length 1..10 | An array of `PolicyReference` objects. Contains a list of policies that define the permissions for team resources. |
| `LastUpdateTime` | timestamp | body |  | Timestamp when the team was last updated. |
| `PendingUpdate` | [PendingUpdate](shapes-1.md#pendingupdate) | body |  | A `PendingUpdate` object. Contains details for the pending updates for the team, if applicable. |
| `DeletionFailureDetails` | list<[DeletionFailureDetail](shapes-1.md#deletionfailuredetail)> | body | length ..100 | An array of `DeletionFailureDetail` objects. Contains details about the services that prevented the team from being deleted. Returned only when the team's status code is `DELETE_FAILED_VALIDATION`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetIdentitySource`

- Returns details for an identity source. For more information, see [Identity Source](https://docs.aws.amazon.com/mpa/latest/userguide/mpa-concepts.html) in the Multi-party approval User Guide.
- HTTP: `GET /identity-sources/{IdentitySourceArn}` (success 200)
- CLI: `aws mpa get-identity-source`
- boto3: `get_identity_source` (client `mpa`)
- IAM actions: `mpa:GetIdentitySource`
- Read-only

Request (`GetIdentitySourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IdentitySourceArn` | string | uri | yes | length ..1000 | Amazon Resource Name (ARN) for the identity source. |

Response (`GetIdentitySourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IdentitySourceType` | [IdentitySourceType](shapes-1.md#identitysourcetype) | body |  | The type of resource that provided identities to the identity source. For example, an IAM Identity Center instance. |
| `IdentitySourceParameters` | [IdentitySourceParametersForGet](shapes-1.md#identitysourceparametersforget) | body |  | A `IdentitySourceParameters` object. Contains details for the resource that provides identities to the identity source. For example, an IAM Identity Center instance. |
| `IdentitySourceArn` | string | body | length ..1000 | Amazon Resource Name (ARN) for the identity source. |
| `CreationTime` | timestamp | body |  | Timestamp when the identity source was created. |
| `Status` | [IdentitySourceStatus](shapes-1.md#identitysourcestatus) | body |  | Status for the identity source. For example, if the identity source is `ACTIVE`. |
| `StatusCode` | [IdentitySourceStatusCode](shapes-1.md#identitysourcestatuscode) | body |  | Status code of the identity source. |
| `StatusMessage` | string | body | length ..1000 | Message describing the status for the identity source. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetPolicyVersion`

- Returns details for the version of a policy. Policies define the permissions for team resources.
- HTTP: `GET /policy-versions/{PolicyVersionArn}` (success 200)
- CLI: `aws mpa get-policy-version`
- boto3: `get_policy_version` (client `mpa`)
- IAM actions: `mpa:GetPolicyVersion`
- Read-only

Request (`GetPolicyVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PolicyVersionArn` | string | uri | yes | length ..1224; pattern `^arn:.{1,63}:mpa:::aws:policy/[a-zA-Z0-9_\.-]{1,1023}/[a-zA-Z0-9_\.-]{1,1023}/(?:[\d]+\|\$DEFAULT)$` | Amazon Resource Name (ARN) for the policy. |

Response (`GetPolicyVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PolicyVersion` | [PolicyVersion](shapes-1.md#policyversion) | body |  | A `PolicyVersion` object. Contains details for the version of the policy. Policies define the permissions for team resources. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetResourcePolicy`

- Returns details about a policy for a resource.
- HTTP: `POST /GetResourcePolicy` (success 200)
- CLI: `aws mpa get-resource-policy`
- boto3: `get_resource_policy` (client `mpa`)
- IAM actions: `mpa:GetResourcePolicy`
- Read-only

Request (`GetResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | body | yes | length ..1000 | Amazon Resource Name (ARN) for the resource. |
| `PolicyName` | string | body | yes | length ..1000 | Name of the policy. |
| `PolicyType` | [PolicyType](shapes-1.md#policytype) | body | yes |  | The type of policy. |

Response (`GetResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | body | length ..1000 | Amazon Resource Name (ARN) for the resource. |
| `PolicyType` | [PolicyType](shapes-1.md#policytype) | body |  | The type of policy |
| `PolicyVersionArn` | string | body | length ..1000 | Amazon Resource Name (ARN) for the policy version. |
| `PolicyName` | string | body | length ..64 | Name of the policy. |
| `PolicyDocument` | string | body | length ..400000; sensitive | Document that contains the contents for the policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetSession`

- Returns details for an approval session. For more information, see [Session](https://docs.aws.amazon.com/mpa/latest/userguide/mpa-concepts.html) in the Multi-party approval User Guide.
- HTTP: `GET /sessions/{SessionArn}` (success 200)
- CLI: `aws mpa get-session`
- boto3: `get_session` (client `mpa`)
- IAM actions: `mpa:GetSession`
- Read-only

Request (`GetSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SessionArn` | string | uri | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:mpa:[a-z0-9-]{1,20}:[0-9]{12}:session/[a-zA-Z0-9._-]+/[a-zA-Z0-9_-]+$` | Amazon Resource Name (ARN) for the session. |

Response (`GetSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SessionArn` | string | body | length 20..2048; pattern `^arn:aws(-[^:]+)?:mpa:[a-z0-9-]{1,20}:[0-9]{12}:session/[a-zA-Z0-9._-]+/[a-zA-Z0-9_-]+$` | Amazon Resource Name (ARN) for the session. |
| `ApprovalTeamArn` | string | body | length 20..2048; pattern `^arn:aws(-[^:]+)?:mpa:[a-z0-9-]{1,20}:[0-9]{12}:approval-team/[a-zA-Z0-9._-]+$` | Amazon Resource Name (ARN) for the approval team. |
| `ApprovalTeamName` | string | body | length ..64; pattern `^[a-zA-Z0-9._-]+$` | Name of the approval team. |
| `ProtectedResourceArn` | string | body | length ..1000 | Amazon Resource Name (ARN) for the protected operation. |
| `ApprovalStrategy` | [ApprovalStrategyResponse](shapes-1.md#approvalstrategyresponse) | body |  | An `ApprovalStrategyResponse` object. Contains details for how the team grants approval |
| `NumberOfApprovers` | integer | body |  | Total number of approvers in the session. |
| `InitiationTime` | timestamp | body |  | Timestamp when the session was initiated. |
| `ExpirationTime` | timestamp | body |  | Timestamp when the session will expire. |
| `CompletionTime` | timestamp | body |  | Timestamp when the session completed. |
| `Description` | string | body | length 1..256; sensitive | Description for the session. |
| `Metadata` | map<string, string> | body | sensitive | Metadata for the session. |
| `Status` | [SessionStatus](shapes-1.md#sessionstatus) | body |  | Status for the session. For example, if the team has approved the requested operation. |
| `StatusCode` | [SessionStatusCode](shapes-1.md#sessionstatuscode) | body |  | Status code of the session. |
| `StatusMessage` | string | body | length ..500 | Message describing the status for session. |
| `ExecutionStatus` | [SessionExecutionStatus](shapes-1.md#sessionexecutionstatus) | body |  | Status for the protected operation. For example, if the operation is `PENDING`. |
| `ActionName` | string | body | length ..500 | Name of the protected operation. |
| `RequesterServicePrincipal` | string | body | length 1..100 | [Service principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#principal-services) for the service associated with the protected operation. |
| `RequesterPrincipalArn` | string | body | length ..1000 | [IAM principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/intro-structure.html#intro-structure-request) that made the operation request. |
| `RequesterAccountId` | string | body | length ..12; pattern `^\d{12}$` | ID for the account that made the operation request. |
| `RequesterRegion` | string | body | length ..100 | Amazon Web Services Region where the operation request originated. |
| `RequesterComment` | string | body | length ..200; sensitive | Message from the account that made the operation request |
| `ActionCompletionStrategy` | [ActionCompletionStrategy](shapes-1.md#actioncompletionstrategy) | body |  | Strategy for executing the protected operation. `AUTO_COMPLETION_UPON_APPROVAL` means the operation is automatically executed using the requester's permissions, if approved. |
| `ApproverResponses` | list<[GetSessionResponseApproverResponse](shapes-1.md#getsessionresponseapproverresponse)> | body | length ..20 | An array of `GetSessionResponseApproverResponse` objects. Contains details for approver responses in the session. |
| `AdditionalSecurityRequirements` | list<[AdditionalSecurityRequirement](shapes-1.md#additionalsecurityrequirement)> | body | length 0..100 | A list of `AdditionalSecurityRequirement` applied to the session. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListApprovalTeams`

- Returns a list of approval teams.
- HTTP: `POST /approval-teams/?List` (success 200)
- CLI: `aws mpa list-approval-teams`
- boto3: `list_approval_teams` (client `mpa`)
- IAM actions: `mpa:ListApprovalTeams`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `ApprovalTeams`
- Read-only

Request (`ListApprovalTeamsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1..20; model default `20` | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |
| `NextToken` | string | query `NextToken` | no | length ..4096 | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a next call to the operation to get more output. You can repeat this until the `NextToken` response element returns `null`. |

Response (`ListApprovalTeamsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length ..4096 | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a next call to the operation to get more output. You can repeat this until the `NextToken` response element returns `null`. |
| `ApprovalTeams` | list<[ListApprovalTeamsResponseApprovalTeam](shapes-1.md#listapprovalteamsresponseapprovalteam)> | body | length ..20 | An array of `ListApprovalTeamsResponseApprovalTeam` objects. Contains details for approval teams. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListIdentitySources`

- Returns a list of identity sources. For more information, see [Identity Source](https://docs.aws.amazon.com/mpa/latest/userguide/mpa-concepts.html) in the Multi-party approval User Guide.
- HTTP: `POST /identity-sources/?List` (success 200)
- CLI: `aws mpa list-identity-sources`
- boto3: `list_identity_sources` (client `mpa`)
- IAM actions: `mpa:ListIdentitySources`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `IdentitySources`
- Read-only

Request (`ListIdentitySourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1..20; model default `20` | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |
| `NextToken` | string | query `NextToken` | no | length ..4096 | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a next call to the operation to get more output. You can repeat this until the `NextToken` response element returns `null`. |

Response (`ListIdentitySourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length ..4096 | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a next call to the operation to get more output. You can repeat this until the `NextToken` response element returns `null`. |
| `IdentitySources` | list<[IdentitySourceForList](shapes-1.md#identitysourceforlist)> | body | length ..20 | A `IdentitySources`. Contains details for identity sources. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPolicies`

- Returns a list of policies. Policies define the permissions for team resources.
- HTTP: `POST /policies/?List` (success 200)
- CLI: `aws mpa list-policies`
- boto3: `list_policies` (client `mpa`)
- IAM actions: `mpa:ListPolicies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Policies`
- Read-only

Request (`ListPoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1..20; model default `20` | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |
| `NextToken` | string | query `NextToken` | no | length ..4096 | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a next call to the operation to get more output. You can repeat this until the `NextToken` response element returns `null`. |

Response (`ListPoliciesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length ..4096 | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a next call to the operation to get more output. You can repeat this until the `NextToken` response element returns `null`. |
| `Policies` | list<[Policy](shapes-1.md#policy)> | body | length ..20 | An array of `Policy` objects. Contains a list of policies that define the permissions for team resources. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPolicyVersions`

- Returns a list of the versions for policies. Policies define the permissions for team resources.
- HTTP: `POST /policies/{PolicyArn}/?List` (success 200)
- CLI: `aws mpa list-policy-versions`
- boto3: `list_policy_versions` (client `mpa`)
- IAM actions: `mpa:ListPolicyVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `PolicyVersions`
- Read-only

Request (`ListPolicyVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1..20; model default `20` | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |
| `NextToken` | string | query `NextToken` | no | length ..4096 | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a next call to the operation to get more output. You can repeat this until the `NextToken` response element returns `null`. |
| `PolicyArn` | string | uri | yes | length ..1224; pattern `^arn:.{1,63}:mpa:::aws:policy/[a-zA-Z0-9_\.-]{1,1023}/[a-zA-Z0-9_\.-]{1,1023}$` | Amazon Resource Name (ARN) for the policy. |

Response (`ListPolicyVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length ..4096 | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a next call to the operation to get more output. You can repeat this until the `NextToken` response element returns `null`. |
| `PolicyVersions` | list<[PolicyVersionSummary](shapes-1.md#policyversionsummary)> | body | length ..20 | An array of `PolicyVersionSummary` objects. Contains details for the version of the policies that define the permissions for team resources. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListResourcePolicies`

- Returns a list of policies for a resource.
- HTTP: `POST /resource-policies/{ResourceArn}/?List` (success 200)
- CLI: `aws mpa list-resource-policies`
- boto3: `list_resource_policies` (client `mpa`)
- IAM actions: `mpa:ListResourcePolicies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `ResourcePolicies`
- Read-only

Request (`ListResourcePoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length ..1000 | Amazon Resource Name (ARN) for the resource. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..20; model default `20` | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |
| `NextToken` | string | query `NextToken` | no | length ..4096 | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a next call to the operation to get more output. You can repeat this until the `NextToken` response element returns `null`. |

Response (`ListResourcePoliciesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length ..4096 | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a next call to the operation to get more output. You can repeat this until the `NextToken` response element returns `null`. |
| `ResourcePolicies` | list<[ListResourcePoliciesResponseResourcePolicy](shapes-1.md#listresourcepoliciesresponseresourcepolicy)> | body | length ..100 | An array of `ListResourcePoliciesResponseResourcePolicy` objects. Contains details about the policy for the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSessions`

- Returns a list of approval sessions. For more information, see [Session](https://docs.aws.amazon.com/mpa/latest/userguide/mpa-concepts.html) in the Multi-party approval User Guide.
- HTTP: `POST /approval-teams/{ApprovalTeamArn}/sessions/?List` (success 200)
- CLI: `aws mpa list-sessions`
- boto3: `list_sessions` (client `mpa`)
- IAM actions: `mpa:ListSessions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Sessions`
- Read-only

Request (`ListSessionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApprovalTeamArn` | string | uri | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:mpa:[a-z0-9-]{1,20}:[0-9]{12}:approval-team/[a-zA-Z0-9._-]+$` | Amazon Resource Name (ARN) for the approval team. |
| `MaxResults` | integer | body | no | range 1..20; model default `20` | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |
| `NextToken` | string | body | no | length ..4096 | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a next call to the operation to get more output. You can repeat this until the `NextToken` response element returns `null`. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | body | no | length 0..10 | An array of `Filter` objects. Contains the filter to apply when listing sessions. |

Response (`ListSessionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length ..4096 | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a next call to the operation to get more output. You can repeat this until the `NextToken` response element returns `null`. |
| `Sessions` | list<[ListSessionsResponseSession](shapes-1.md#listsessionsresponsesession)> | body | length ..20 | An array of `ListSessionsResponseSession` objects. Contains details for the sessions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Returns a list of the tags for a resource.
- HTTP: `GET /tags/{ResourceArn}` (success 200)
- CLI: `aws mpa list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `mpa`)
- IAM actions: `mpa:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length ..1000 | Amazon Resource Name (ARN) for the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body | sensitive | Tags attached to the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartActiveApprovalTeamDeletion`

- Starts the deletion process for an active approval team.<br>Note:<br>Deletions require team approval<br>Requests to delete an active team must be approved by the team.
- HTTP: `POST /approval-teams/{Arn}?Delete` (success 200)
- CLI: `aws mpa start-active-approval-team-deletion`
- boto3: `start_active_approval_team_deletion` (client `mpa`)
- IAM actions: `mpa:StartActiveApprovalTeamDeletion`
- Idempotent

Request (`StartActiveApprovalTeamDeletionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PendingWindowDays` | integer | body | no |  | Number of days between when the team approves the delete request and when the team is deleted. |
| `Arn` | string | uri | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:mpa:[a-z0-9-]{1,20}:[0-9]{12}:approval-team/[a-zA-Z0-9._-]+$` | Amazon Resource Name (ARN) for the team. |

Response (`StartActiveApprovalTeamDeletionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DeletionCompletionTime` | timestamp | body |  | Timestamp when the deletion process is scheduled to complete. |
| `DeletionStartTime` | timestamp | body |  | Timestamp when the deletion process was initiated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartApprovalTeamBaseline`

- Starts a baseline session for specified approvers on an `ACTIVE` approval team.
- HTTP: `POST /approval-teams/{Arn}/baseline` (success 200)
- CLI: `aws mpa start-approval-team-baseline`
- boto3: `start_approval_team_baseline` (client `mpa`)
- IAM actions: `mpa:StartApprovalTeamBaseline`

Request (`StartApprovalTeamBaselineRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:mpa:[a-z0-9-]{1,20}:[0-9]{12}:approval-team/[a-zA-Z0-9._-]+$` | Amazon Resource Name (ARN) for the approval team. |
| `ApproverIds` | list<string> | body | no | length ..20 | Array of approver IDs. |

Response (`StartApprovalTeamBaselineResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BaselineSessionArn` | string | body | length 20..2048; pattern `^arn:aws(-[^:]+)?:mpa:[a-z0-9-]{1,20}:[0-9]{12}:session/[a-zA-Z0-9._-]+/[a-zA-Z0-9_-]+$` | Amazon Resource Name (ARN) for the session. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Creates or updates a resource tag. Each tag is a label consisting of a user-defined key and value. Tags can help you manage, identify, organize, search for, and filter resources.
- HTTP: `PUT /tags/{ResourceArn}` (success 200)
- CLI: `aws mpa tag-resource`
- boto3: `tag_resource` (client `mpa`)
- IAM actions: `mpa:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length ..1000 | Amazon Resource Name (ARN) for the resource you want to tag. |
| `Tags` | map<string, string> | body | yes | sensitive | Tags that you have added to the specified resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes a resource tag. Each tag is a label consisting of a user-defined key and value. Tags can help you manage, identify, organize, search for, and filter resources.
- HTTP: `POST /tags/{ResourceArn}` (success 200)
- CLI: `aws mpa untag-resource`
- boto3: `untag_resource` (client `mpa`)
- IAM actions: `mpa:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length ..1000 | Amazon Resource Name (ARN) for the resource you want to untag. |
| `TagKeys` | list<string> | body | yes | length 0..50; sensitive | Array of tag key-value pairs that you want to untag. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateApprovalTeam`

- Updates an approval team. You can request to update the team description, approval threshold, and approvers in the team.<br>Note:<br>Updates require team approval<br>Updates to an active team must be approved by the team.
- HTTP: `PATCH /approval-teams/{Arn}` (success 200)
- CLI: `aws mpa update-approval-team`
- boto3: `update_approval_team` (client `mpa`)
- IAM actions: `mpa:UpdateApprovalTeam`
- Idempotent

Request (`UpdateApprovalTeamRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApprovalStrategy` | [ApprovalStrategy](shapes-1.md#approvalstrategy) | body | no |  | An `ApprovalStrategy` object. Contains details for how the team grants approval. |
| `Approvers` | list<[ApprovalTeamRequestApprover](shapes-1.md#approvalteamrequestapprover)> | body | no | length 1..20 | An array of `ApprovalTeamRequestApprover` objects. Contains details for the approvers in the team. |
| `Description` | string | body | no | length 1..256; sensitive | Description for the team. |
| `Arn` | string | uri | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:mpa:[a-z0-9-]{1,20}:[0-9]{12}:approval-team/[a-zA-Z0-9._-]+$` | Amazon Resource Name (ARN) for the team. |
| `UpdateActions` | list<[UpdateAction](shapes-1.md#updateaction)> | body | no | length 0..100 | A list of `UpdateAction` to perform when updating the team. |

Response (`UpdateApprovalTeamResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VersionId` | string | body | length ..1000 | Version ID for the team that was created. When an approval team is updated, the version ID changes. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/mpa/service/2022-07-26/mpa-2022-07-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_mpa.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/mpa/2022-07-26/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/mpa/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
