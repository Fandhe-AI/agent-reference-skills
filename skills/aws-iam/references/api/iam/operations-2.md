---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iam/service/2010-05-08/iam-2010-05-08.json
---

# AWS Identity and Access Management operations (iam) (part 2/5)

## Signature / Usage

Operations of `iam` (sdkId `IAM`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DetachGroupPolicy`

- Removes the specified managed policy from the specified IAM group.<br>A group can also have inline policies embedded with it. To delete an inline policy, use [DeleteGroupPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteGroupPolicy.html). For information about policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=DetachGroupPolicy`
- CLI: `aws iam detach-group-policy`
- boto3: `detach_group_policy` (client `iam`)
- IAM actions: `iam:DetachGroupPolicy`

Request (`DetachGroupPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name (friendly name, not ARN) of the IAM group to detach the policy from.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `PolicyArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the IAM policy you want to detach.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `DetachRolePolicy`

- Removes the specified managed policy from the specified role.<br>A role can also have inline policies embedded with it. To delete an inline policy, use [DeleteRolePolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteRolePolicy.html). For information about policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=DetachRolePolicy`
- CLI: `aws iam detach-role-policy`
- boto3: `detach_role_policy` (client `iam`)
- IAM actions: `iam:DetachRolePolicy`

Request (`DetachRolePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name (friendly name, not ARN) of the IAM role to detach the policy from.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `PolicyArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the IAM policy you want to detach.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception), [`UnmodifiableEntityException`](shapes-1.md#unmodifiableentityexception)

### `DetachUserPolicy`

- Removes the specified managed policy from the specified user.<br>A user can also have inline policies embedded with it. To delete an inline policy, use [DeleteUserPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteUserPolicy.html). For information about policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=DetachUserPolicy`
- CLI: `aws iam detach-user-policy`
- boto3: `detach_user_policy` (client `iam`)
- IAM actions: `iam:DetachUserPolicy`

Request (`DetachUserPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name (friendly name, not ARN) of the IAM user to detach the policy from.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `PolicyArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the IAM policy you want to detach.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `DisableOrganizationsRootCredentialsManagement`

- Disables the management of privileged root user credentials across member accounts in your organization. When you disable this feature, the management account and the delegated administrator for IAM can no longer manage root user credentials for member accounts in your organization.
- HTTP: `POST /` with `Action=DisableOrganizationsRootCredentialsManagement`
- CLI: `aws iam disable-organizations-root-credentials-management`
- boto3: `disable_organizations_root_credentials_management` (client `iam`)
- IAM actions: `iam:DisableOrganizationsRootCredentialsManagement`

Request (`DisableOrganizationsRootCredentialsManagementRequest`):

(no members)

Response (`DisableOrganizationsRootCredentialsManagementResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrganizationId` | string | length 0..34; pattern `^o-[a-z0-9]{10,32}$` | The unique identifier (ID) of an organization. |
| `EnabledFeatures` | list<[FeatureType](shapes-1.md#featuretype)> |  | The features enabled for centralized root access for member accounts in your organization. |

Errors: [`AccountNotManagementOrDelegatedAdministratorException`](shapes-1.md#accountnotmanagementordelegatedadministratorexception), [`OrganizationNotFoundException`](shapes-1.md#organizationnotfoundexception), [`OrganizationNotInAllFeaturesModeException`](shapes-1.md#organizationnotinallfeaturesmodeexception), [`ServiceAccessNotEnabledException`](shapes-1.md#serviceaccessnotenabledexception)

Example from the model (`smithy.api#examples` of `DisableOrganizationsRootCredentialsManagement`, lines 7971-7980 of the model file, verbatim): To disable the RootCredentialsManagement feature in your organization

```json
          {
            "title": "To disable the RootCredentialsManagement feature in your organization",
            "documentation": "The following command disables the management of privileged root user credentials across member accounts in your organization.",
            "output": {
              "OrganizationId": "o-aa111bb222",
              "EnabledFeatures": [
                "RootSessions"
              ]
            }
          }
```

### `DisableOrganizationsRootSessions`

- Disables root user sessions for privileged tasks across member accounts in your organization. When you disable this feature, the management account and the delegated administrator for IAM can no longer perform privileged tasks on member accounts in your organization.
- HTTP: `POST /` with `Action=DisableOrganizationsRootSessions`
- CLI: `aws iam disable-organizations-root-sessions`
- boto3: `disable_organizations_root_sessions` (client `iam`)
- IAM actions: `iam:DisableOrganizationsRootSessions`

Request (`DisableOrganizationsRootSessionsRequest`):

(no members)

Response (`DisableOrganizationsRootSessionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrganizationId` | string | length 0..34; pattern `^o-[a-z0-9]{10,32}$` | The unique identifier (ID) of an organization. |
| `EnabledFeatures` | list<[FeatureType](shapes-1.md#featuretype)> |  | The features you have enabled for centralized root access of member accounts in your organization. |

Errors: [`AccountNotManagementOrDelegatedAdministratorException`](shapes-1.md#accountnotmanagementordelegatedadministratorexception), [`OrganizationNotFoundException`](shapes-1.md#organizationnotfoundexception), [`OrganizationNotInAllFeaturesModeException`](shapes-1.md#organizationnotinallfeaturesmodeexception), [`ServiceAccessNotEnabledException`](shapes-1.md#serviceaccessnotenabledexception)

Example from the model (`smithy.api#examples` of `DisableOrganizationsRootSessions`, lines 8036-8045 of the model file, verbatim): To disable the RootSessions feature in your organization

```json
          {
            "title": "To disable the RootSessions feature in your organization",
            "documentation": "The following command disables root user sessions for privileged tasks across member accounts in your organization.",
            "output": {
              "OrganizationId": "o-aa111bb222",
              "EnabledFeatures": [
                "RootCredentialsManagement"
              ]
            }
          }
```

### `DisableOutboundWebIdentityFederation`

- Disables the outbound identity federation feature for your Amazon Web Services account. When disabled, IAM principals in the account cannot use the `GetWebIdentityToken` API to obtain JSON Web Tokens (JWTs) for authentication with external services. This operation does not affect tokens that were issued before the feature was disabled.
- HTTP: `POST /` with `Action=DisableOutboundWebIdentityFederation`
- CLI: `aws iam disable-outbound-web-identity-federation`
- boto3: `disable_outbound_web_identity_federation` (client `iam`)
- IAM actions: `iam:DisableOutboundWebIdentityFederation`

Request: none

Response: none

Errors: [`FeatureDisabledException`](shapes-1.md#featuredisabledexception)

### `EnableMFADevice`

- Enables the specified MFA device and associates it with the specified IAM user. When enabled, the MFA device is required for every subsequent login by the IAM user associated with the device.
- HTTP: `POST /` with `Action=EnableMFADevice`
- CLI: `aws iam enable-mfa-device`
- boto3: `enable_mfa_device` (client `iam`)
- IAM actions: `iam:EnableMFADevice`

Request (`EnableMFADeviceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the IAM user for whom you want to enable the MFA device.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `SerialNumber` | string | yes | length 9..256; pattern `^[\w+=/:,.@-]+$` | The serial number that uniquely identifies the MFA device. For virtual MFA devices, the serial number is the device ARN.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: =,.@:/- |
| `AuthenticationCode1` | string | yes | length 6..6; pattern `^[\d]+$` | An authentication code emitted by the device.<br>The format for this parameter is a string of six digits.<br>Important:<br>Submit your request immediately after generating the authentication codes. If you generate the codes and then wait too long to submit the request, the MFA device successfully associates with the user but the MFA device becomes out of sync. This happens because time-based one-time passwords (TOTP) expire after a short period of time. If this happens, you can [resync the device](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_sync.html). |
| `AuthenticationCode2` | string | yes | length 6..6; pattern `^[\d]+$` | A subsequent authentication code emitted by the device.<br>The format for this parameter is a string of six digits.<br>Important:<br>Submit your request immediately after generating the authentication codes. If you generate the codes and then wait too long to submit the request, the MFA device successfully associates with the user but the MFA device becomes out of sync. This happens because time-based one-time passwords (TOTP) expire after a short period of time. If this happens, you can [resync the device](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_sync.html). |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`EntityTemporarilyUnmodifiableException`](shapes-1.md#entitytemporarilyunmodifiableexception), [`InvalidAuthenticationCodeException`](shapes-1.md#invalidauthenticationcodeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `EnableOrganizationsRootCredentialsManagement`

- Enables the management of privileged root user credentials across member accounts in your organization. When you enable root credentials management for [centralized root access](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#id_root-user-access-management), the management account and the delegated administrator for IAM can manage root user credentials for member accounts in your organization.<br>Before you enable centralized root access, you must have an account configured with the following settings:<br>- You must manage your Amazon Web Services accounts in [Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_introduction.html).<br>- Enable trusted access for Identity and Access Management in Organizations. For details, see [IAM and Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/services-that-can-integrate-iam.html) in the Organizations User Guide.
- HTTP: `POST /` with `Action=EnableOrganizationsRootCredentialsManagement`
- CLI: `aws iam enable-organizations-root-credentials-management`
- boto3: `enable_organizations_root_credentials_management` (client `iam`)
- IAM actions: `iam:EnableOrganizationsRootCredentialsManagement`

Request (`EnableOrganizationsRootCredentialsManagementRequest`):

(no members)

Response (`EnableOrganizationsRootCredentialsManagementResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrganizationId` | string | length 0..34; pattern `^o-[a-z0-9]{10,32}$` | The unique identifier (ID) of an organization. |
| `EnabledFeatures` | list<[FeatureType](shapes-1.md#featuretype)> |  | The features you have enabled for centralized root access. |

Errors: [`AccountNotManagementOrDelegatedAdministratorException`](shapes-1.md#accountnotmanagementordelegatedadministratorexception), [`CallerIsNotManagementAccountException`](shapes-1.md#callerisnotmanagementaccountexception), [`OrganizationNotFoundException`](shapes-1.md#organizationnotfoundexception), [`OrganizationNotInAllFeaturesModeException`](shapes-1.md#organizationnotinallfeaturesmodeexception), [`ServiceAccessNotEnabledException`](shapes-1.md#serviceaccessnotenabledexception)

Example from the model (`smithy.api#examples` of `EnableOrganizationsRootCredentialsManagement`, lines 9173-9182 of the model file, verbatim): To enable the RootCredentialsManagement feature in your organization

```json
          {
            "title": "To enable the RootCredentialsManagement feature in your organization",
            "documentation": "The following command enables the management of privileged root user credentials across member accounts in your organization.",
            "output": {
              "OrganizationId": "o-aa111bb222",
              "EnabledFeatures": [
                "RootCredentialsManagement"
              ]
            }
          }
```

### `EnableOrganizationsRootSessions`

- Allows the management account or delegated administrator to perform privileged tasks on member accounts in your organization. For more information, see [Centrally manage root access for member accounts](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#id_root-user-access-management) in the Identity and Access Management User Guide.<br>Before you enable this feature, you must have an account configured with the following settings:<br>- You must manage your Amazon Web Services accounts in [Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_introduction.html).<br>- Enable trusted access for Identity and Access Management in Organizations. For details, see [IAM and Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/services-that-can-integrate-ra.html) in the Organizations User Guide.
- HTTP: `POST /` with `Action=EnableOrganizationsRootSessions`
- CLI: `aws iam enable-organizations-root-sessions`
- boto3: `enable_organizations_root_sessions` (client `iam`)
- IAM actions: `iam:EnableOrganizationsRootSessions`

Request (`EnableOrganizationsRootSessionsRequest`):

(no members)

Response (`EnableOrganizationsRootSessionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrganizationId` | string | length 0..34; pattern `^o-[a-z0-9]{10,32}$` | The unique identifier (ID) of an organization. |
| `EnabledFeatures` | list<[FeatureType](shapes-1.md#featuretype)> |  | The features you have enabled for centralized root access. |

Errors: [`AccountNotManagementOrDelegatedAdministratorException`](shapes-1.md#accountnotmanagementordelegatedadministratorexception), [`CallerIsNotManagementAccountException`](shapes-1.md#callerisnotmanagementaccountexception), [`OrganizationNotFoundException`](shapes-1.md#organizationnotfoundexception), [`OrganizationNotInAllFeaturesModeException`](shapes-1.md#organizationnotinallfeaturesmodeexception), [`ServiceAccessNotEnabledException`](shapes-1.md#serviceaccessnotenabledexception)

Example from the model (`smithy.api#examples` of `EnableOrganizationsRootSessions`, lines 8294-8304 of the model file, verbatim): To enable the RootSessions feature in your organization

```json
          {
            "title": "To enable the RootSessions feature in your organization",
            "documentation": "The following command allows the management account or delegated administrator to perform privileged tasks on member accounts in your organization.",
            "output": {
              "OrganizationId": "o-aa111bb222",
              "EnabledFeatures": [
                "RootCredentialsManagement",
                "RootSessions"
              ]
            }
          }
```

### `EnableOutboundWebIdentityFederation`

- Enables the outbound identity federation feature for your Amazon Web Services account. When enabled, IAM principals in your account can use the `GetWebIdentityToken` API to obtain JSON Web Tokens (JWTs) for secure authentication with external services. This operation also generates a unique issuer URL for your Amazon Web Services account.
- HTTP: `POST /` with `Action=EnableOutboundWebIdentityFederation`
- CLI: `aws iam enable-outbound-web-identity-federation`
- boto3: `enable_outbound_web_identity_federation` (client `iam`)
- IAM actions: `iam:EnableOutboundWebIdentityFederation`

Request: none

Response (`EnableOutboundWebIdentityFederationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IssuerIdentifier` | string |  | A unique issuer URL for your Amazon Web Services account that hosts the OpenID Connect (OIDC) discovery endpoints at `/.well-known/openid-configuration and /.well-known/jwks.json`. The OpenID Connect (OIDC) discovery endpoints contain verification keys and metadata necessary for token verification. |

Errors: [`FeatureEnabledException`](shapes-1.md#featureenabledexception)

### `GenerateCredentialReport`

- Generates a credential report for the Amazon Web Services account. For more information about the credential report, see [Getting credential reports](https://docs.aws.amazon.com/IAM/latest/UserGuide/credential-reports.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=GenerateCredentialReport`
- CLI: `aws iam generate-credential-report`
- boto3: `generate_credential_report` (client `iam`)
- IAM actions: `iam:GenerateCredentialReport`

Request: none

Response (`GenerateCredentialReportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `State` | [ReportStateType](shapes-1.md#reportstatetype) |  | Information about the state of the credential report. |
| `Description` | string |  | Information about the credential report. |

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `GenerateOrganizationsAccessReport`

- Generates a report for service last accessed data for Organizations. You can generate a report for any entities (organization root, organizational unit, or account) or policies in your organization.<br>To call this operation, you must be signed in using your Organizations management account credentials. You can use your long-term IAM user or root user credentials, or temporary credentials from assuming an IAM role. SCPs must be enabled for your organization root. You must have the required IAM and Organizations permissions. For more information, see [Refining permissions using service last accessed data](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_access-advisor.html) in the IAM User Guide.<br>You can generate a service last accessed data report for entities by specifying only the entity's path. This data includes a list of services that are allowed by any service control policies (SCPs) that apply to the entity.<br>You can generate a service last accessed data report for a policy by specifying an entity's path and an optional Organizations policy ID. This data includes a list of services that are allowed by the specified SCP.<br>For each service in both report types, the data includes the most recent account activity that the policy allows to account principals in the entity or the entity's children. For important information about the data, reporting period, permissions required, troubleshooting, and supported Regions see [Reducing permissions using service last accessed data](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_access-advisor.html) in the IAM User Guide.<br>Important:<br>The data includes all attempts to access Amazon Web Services, not just the successful ones. This includes all attempts that were made using the Amazon Web Services Management Console, the Amazon Web Services API through any of the SDKs, or any of the command line tools. An unexpected entry in the service last accessed data does not mean that an account has been compromised, because the request might have been denied. Refer to your CloudTrail logs as the authoritative source for information about all API calls and whether they were successful or denied access. For more information, see [Logging IAM events with CloudTrail](https://docs.aws.amazon.com/IAM/latest/UserGuide/cloudtrail-integration.html) in the IAM User Guide.<br>This operation returns a `JobId`. Use this parameter in the `[GetOrganizationsAccessReport](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetOrganizationsAccessReport.html)` operation to check the status of the report generation. To check the status of this request, use the `JobId` parameter in the `[GetOrganizationsAccessReport](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetOrganizationsAccessReport.html)` operation and test the `JobStatus` response parameter. When the job is complete, you can retrieve the report.<br>To generate a service last accessed data report for entities, specify an entity path without specifying the optional Organizations policy ID. The type of entity that you specify determines the data returned in the report.<br>- Root – When you specify the organizations root as the entity, the resulting report lists all of the services allowed by SCPs that are attached to your root. For each service, the report includes data for all accounts in your organization except the management account, because the management account is not limited by SCPs.<br>- OU – When you specify an organizational unit (OU) as the entity, the resulting report lists all of the services allowed by SCPs that are attached to the OU and its parents. For each service, the report includes data for all accounts in the OU or its children. This data excludes the management account, because the management account is not limited by SCPs.<br>- management account – When you specify the management account, the resulting report lists all Amazon Web Services services, because the management account is not limited by SCPs. For each service, the report includes data for only the management account.<br>- Account – When you specify another account as the entity, the resulting report lists all of the services allowed by SCPs that are attached to the account and its parents. For each service, the report includes data for only the specified account.<br>To generate a service last accessed data report for policies, specify an entity path and the optional Organizations policy ID. The type of entity that you specify determines the data returned for each service.<br>- Root – When you specify the root entity and a policy ID, the resulting report lists all of the services that are allowed by the specified SCP. For each service, the report includes data for all accounts in your organization to which the SCP applies. This data excludes the management account, because the management account is not limited by SCPs. If the SCP is not attached to any entities in the organization, then the report will return a list of services with no data.<br>- OU – When you specify an OU entity and a policy ID, the resulting report lists all of the services that are allowed by the specified SCP. For each service, the report includes data for all accounts in the OU or its children to which the SCP applies. This means that other accounts outside the OU that are affected by the SCP might not be included in the data. This data excludes the management account, because the management account is not limited by SCPs. If the SCP is not attached to the OU or one of its children, the report will return a list of services with no data.<br>- management account – When you specify the management account, the resulting report lists all Amazon Web Services services, because the management account is not limited by SCPs. If you specify a policy ID in the CLI or API, the policy is ignored. For each service, the report includes data for only the management account.<br>- Account – When you specify another account entity and a policy ID, the resulting report lists all of the services that are allowed by the specified SCP. For each service, the report includes data for only the specified account. This means that other accounts in the organization that are affected by the SCP might not be included in the data. If the SCP is not attached to the account, the report will return a list of services with no data.<br>Note:<br>Service last accessed data does not use other policy types when determining whether a principal could access a service. These other policy types include identity-based policies, resource-based policies, access control lists, IAM permissions boundaries, and STS assume role policies. It only applies SCP logic. For more about the evaluation of policy types, see [Evaluating policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html#policy-eval-basics) in the IAM User Guide.<br>For more information about service last accessed data, see [Reducing policy scope by viewing user activity](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_access-advisor.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=GenerateOrganizationsAccessReport`
- CLI: `aws iam generate-organizations-access-report`
- boto3: `generate_organizations_access_report` (client `iam`)
- IAM actions: `iam:GenerateOrganizationsAccessReport`

Request (`GenerateOrganizationsAccessReportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EntityPath` | string | yes | length 19..427; pattern `^o-[0-9a-z]{10,32}\/r-[0-9a-z]{4,32}[0-9a-z-\/]*$` | The path of the Organizations entity (root, OU, or account). You can build an entity path using the known structure of your organization. For example, assume that your account ID is `123456789012` and its parent OU ID is `ou-rge0-awsabcde`. The organization root ID is `r-f6g7h8i9j0example` and your organization ID is `o-a1b2c3d4e5`. Your entity path is `o-a1b2c3d4e5/r-f6g7h8i9j0example/ou-rge0-awsabcde/123456789012`. |
| `OrganizationsPolicyId` | string | no | pattern `^p-[0-9a-zA-Z_]{8,128}$` | The identifier of the Organizations service control policy (SCP). This parameter is optional.<br>This ID is used to generate information about when an account principal that is limited by the SCP attempted to access an Amazon Web Services service. |

Response (`GenerateOrganizationsAccessReportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 36..36 | The job identifier that you can use in the [GetOrganizationsAccessReport](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetOrganizationsAccessReport.html) operation. |

Errors: [`ReportGenerationLimitExceededException`](shapes-1.md#reportgenerationlimitexceededexception)

Example from the model (`smithy.api#examples` of `GenerateOrganizationsAccessReport`, lines 9744-9753 of the model file, verbatim): To generate a service last accessed data report for an organizational unit

```json
          {
            "title": "To generate a service last accessed data report for an organizational unit",
            "documentation": "The following operation generates a report for the organizational unit ou-rge0-awexample",
            "input": {
              "EntityPath": "o-a1b2c3d4e5/r-f6g7h8i9j0example/ou-1a2b3c-k9l8m7n6o5example"
            },
            "output": {
              "JobId": "examplea-1234-b567-cde8-90fg123abcd4"
            }
          }
```

### `GenerateServiceLastAccessedDetails`

- Generates a report that includes details about when an IAM resource (user, group, role, or policy) was last used in an attempt to access Amazon Web Services services. Recent activity usually appears within four hours. IAM reports activity for at least the last 400 days, or less if your Region began supporting this feature within the last year. For more information, see [Regions where data is tracked](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_access-advisor.html#access-advisor_tracking-period). For more information about services and actions for which action last accessed information is displayed, see [IAM action last accessed information services and actions](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_access-advisor-action-last-accessed.html).<br>Important:<br>The service last accessed data includes all attempts to access an Amazon Web Services API, not just the successful ones. This includes all attempts that were made using the Amazon Web Services Management Console, the Amazon Web Services API through any of the SDKs, or any of the command line tools. An unexpected entry in the service last accessed data does not mean that your account has been compromised, because the request might have been denied. Refer to your CloudTrail logs as the authoritative source for information about all API calls and whether they were successful or denied access. For more information, see [Logging IAM events with CloudTrail](https://docs.aws.amazon.com/IAM/latest/UserGuide/cloudtrail-integration.html) in the IAM User Guide.<br>The `GenerateServiceLastAccessedDetails` operation returns a `JobId`. Use this parameter in the following operations to retrieve the following details from your report:<br>- [GetServiceLastAccessedDetails](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetServiceLastAccessedDetails.html) – Use this operation for users, groups, roles, or policies to list every Amazon Web Services service that the resource could access using permissions policies. For each service, the response includes information about the most recent access attempt.<br>The `JobId` returned by `GenerateServiceLastAccessedDetail` must be used by the same role within a session, or by the same user when used to call `GetServiceLastAccessedDetail`.<br>- [GetServiceLastAccessedDetailsWithEntities](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetServiceLastAccessedDetailsWithEntities.html) – Use this operation for groups and policies to list information about the associated entities (users or roles) that attempted to access a specific Amazon Web Services service.<br>To check the status of the `GenerateServiceLastAccessedDetails` request, use the `JobId` parameter in the same operations and test the `JobStatus` response parameter.<br>For additional information about the permissions policies that allow an identity (user, group, or role) to access specific services, use the [ListPoliciesGrantingServiceAccess](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListPoliciesGrantingServiceAccess.html) operation.<br>Note:<br>Service last accessed data does not use other policy types when determining whether a resource could access a service. These other policy types include resource-based policies, access control lists, Organizations policies, IAM permissions boundaries, and STS assume role policies. It only applies permissions policy logic. For more about the evaluation of policy types, see [Evaluating policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html#policy-eval-basics) in the IAM User Guide.<br>For more information about service and action last accessed data, see [Reducing permissions using service last accessed data](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_access-advisor.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=GenerateServiceLastAccessedDetails`
- CLI: `aws iam generate-service-last-accessed-details`
- boto3: `generate_service_last_accessed_details` (client `iam`)
- IAM actions: `iam:GenerateServiceLastAccessedDetails`

Request (`GenerateServiceLastAccessedDetailsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 20..2048 | The ARN of the IAM resource (user, group, role, or managed policy) used to generate information about when the resource was last used in an attempt to access an Amazon Web Services service. |
| `Granularity` | [AccessAdvisorUsageGranularityType](shapes-1.md#accessadvisorusagegranularitytype) | no |  | The level of detail that you want to generate. You can specify whether you want to generate information about the last attempt to access services or actions. If you specify service-level granularity, this operation generates only service data. If you specify action-level granularity, it generates service and action data. If you don't include this optional parameter, the operation generates service data. |

Response (`GenerateServiceLastAccessedDetailsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 36..36 | The `JobId` that you can use in the [GetServiceLastAccessedDetails](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetServiceLastAccessedDetails.html) or [GetServiceLastAccessedDetailsWithEntities](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetServiceLastAccessedDetailsWithEntities.html) operations. The `JobId` returned by `GenerateServiceLastAccessedDetail` must be used by the same role within a session, or by the same user when used to call `GetServiceLastAccessedDetail`. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception)

Example from the model (`smithy.api#examples` of `GenerateServiceLastAccessedDetails`, lines 8797-8806 of the model file, verbatim): To generate a service last accessed data report for a policy

```json
          {
            "title": "To generate a service last accessed data report for a policy",
            "documentation": "The following operation generates a report for the policy: ExamplePolicy1",
            "input": {
              "Arn": "arn:aws:iam::123456789012:policy/ExamplePolicy1"
            },
            "output": {
              "JobId": "examplef-1305-c245-eba4-71fe298bcda7"
            }
          }
```

### `GetAccessKeyLastUsed`

- Retrieves information about when the specified access key was last used. The information includes the date and time of last use, along with the Amazon Web Services service and Region that were specified in the last request made with that key.
- HTTP: `POST /` with `Action=GetAccessKeyLastUsed`
- CLI: `aws iam get-access-key-last-used`
- boto3: `get_access_key_last_used` (client `iam`)
- IAM actions: `iam:GetAccessKeyLastUsed`

Request (`GetAccessKeyLastUsedRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessKeyId` | string | yes | length 16..128; pattern `^[\w]+$` | The identifier of an access key.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters that can consist of any upper or lowercased letter or digit. |

Response (`GetAccessKeyLastUsedResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserName` | string | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the IAM user that owns this access key. |
| `AccessKeyLastUsed` | [AccessKeyLastUsed](shapes-1.md#accesskeylastused) |  | Contains information about the last time the access key was used. |

### `GetAccountAuthorizationDetails`

- Retrieves information about all IAM users, groups, roles, and policies in your Amazon Web Services account, including their relationships to one another. Use this operation to obtain a snapshot of the configuration of IAM permissions (users, groups, roles, and policies) in your account.<br>Note:<br>Policies returned by this operation are URL-encoded compliant with [RFC 3986](https://tools.ietf.org/html/rfc3986). You can use a URL decoding method to convert the policy back to plain JSON text. For example, if you use Java, you can use the `decode` method of the `java.net.URLDecoder` utility class in the Java SDK. Other languages and SDKs provide similar functionality, and some SDKs do this decoding automatically.<br>You can optionally filter the results using the `Filter` parameter. You can paginate the results using the `MaxItems` and `Marker` parameters.
- HTTP: `POST /` with `Action=GetAccountAuthorizationDetails`
- CLI: `aws iam get-account-authorization-details`
- boto3: `get_account_authorization_details` (client `iam`)
- IAM actions: `iam:GetAccountAuthorizationDetails`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxItems`

Request (`GetAccountAuthorizationDetailsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | list<[EntityType](shapes-1.md#entitytype)> | no |  | A list of entity types used to filter the results. Only the entities that match the types you specify are included in the output. Use the value `LocalManagedPolicy` to include customer managed policies.<br>The format for this parameter is a comma-separated (if more than one) list of strings. Each string value in the list must be one of the valid values listed below. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |

Response (`GetAccountAuthorizationDetailsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserDetailList` | list<[UserDetail](shapes-1.md#userdetail)> |  | A list containing information about IAM users. |
| `GroupDetailList` | list<[GroupDetail](shapes-1.md#groupdetail)> |  | A list containing information about IAM groups. |
| `RoleDetailList` | list<[RoleDetail](shapes-1.md#roledetail)> |  | A list containing information about IAM roles. |
| `Policies` | list<[ManagedPolicyDetail](shapes-1.md#managedpolicydetail)> |  | A list containing information about managed policies. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `GetAccountPasswordPolicy`

- Retrieves the password policy for the Amazon Web Services account. This tells you the complexity requirements and mandatory rotation periods for the IAM user passwords in your account. For more information about using a password policy, see [Managing an IAM password policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_ManagingPasswordPolicies.html).
- HTTP: `POST /` with `Action=GetAccountPasswordPolicy`
- CLI: `aws iam get-account-password-policy`
- boto3: `get_account_password_policy` (client `iam`)
- IAM actions: `iam:GetAccountPasswordPolicy`

Request: none

Response (`GetAccountPasswordPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PasswordPolicy` | [PasswordPolicy](shapes-1.md#passwordpolicy) |  | A structure that contains details about the account's password policy. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `GetAccountPasswordPolicy`, lines 10020-10037 of the model file, verbatim): To see the current account password policy

```json
          {
            "title": "To see the current account password policy",
            "documentation": "The following command displays details about the password policy for the current AWS account.",
            "output": {
              "PasswordPolicy": {
                "AllowUsersToChangePassword": false,
                "RequireNumbers": true,
                "RequireLowercaseCharacters": false,
                "RequireUppercaseCharacters": false,
                "MinimumPasswordLength": 8,
                "RequireSymbols": true,
                "ExpirePasswords": false,
                "PasswordReusePrevention": 12,
                "MaxPasswordAge": 90,
                "HardExpiry": false
              }
            }
          }
```

### `GetAccountProperties`

- Retrieves the account-level properties for the caller's Amazon Web Services account. Account properties are configuration settings that control account-wide IAM features such as Role Manager.<br>The service returns properties as key-value pairs in `Namespace/PropertyName` format. Each namespace groups related configuration settings. Use [PutAccountProperties](https://docs.aws.amazon.com/IAM/latest/APIReference/API_PutAccountProperties.html) to modify these properties.
- HTTP: `POST /` with `Action=GetAccountProperties`
- CLI: `aws iam get-account-properties`
- boto3: `get_account_properties` (client `iam`)
- IAM actions: `iam:GetAccountProperties`

Request (`GetAccountPropertiesRequest`):

(no members)

Response (`GetAccountPropertiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Properties` | map<string, string> |  | A map of account property key-value pairs. Keys are in the format `Namespace/PropertyName`. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `GetAccountSummary`

- Retrieves information about IAM entity usage and IAM quotas in the Amazon Web Services account.<br>For information about IAM quotas, see [IAM and STS quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=GetAccountSummary`
- CLI: `aws iam get-account-summary`
- boto3: `get_account_summary` (client `iam`)
- IAM actions: `iam:GetAccountSummary`

Request: none

Response (`GetAccountSummaryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SummaryMap` | map<[summaryKeyType](shapes-2.md#summarykeytype), integer> |  | A set of key–value pairs containing information about IAM entity usage and IAM quotas. |

Errors: [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `GetAccountSummary`, lines 9100-9133 of the model file, verbatim): To get information about IAM entity quotas and usage in the current account

```json
          {
            "title": "To get information about IAM entity quotas and usage in the current account",
            "documentation": "The following command returns information about the IAM entity quotas and usage in the current AWS account.",
            "output": {
              "SummaryMap": {
                "Users": 27,
                "UsersQuota": 5000,
                "Groups": 15,
                "GroupsQuota": 100,
                "Policies": 8,
                "PoliciesQuota": 1000,
                "PolicySizeQuota": 5120,
                "PolicyVersionsInUse": 22,
                "PolicyVersionsInUseQuota": 10000,
                "VersionsPerPolicyQuota": 5,
                "ServerCertificates": 1,
                "ServerCertificatesQuota": 20,
                "UserPolicySizeQuota": 2048,
                "GroupPolicySizeQuota": 5120,
                "GroupsPerUserQuota": 10,
                "GlobalEndpointTokenVersion": 2,
                "SigningCertificatesPerUserQuota": 2,
                "AccessKeysPerUserQuota": 2,
                "MFADevices": 6,
                "MFADevicesInUse": 3,
                "AccountMFAEnabled": 0,
                "AccountAccessKeysPresent": 1,
                "AccountSigningCertificatesPresent": 0,
                "AttachedPoliciesPerGroupQuota": 10,
                "AttachedPoliciesPerRoleQuota": 10,
                "AttachedPoliciesPerUserQuota": 10
              }
            }
          }
```

### `GetContextKeysForCustomPolicy`

- Gets a list of all of the context keys referenced in the input policies. The policies are supplied as a list of one or more strings. To get the context keys from policies associated with an IAM user, group, or role, use [GetContextKeysForPrincipalPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetContextKeysForPrincipalPolicy.html).<br>Context keys are variables maintained by Amazon Web Services and its services that provide details about the context of an API query request. Context keys can be evaluated by testing against a value specified in an IAM policy. Use `GetContextKeysForCustomPolicy` to understand what key names and values you must supply when you call [SimulateCustomPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_SimulateCustomPolicy.html). Note that all parameters are shown in unencoded form here for clarity but must be URL encoded to be included as a part of a real HTML request.
- HTTP: `POST /` with `Action=GetContextKeysForCustomPolicy`
- CLI: `aws iam get-context-keys-for-custom-policy`
- boto3: `get_context_keys_for_custom_policy` (client `iam`)
- IAM actions: `iam:GetContextKeysForCustomPolicy`

Request (`GetContextKeysForCustomPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyInputList` | list<string> | yes |  | A list of policies for which you want the list of context keys referenced in those policies. Each document is specified as a string containing the complete, valid JSON text of an IAM policy.<br>The [regex pattern](http://wikipedia.org/wiki/regex) used to validate this parameter is a string of characters consisting of the following:<br>- Any printable ASCII character ranging from the space character (`\u0020`) through the end of the ASCII character range<br>- The printable characters in the Basic Latin and Latin-1 Supplement character set (through `\u00FF`)<br>- The special characters tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`) |

Response (`GetContextKeysForPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ContextKeyNames` | list<string> |  | The list of context keys that are referenced in the input policies. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `GetContextKeysForPrincipalPolicy`

- Gets a list of all of the context keys referenced in all the IAM policies that are attached to the specified IAM entity. The entity can be an IAM user, group, or role. If you specify a user, then the request also includes all of the policies attached to groups that the user is a member of.<br>You can optionally include a list of one or more additional policies, specified as strings. If you want to include only a list of policies by string, use [GetContextKeysForCustomPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetContextKeysForCustomPolicy.html) instead.<br>Note: This operation discloses information about the permissions granted to other users. If you do not want users to see other user's permissions, then consider allowing them to use [GetContextKeysForCustomPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetContextKeysForCustomPolicy.html) instead.<br>Context keys are variables maintained by Amazon Web Services and its services that provide details about the context of an API query request. Context keys can be evaluated by testing against a value in an IAM policy. Use [GetContextKeysForPrincipalPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetContextKeysForPrincipalPolicy.html) to understand what key names and values you must supply when you call [SimulatePrincipalPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_SimulatePrincipalPolicy.html). This operation doesn't return context keys referenced by service control policies (SCPs). Only context keys referenced by the identity-based policies attached to the specified entity, and any additional policies that you provide, are included.
- HTTP: `POST /` with `Action=GetContextKeysForPrincipalPolicy`
- CLI: `aws iam get-context-keys-for-principal-policy`
- boto3: `get_context_keys_for_principal_policy` (client `iam`)
- IAM actions: `iam:GetContextKeysForPrincipalPolicy`

Request (`GetContextKeysForPrincipalPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicySourceArn` | string | yes | length 20..2048 | The ARN of a user, group, or role whose policies contain the context keys that you want listed. If you specify a user, the list includes context keys that are found in all policies that are attached to the user. The list also includes all groups that the user is a member of. If you pick a group or a role, then it includes only those context keys that are found in policies attached to that entity. Note that all parameters are shown in unencoded form here for clarity, but must be URL encoded to be included as a part of a real HTML request.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `PolicyInputList` | list<string> | no |  | An optional list of additional policies for which you want the list of context keys that are referenced.<br>The [regex pattern](http://wikipedia.org/wiki/regex) used to validate this parameter is a string of characters consisting of the following:<br>- Any printable ASCII character ranging from the space character (`\u0020`) through the end of the ASCII character range<br>- The printable characters in the Basic Latin and Latin-1 Supplement character set (through `\u00FF`)<br>- The special characters tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`) |

Response (`GetContextKeysForPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ContextKeyNames` | list<string> |  | The list of context keys that are referenced in the input policies. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception)

### `GetCredentialReport`

- Retrieves a credential report for the Amazon Web Services account. For more information about the credential report, see [Getting credential reports](https://docs.aws.amazon.com/IAM/latest/UserGuide/credential-reports.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=GetCredentialReport`
- CLI: `aws iam get-credential-report`
- boto3: `get_credential_report` (client `iam`)
- IAM actions: `iam:GetCredentialReport`

Request: none

Response (`GetCredentialReportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Content` | blob |  | Contains the credential report. The report is Base64-encoded. |
| `ReportFormat` | [ReportFormatType](shapes-1.md#reportformattype) |  | The format (MIME type) of the credential report. |
| `GeneratedTime` | timestamp |  | The date and time when the credential report was created, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601). |

Errors: [`CredentialReportExpiredException`](shapes-1.md#credentialreportexpiredexception), [`CredentialReportNotPresentException`](shapes-1.md#credentialreportnotpresentexception), [`CredentialReportNotReadyException`](shapes-1.md#credentialreportnotreadyexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `GetDelegationRequest`

- Retrieves information about a specific delegation request.<br>If a delegation request has no owner or owner account, `GetDelegationRequest` for that delegation request can be called by any account. If the owner account is assigned but there is no owner id, only identities within that owner account can call `GetDelegationRequest` for the delegation request. Once the delegation request is fully owned, the owner of the request gets a default permission to get that delegation request. For more details, see [Managing Permissions for Delegation Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies-temporary-delegation.html#temporary-delegation-managing-permissions).
- HTTP: `POST /` with `Action=GetDelegationRequest`
- CLI: `aws iam get-delegation-request`
- boto3: `get_delegation_request` (client `iam`)
- IAM actions: `iam:GetDelegationRequest`

Request (`GetDelegationRequestRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DelegationRequestId` | string | yes | length 16..128; pattern `^[\w-]+$` | The unique identifier of the delegation request to retrieve. |
| `DelegationPermissionCheck` | boolean | no | model default `false` | Specifies whether to perform a permission check for the delegation request.<br>If set to true, the `GetDelegationRequest` API call will start a permission check process. This process calculates whether the caller has sufficient permissions to cover the asks from this delegation request.<br>Setting this parameter to true does not guarantee an answer in the response. See the `PermissionCheckStatus` and the `PermissionCheckResult` response attributes for further details. |

Response (`GetDelegationRequestResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DelegationRequest` | [DelegationRequest](shapes-1.md#delegationrequest) |  | The delegation request object containing all details about the request. |
| `PermissionCheckStatus` | [permissionCheckStatusType](shapes-2.md#permissioncheckstatustype) |  | The status of the permission check for the delegation request.<br>This value indicates the status of the process to check whether the caller has sufficient permissions to cover the requested actions in the delegation request. Since this is an asynchronous process, there are three potential values:<br>- `IN_PROGRESS` : The permission check process has started.<br>- `COMPLETED` : The permission check process has completed. The `PermissionCheckResult` will include the result.<br>- `FAILED` : The permission check process has failed. |
| `PermissionCheckResult` | [permissionCheckResultType](shapes-1.md#permissioncheckresulttype) |  | The result of the permission check, indicating whether the caller has sufficient permissions to cover the requested permissions. This is an approximate result.<br>- `ALLOWED` : The caller has sufficient permissions cover all the requested permissions.<br>- `DENIED` : The caller does not have sufficient permissions to cover all the requested permissions.<br>- `UNSURE` : It is not possible to determine whether the caller has all the permissions needed. This output is most likely for cases when the caller has permissions with conditions. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `GetGroup`

- Returns a list of IAM users that are in the specified IAM group. You can paginate the results using the `MaxItems` and `Marker` parameters.
- HTTP: `POST /` with `Action=GetGroup`
- CLI: `aws iam get-group`
- boto3: `get_group` (client `iam`)
- IAM actions: `iam:GetGroup`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Users`, pageSize `MaxItems`

Request (`GetGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the group.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`GetGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Group` | [Group](shapes-1.md#group) |  | A structure that contains details about the group. |
| `Users` | list<[User](shapes-1.md#user)> |  | A list of users in the group. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `GetGroupPolicy`

- Retrieves the specified inline policy document that is embedded in the specified IAM group.<br>Note:<br>Policies returned by this operation are URL-encoded compliant with [RFC 3986](https://tools.ietf.org/html/rfc3986). You can use a URL decoding method to convert the policy back to plain JSON text. For example, if you use Java, you can use the `decode` method of the `java.net.URLDecoder` utility class in the Java SDK. Other languages and SDKs provide similar functionality, and some SDKs do this decoding automatically.<br>An IAM group can also have managed policies attached to it. To retrieve a managed policy document that is attached to a group, use [GetPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetPolicy.html) to determine the policy's default version, then use [GetPolicyVersion](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetPolicyVersion.html) to retrieve the policy document.<br>For more information about policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=GetGroupPolicy`
- CLI: `aws iam get-group-policy`
- boto3: `get_group_policy` (client `iam`)
- IAM actions: `iam:GetGroupPolicy`

Request (`GetGroupPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the group the policy is associated with.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `PolicyName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the policy document to get.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |

Response (`GetGroupPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GroupName` | string | length 1..128; pattern `^[\w+=,.@-]+$` | The group the policy is associated with. |
| `PolicyName` | string | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the policy. |
| `PolicyDocument` | string | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The policy document.<br>IAM stores policies in JSON format. However, resources that were created using CloudFormation templates can be formatted in YAML. CloudFormation always converts a YAML policy to JSON format before submitting it to IAM. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `GetHumanReadableSummary`

- Retrieves a human readable summary for a given entity. At this time, the only supported entity type is `delegation-request`<br>This method uses a Large Language Model (LLM) to generate the summary.<br>If a delegation request has no owner or owner account, `GetHumanReadableSummary` for that delegation request can be called by any account. If the owner account is assigned but there is no owner id, only identities within that owner account can call `GetHumanReadableSummary` for the delegation request to retrieve a summary of that request. Once the delegation request is fully owned, the owner of the request gets a default permission to get that delegation request. For more details, read default permissions granted to delegation requests. These rules are identical to [GetDelegationRequest](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetDelegationRequest.html) API behavior, such that a party who has permissions to call [GetDelegationRequest](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetDelegationRequest.html) for a given delegation request will always be able to retrieve the human readable summary for that request.
- HTTP: `POST /` with `Action=GetHumanReadableSummary`
- CLI: `aws iam get-human-readable-summary`
- boto3: `get_human_readable_summary` (client `iam`)
- IAM actions: `iam:GetHumanReadableSummary`

Request (`GetHumanReadableSummaryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EntityArn` | string | yes | length 20..2048 | Arn of the entity to be summarized. At this time, the only supported entity type is `delegation-request` |
| `Locale` | string | no | length 2..12 | A string representing the locale to use for the summary generation. The supported locale strings are based on the Supported languages of the Amazon Web Services Management Console. |

Response (`GetHumanReadableSummaryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SummaryContent` | string | length 0..10000 | Summary content in the specified locale. Summary content is non-empty only if the `SummaryState` is `AVAILABLE`. |
| `Locale` | string | length 2..12 | The locale that this response was generated for. This maps to the input locale. |
| `SummaryState` | [summaryStateType](shapes-2.md#summarystatetype) |  | State of summary generation. This generation process is asynchronous and this attribute indicates the state of the generation process. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `GetInstanceProfile`

- Retrieves information about the specified instance profile, including the instance profile's path, GUID, ARN, and role. For more information about instance profiles, see [Using instance profiles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2_instance-profiles.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=GetInstanceProfile`
- CLI: `aws iam get-instance-profile`
- boto3: `get_instance_profile` (client `iam`)
- IAM actions: `iam:GetInstanceProfile`

Request (`GetInstanceProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceProfileName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the instance profile to get information about.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |

Response (`GetInstanceProfileResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceProfile` | [InstanceProfile](shapes-1.md#instanceprofile) |  | A structure containing details about the instance profile. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `GetInstanceProfile`, lines 10624-10649 of the model file, verbatim): To get information about an instance profile

```json
          {
            "title": "To get information about an instance profile",
            "documentation": "The following command gets information about the instance profile named ExampleInstanceProfile.",
            "input": {
              "InstanceProfileName": "ExampleInstanceProfile"
            },
            "output": {
              "InstanceProfile": {
                "InstanceProfileId": "AID2MAB8DPLSRHEXAMPLE",
                "Roles": [
                  {
                    "AssumeRolePolicyDocument": "<URL-encoded-JSON>",
                    "RoleId": "AIDGPMS9RO4H3FEXAMPLE",
                    "CreateDate": "2013-01-09T06:33:26Z",
                    "Path": "/",
                    "RoleName": "Test-Role",
                    "Arn": "arn:aws:iam::336924118301:role/Test-Role"
                  }
                ],
                "CreateDate": "2013-06-12T23:52:02Z",
                "InstanceProfileName": "ExampleInstanceProfile",
                "Path": "/",
                "Arn": "arn:aws:iam::336924118301:instance-profile/ExampleInstanceProfile"
              }
            }
          }
```

### `GetLoginProfile`

- Retrieves the user name for the specified IAM user. A login profile is created when you create a password for the user to access the Amazon Web Services Management Console. If the user does not exist or does not have a password, the operation returns a 404 (`NoSuchEntity`) error.<br>If you create an IAM user with access to the console, the `CreateDate` reflects the date you created the initial password for the user.<br>If you create an IAM user with programmatic access, and then later add a password for the user to access the Amazon Web Services Management Console, the `CreateDate` reflects the initial password creation date. A user with programmatic access does not have a login profile unless you create a password for the user to access the Amazon Web Services Management Console.
- HTTP: `POST /` with `Action=GetLoginProfile`
- CLI: `aws iam get-login-profile`
- boto3: `get_login_profile` (client `iam`)
- IAM actions: `iam:GetLoginProfile`

Request (`GetLoginProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the user whose login profile you want to retrieve.<br>This parameter is optional. If no user name is included, it defaults to the principal making the request. When you make this request with root user credentials, you must use an [AssumeRoot](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoot.html) session to omit the user name.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |

Response (`GetLoginProfileResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LoginProfile` | [LoginProfile](shapes-1.md#loginprofile) |  | A structure containing the user name and the profile creation date for the user. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `GetLoginProfile`, lines 9708-9720 of the model file, verbatim): To get password information for an IAM user

```json
          {
            "title": "To get password information for an IAM user",
            "documentation": "The following command gets information about the password for the IAM user named Anika.",
            "input": {
              "UserName": "Anika"
            },
            "output": {
              "LoginProfile": {
                "UserName": "Anika",
                "CreateDate": "2012-09-21T23:03:39Z"
              }
            }
          }
```

### `GetMFADevice`

- Retrieves information about an MFA device for a specified user.
- HTTP: `POST /` with `Action=GetMFADevice`
- CLI: `aws iam get-mfa-device`
- boto3: `get_mfa_device` (client `iam`)
- IAM actions: `iam:GetMFADevice`

Request (`GetMFADeviceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SerialNumber` | string | yes | length 9..256; pattern `^[\w+=/:,.@-]+$` | Serial number that uniquely identifies the MFA device. For this API, we only accept FIDO security key [ARNs](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference-arns.html). |
| `UserName` | string | no | length 1..64; pattern `^[\w+=,.@-]+$` | The friendly name identifying the user. |

Response (`GetMFADeviceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserName` | string | length 1..64; pattern `^[\w+=,.@-]+$` | The friendly name identifying the user. |
| `SerialNumber` | string | length 9..256; pattern `^[\w+=/:,.@-]+$` | Serial number that uniquely identifies the MFA device. For this API, we only accept FIDO security key [ARNs](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference-arns.html). |
| `EnableDate` | timestamp |  | The date that a specified user's MFA device was first enabled. |
| `Certifications` | map<string, string> |  | The certifications of a specified user's MFA device. We currently provide FIPS-140-2, FIPS-140-3, and FIDO certification levels obtained from [FIDO Alliance Metadata Service (MDS)](https://fidoalliance.org/metadata/). |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `GetOpenIDConnectProvider`

- Returns information about the specified OpenID Connect (OIDC) provider resource object in IAM.
- HTTP: `POST /` with `Action=GetOpenIDConnectProvider`
- CLI: `aws iam get-open-id-connect-provider`
- boto3: `get_open_id_connect_provider` (client `iam`)
- IAM actions: `iam:GetOpenIDConnectProvider`

Request (`GetOpenIDConnectProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpenIDConnectProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the OIDC provider resource object in IAM to get information for. You can get a list of OIDC provider resource ARNs by using the [ListOpenIDConnectProviders](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListOpenIDConnectProviders.html) operation.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |

Response (`GetOpenIDConnectProviderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Url` | string | length 1..255 | The URL that the IAM OIDC provider resource object is associated with. For more information, see [CreateOpenIDConnectProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateOpenIDConnectProvider.html). |
| `ClientIDList` | list<string> |  | A list of client IDs (also known as audiences) that are associated with the specified IAM OIDC provider resource object. For more information, see [CreateOpenIDConnectProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateOpenIDConnectProvider.html). |
| `ThumbprintList` | list<string> |  | A list of certificate thumbprints that are associated with the specified IAM OIDC provider resource object. For more information, see [CreateOpenIDConnectProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateOpenIDConnectProvider.html). |
| `CreateDate` | timestamp |  | The date and time when the IAM OIDC provider resource object was created in the Amazon Web Services account. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | A list of tags that are attached to the specified IAM OIDC provider. The returned list of tags is sorted by tag key. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide. |
| `ContextProvider` | [ContextProvider](shapes-1.md#contextprovider) |  | The trusted identity propagation context provider configuration associated with the IAM OIDC provider resource object. For more information, see [ContextProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ContextProvider.html).<br>This element is returned only when a trusted identity propagation context provider is configured for the OIDC provider. |
| `IdentityCenterInstanceArn` | string | length 1..1224 | The Amazon Resource Name (ARN) of the IAM Identity Center instance associated with the IAM OIDC provider resource object.<br>For the format, see [InstanceMetadata](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_InstanceMetadata.html) in the IAM Identity Center API Reference.<br>This element is returned only when an IAM Identity Center instance is associated with the OIDC provider. |
| `IdentityStoreArn` | string | length 20..2048 | The Amazon Resource Name (ARN) of the identity store that is resolved from the associated IAM Identity Center instance.<br>For the format, see [InstanceMetadata](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_InstanceMetadata.html) in the IAM Identity Center API Reference.<br>This element is returned only when an IAM Identity Center instance is associated with the OIDC provider. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `GetOpenIDConnectProvider`, lines 9850-9879 of the model file, verbatim): To get information about an OIDC provider

```json
          {
            "title": "To get information about an OIDC provider",
            "documentation": "The following example returns the configuration of an OIDC provider, including its trusted identity propagation context provider and the associated IAM Identity Center instance.",
            "input": {
              "OpenIDConnectProviderArn": "arn:aws:iam::123456789012:oidc-provider/server.example.com"
            },
            "output": {
              "Url": "server.example.com",
              "ClientIDList": [
                "my-application-id"
              ],
              "ThumbprintList": [
                "3768084dfb3d2b68b7897bf5f565da8efEXAMPLE"
              ],
              "CreateDate": "2026-11-01T17:22:18Z",
              "Tags": [],
              "ContextProvider": {
                "SubjectSourceKey": "sub",
                "SubjectTypeValue": "user",
                "KeyDefinitionList": [
                  {
                    "SourceKey": "department",
                    "TargetKey": "department"
                  }
                ]
              },
              "IdentityCenterInstanceArn": "arn:aws:sso:::instance/ssoins-1234567890abcdef",
              "IdentityStoreArn": "arn:aws:identitystore::123456789012:identitystore/d-1234567890"
            }
          }
```

### `GetOrganizationsAccessReport`

- Retrieves the service last accessed data report for Organizations that was previously generated using the `[GenerateOrganizationsAccessReport](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GenerateOrganizationsAccessReport.html)` operation. This operation retrieves the status of your report job and the report contents.<br>Depending on the parameters that you passed when you generated the report, the data returned could include different information. For details, see [GenerateOrganizationsAccessReport](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GenerateOrganizationsAccessReport.html).<br>To call this operation, you must be signed in to the management account in your organization. SCPs must be enabled for your organization root. You must have permissions to perform this operation. For more information, see [Refining permissions using service last accessed data](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_access-advisor.html) in the IAM User Guide.<br>For each service that principals in an account (root user, IAM users, or IAM roles) could access using SCPs, the operation returns details about the most recent access attempt. If there was no attempt, the service is listed without details about the most recent attempt to access the service. If the operation fails, it returns the reason that it failed.<br>By default, the list is sorted by service namespace.
- HTTP: `POST /` with `Action=GetOrganizationsAccessReport`
- CLI: `aws iam get-organizations-access-report`
- boto3: `get_organizations_access_report` (client `iam`)
- IAM actions: `iam:GetOrganizationsAccessReport`

Request (`GetOrganizationsAccessReportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 36..36 | The identifier of the request generated by the [GenerateOrganizationsAccessReport](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GenerateOrganizationsAccessReport.html) operation. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `SortKey` | [sortKeyType](shapes-2.md#sortkeytype) | no |  | The key that is used to sort the results. If you choose the namespace key, the results are returned in alphabetical order. If you choose the time key, the results are sorted numerically by the date and time. |

Response (`GetOrganizationsAccessReportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobStatus` | [jobStatusType](shapes-1.md#jobstatustype) |  | The status of the job. |
| `JobCreationDate` | timestamp |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the report job was created. |
| `JobCompletionDate` | timestamp |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the generated report job was completed or failed.<br>This field is null if the job is still in progress, as indicated by a job status value of `IN_PROGRESS`. |
| `NumberOfServicesAccessible` | integer |  | The number of services that the applicable SCPs allow account principals to access. |
| `NumberOfServicesNotAccessed` | integer |  | The number of services that account principals are allowed but did not attempt to access. |
| `AccessDetails` | list<[AccessDetail](shapes-1.md#accessdetail)> |  | An object that contains details about the most recent attempt to access the service. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string | length 1..320; pattern `^[\u0020-\u00FF]+$` | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |
| `ErrorDetails` | [ErrorDetails](shapes-1.md#errordetails) |  |  |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception)

Example from the model (`smithy.api#examples` of `GetOrganizationsAccessReport`, lines 9971-10008 of the model file, verbatim): To get details from a previously generated organizational unit report

```json
          {
            "title": "To get details from a previously generated organizational unit report",
            "documentation": "The following operation gets details about the report with the job ID: examplea-1234-b567-cde8-90fg123abcd4",
            "input": {
              "JobId": "examplea-1234-b567-cde8-90fg123abcd4"
            },
            "output": {
              "IsTruncated": false,
              "JobCompletionDate": "2019-06-18T19:47:35.241Z",
              "JobCreationDate": "2019-06-18T19:47:31.466Z",
              "JobStatus": "COMPLETED",
              "NumberOfServicesAccessible": 3,
              "NumberOfServicesNotAccessed": 1,
              "AccessDetails": [
                {
                  "EntityPath": "o-a1b2c3d4e5/r-f6g7h8i9j0example/ou-1a2b3c-k9l8m7n6o5example/111122223333",
                  "LastAuthenticatedTime": "2019-05-25T16:29:52Z",
                  "Region": "us-east-1",
                  "ServiceName": "Amazon DynamoDB",
                  "ServiceNamespace": "dynamodb",
                  "TotalAuthenticatedEntities": 2
                },
                {
                  "EntityPath": "o-a1b2c3d4e5/r-f6g7h8i9j0example/ou-1a2b3c-k9l8m7n6o5example/123456789012",
                  "LastAuthenticatedTime": "2019-06-15T13:12:06Z",
                  "Region": "us-east-1",
                  "ServiceName": "AWS Identity and Access Management",
                  "ServiceNamespace": "iam",
                  "TotalAuthenticatedEntities": 4
                },
                {
                  "ServiceName": "Amazon Simple Storage Service",
                  "ServiceNamespace": "s3",
                  "TotalAuthenticatedEntities": 0
                }
              ]
            }
          }
```

### `GetOutboundWebIdentityFederationInfo`

- Retrieves the configuration information for the outbound identity federation feature in your Amazon Web Services account. The response includes the unique issuer URL for your Amazon Web Services account and the current enabled/disabled status of the feature. Use this operation to obtain the issuer URL that you need to configure trust relationships with external services.
- HTTP: `POST /` with `Action=GetOutboundWebIdentityFederationInfo`
- CLI: `aws iam get-outbound-web-identity-federation-info`
- boto3: `get_outbound_web_identity_federation_info` (client `iam`)
- IAM actions: `iam:GetOutboundWebIdentityFederationInfo`

Request: none

Response (`GetOutboundWebIdentityFederationInfoResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IssuerIdentifier` | string |  | A unique issuer URL for your Amazon Web Services account that hosts the OpenID Connect (OIDC) discovery endpoints at `/.well-known/openid-configuration and /.well-known/jwks.json`. The OpenID Connect (OIDC) discovery endpoints contain verification keys and metadata necessary for token verification. |
| `JwtVendingEnabled` | boolean | model default `false` | Indicates whether outbound identity federation is currently enabled for your Amazon Web Services account. When true, IAM principals in the account can call the `GetWebIdentityToken` API to obtain JSON Web Tokens (JWTs) for authentication with external services. |

Errors: [`FeatureDisabledException`](shapes-1.md#featuredisabledexception)

### `GetPolicy`

- Retrieves information about the specified managed policy, including the policy's default version and the total number of IAM users, groups, and roles to which the policy is attached. To retrieve the list of the specific users, groups, and roles that the policy is attached to, use [ListEntitiesForPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListEntitiesForPolicy.html). This operation returns metadata about the policy. To retrieve the actual policy document for a specific version of the policy, use [GetPolicyVersion](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetPolicyVersion.html).<br>This operation retrieves information about managed policies. To retrieve information about an inline policy that is embedded with an IAM user, group, or role, use [GetUserPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetUserPolicy.html), [GetGroupPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetGroupPolicy.html), or [GetRolePolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetRolePolicy.html).<br>For more information about policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=GetPolicy`
- CLI: `aws iam get-policy`
- boto3: `get_policy` (client `iam`)
- IAM actions: `iam:GetPolicy`

Request (`GetPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the managed policy that you want information about.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |

Response (`GetPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Policy` | [Policy](shapes-1.md#policy) |  | A structure containing details about the policy. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `GetPolicyVersion`

- Retrieves information about the specified version of the specified managed policy, including the policy document.<br>Note:<br>Policies returned by this operation are URL-encoded compliant with [RFC 3986](https://tools.ietf.org/html/rfc3986). You can use a URL decoding method to convert the policy back to plain JSON text. For example, if you use Java, you can use the `decode` method of the `java.net.URLDecoder` utility class in the Java SDK. Other languages and SDKs provide similar functionality, and some SDKs do this decoding automatically.<br>To list the available versions for a policy, use [ListPolicyVersions](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListPolicyVersions.html).<br>This operation retrieves information about managed policies. To retrieve information about an inline policy that is embedded in a user, group, or role, use [GetUserPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetUserPolicy.html), [GetGroupPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetGroupPolicy.html), or [GetRolePolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetRolePolicy.html).<br>For more information about the types of policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.<br>For more information about managed policy versions, see [Versioning for managed policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-versions.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=GetPolicyVersion`
- CLI: `aws iam get-policy-version`
- boto3: `get_policy_version` (client `iam`)
- IAM actions: `iam:GetPolicyVersion`

Request (`GetPolicyVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the managed policy that you want information about.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `VersionId` | string | yes | pattern `^v[1-9][0-9]*(\.[A-Za-z0-9-]*)?$` | Identifies the policy version to retrieve.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters that consists of the lowercase letter 'v' followed by one or two digits, and optionally followed by a period '.' and a string of letters and digits. |

Response (`GetPolicyVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyVersion` | [PolicyVersion](shapes-1.md#policyversion) |  | A structure containing details about the policy version. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `GetRole`

- Retrieves information about the specified role, including the role's path, GUID, ARN, and the role's trust policy that grants permission to assume the role. For more information about roles, see [IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html) in the IAM User Guide.<br>Note:<br>Policies returned by this operation are URL-encoded compliant with [RFC 3986](https://tools.ietf.org/html/rfc3986). You can use a URL decoding method to convert the policy back to plain JSON text. For example, if you use Java, you can use the `decode` method of the `java.net.URLDecoder` utility class in the Java SDK. Other languages and SDKs provide similar functionality, and some SDKs do this decoding automatically.
- HTTP: `POST /` with `Action=GetRole`
- CLI: `aws iam get-role`
- boto3: `get_role` (client `iam`)
- IAM actions: `iam:GetRole`

Request (`GetRoleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the IAM role to get information about.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |

Response (`GetRoleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Role` | [Role](shapes-1.md#role) |  | A structure containing details about the IAM role. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `GetRole`, lines 11313-11334 of the model file, verbatim): To get information about an IAM role

```json
          {
            "title": "To get information about an IAM role",
            "documentation": "The following command gets information about the role named Test-Role.",
            "input": {
              "RoleName": "Test-Role"
            },
            "output": {
              "Role": {
                "Arn": "arn:aws:iam::123456789012:role/Test-Role",
                "AssumeRolePolicyDocument": "<URL-encoded-JSON>",
                "CreateDate": "2013-04-18T05:01:58Z",
                "MaxSessionDuration": 3600,
                "Path": "/",
                "RoleId": "AROADBQP57FF2AEXAMPLE",
                "RoleLastUsed": {
                  "LastUsedDate": "2019-11-18T05:01:58Z",
                  "Region": "us-east-1"
                },
                "RoleName": "Test-Role"
              }
            }
          }
```

### `GetRolePolicy`

- Retrieves the specified inline policy document that is embedded with the specified IAM role.<br>Note:<br>Policies returned by this operation are URL-encoded compliant with [RFC 3986](https://tools.ietf.org/html/rfc3986). You can use a URL decoding method to convert the policy back to plain JSON text. For example, if you use Java, you can use the `decode` method of the `java.net.URLDecoder` utility class in the Java SDK. Other languages and SDKs provide similar functionality, and some SDKs do this decoding automatically.<br>An IAM role can also have managed policies attached to it. To retrieve a managed policy document that is attached to a role, use [GetPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetPolicy.html) to determine the policy's default version, then use [GetPolicyVersion](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetPolicyVersion.html) to retrieve the policy document.<br>For more information about policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.<br>For more information about roles, see [IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=GetRolePolicy`
- CLI: `aws iam get-role-policy`
- boto3: `get_role_policy` (client `iam`)
- IAM actions: `iam:GetRolePolicy`

Request (`GetRolePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the role associated with the policy.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `PolicyName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the policy document to get.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |

Response (`GetRolePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RoleName` | string | length 1..64; pattern `^[\w+=,.@-]+$` | The role the policy is associated with. |
| `PolicyName` | string | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the policy. |
| `PolicyDocument` | string | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The policy document.<br>IAM stores policies in JSON format. However, resources that were created using CloudFormation templates can be formatted in YAML. CloudFormation always converts a YAML policy to JSON format before submitting it to IAM. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `GetRoleTemplateVersion`

- Retrieves information about a version of the specified role template. Role templates define a reusable configuration—including role name and path patterns, trust policy, inline and managed policies, permissions boundary, tags, and maximum session duration—that you use to create IAM roles with [AcquireRole](https://docs.aws.amazon.com/IAM/latest/APIReference/API_AcquireRole.html).<br>If you do not specify a minor version, the service returns the template's default minor version.
- HTTP: `POST /` with `Action=GetRoleTemplateVersion`
- CLI: `aws iam get-role-template-version`
- boto3: `get_role_template_version` (client `iam`)
- IAM actions: `iam:GetRoleTemplateVersion`

Request (`GetRoleTemplateVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the role template whose version you want to retrieve.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `MinorVersion` | integer | no |  | The minor version of the role template to retrieve. If you do not specify a minor version, the service returns the template's default minor version. |

Response (`GetRoleTemplateVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RoleTemplateVersion` | [RoleTemplateVersion](shapes-1.md#roletemplateversion) |  | A structure that contains details about the requested role template version. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `GetSAMLProvider`

- Returns the SAML provider metadocument that was uploaded when the IAM SAML provider resource object was created or updated.<br>Note:<br>This operation requires [Signature Version 4](https://docs.aws.amazon.com/general/latest/gr/signature-version-4.html).
- HTTP: `POST /` with `Action=GetSAMLProvider`
- CLI: `aws iam get-saml-provider`
- boto3: `get_saml_provider` (client `iam`)
- IAM actions: `iam:GetSAMLProvider`

Request (`GetSAMLProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SAMLProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the SAML provider resource object in IAM to get information about.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |

Response (`GetSAMLProviderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SAMLProviderUUID` | string | length 22..64; pattern `^[A-Z0-9]+$` | The unique identifier assigned to the SAML provider. |
| `SAMLMetadataDocument` | string | length 1000..10000000 | The XML metadata document that includes information about an identity provider. |
| `ContextProvider` | [ContextProvider](shapes-1.md#contextprovider) |  | The trusted identity propagation context provider configuration associated with the SAML provider. For more information, see [ContextProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ContextProvider.html).<br>This element is returned only when a trusted identity propagation context provider is configured for the SAML provider. |
| `SAMLKeyHashes` | list<[SAMLKeyHashEntry](shapes-1.md#samlkeyhashentry)> |  | The key hashes associated with the SAML provider, grouped by identity provider issuer. For more information, see [SAMLKeyHashEntry](https://docs.aws.amazon.com/IAM/latest/APIReference/API_SAMLKeyHashEntry.html). |
| `CreateDate` | timestamp |  | The date and time when the SAML provider was created. |
| `ValidUntil` | timestamp |  | The expiration date and time for the SAML provider. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | A list of tags that are attached to the specified IAM SAML provider. The returned list of tags is sorted by tag key. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide. |
| `AssertionEncryptionMode` | [assertionEncryptionModeType](shapes-1.md#assertionencryptionmodetype) |  | Specifies the encryption setting for the SAML provider. |
| `PrivateKeyList` | list<[SAMLPrivateKey](shapes-1.md#samlprivatekey)> | length 0..2 | The private key metadata for the SAML provider. |
| `IdentityCenterInstanceArn` | string | length 1..1224 | The Amazon Resource Name (ARN) of the IAM Identity Center instance associated with the SAML provider.<br>For the format, see [InstanceMetadata](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_InstanceMetadata.html) in the IAM Identity Center API Reference.<br>This element is returned only when an IAM Identity Center instance is associated with the SAML provider. |
| `IdentityStoreArn` | string | length 20..2048 | The Amazon Resource Name (ARN) of the identity store that is resolved from the associated IAM Identity Center instance.<br>For the format, see [InstanceMetadata](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_InstanceMetadata.html) in the IAM Identity Center API Reference.<br>This element is returned only when an IAM Identity Center instance is associated with the SAML provider. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `GetSAMLProvider`, lines 10530-10563 of the model file, verbatim): To get information about a SAML provider

```json
          {
            "title": "To get information about a SAML provider",
            "documentation": "The following example returns the configuration of a SAML provider, including its trusted identity propagation context provider, the issuer key hashes, and the associated IAM Identity Center instance.",
            "input": {
              "SAMLProviderArn": "arn:aws:iam::123456789012:saml-provider/MyUniversity"
            },
            "output": {
              "SAMLProviderUUID": "SAMLPROVIDERUUIDEXAMPLE",
              "CreateDate": "2026-11-01T17:22:18Z",
              "ValidUntil": "2036-11-01T17:22:18Z",
              "AssertionEncryptionMode": "Allowed",
              "Tags": [],
              "ContextProvider": {
                "SubjectSourceKey": "email",
                "SubjectTypeValue": "user",
                "KeyDefinitionList": [
                  {
                    "SourceKey": "department",
                    "TargetKey": "department"
                  }
                ]
              },
              "SAMLKeyHashes": [
                {
                  "IssuerURL": "https://idp.example.com/saml",
                  "KeyHashes": [
                    "a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8EXAMPLE"
                  ]
                }
              ],
              "IdentityCenterInstanceArn": "arn:aws:sso:::instance/ssoins-1234567890abcdef",
              "IdentityStoreArn": "arn:aws:identitystore::123456789012:identitystore/d-1234567890"
            }
          }
```

### `GetSSHPublicKey`

- Retrieves the specified SSH public key, including metadata about the key.<br>The SSH public key retrieved by this operation is used only for authenticating the associated IAM user to an CodeCommit repository. For more information about using SSH keys to authenticate to an CodeCommit repository, see [Set up CodeCommit for SSH connections](https://docs.aws.amazon.com/codecommit/latest/userguide/setting-up-credentials-ssh.html) in the CodeCommit User Guide.
- HTTP: `POST /` with `Action=GetSSHPublicKey`
- CLI: `aws iam get-ssh-public-key`
- boto3: `get_ssh_public_key` (client `iam`)
- IAM actions: `iam:GetSSHPublicKey`

Request (`GetSSHPublicKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the IAM user associated with the SSH public key.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `SSHPublicKeyId` | string | yes | length 20..128; pattern `^[\w]+$` | The unique identifier for the SSH public key.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters that can consist of any upper or lowercased letter or digit. |
| `Encoding` | [encodingType](shapes-1.md#encodingtype) | yes |  | Specifies the public key encoding format to use in the response. To retrieve the public key in ssh-rsa format, use `SSH`. To retrieve the public key in PEM format, use `PEM`. |

Response (`GetSSHPublicKeyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SSHPublicKey` | [SSHPublicKey](shapes-1.md#sshpublickey) |  | A structure containing details about the SSH public key. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`UnrecognizedPublicKeyEncodingException`](shapes-1.md#unrecognizedpublickeyencodingexception)

### `GetServerCertificate`

- Retrieves information about the specified server certificate stored in IAM.<br>For more information about working with server certificates, see [Working with server certificates](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_server-certs.html) in the IAM User Guide. This topic includes a list of Amazon Web Services services that can use the server certificates that you manage with IAM.
- HTTP: `POST /` with `Action=GetServerCertificate`
- CLI: `aws iam get-server-certificate`
- boto3: `get_server_certificate` (client `iam`)
- IAM actions: `iam:GetServerCertificate`

Request (`GetServerCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerCertificateName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the server certificate you want to retrieve information about.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |

Response (`GetServerCertificateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServerCertificate` | [ServerCertificate](shapes-1.md#servercertificate) |  | A structure containing details about the server certificate. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `GetServiceLastAccessedDetails`

- Retrieves a service last accessed report that was created using the `GenerateServiceLastAccessedDetails` operation. You can use the `JobId` parameter in `GetServiceLastAccessedDetails` to retrieve the status of your report job. When the report is complete, you can retrieve the generated report. The report includes a list of Amazon Web Services services that the resource (user, group, role, or managed policy) can access.<br>Note:<br>Service last accessed data does not use other policy types when determining whether a resource could access a service. These other policy types include resource-based policies, access control lists, Organizations policies, IAM permissions boundaries, and STS assume role policies. It only applies permissions policy logic. For more about the evaluation of policy types, see [Evaluating policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html#policy-eval-basics) in the IAM User Guide.<br>For each service that the resource could access using permissions policies, the operation returns details about the most recent access attempt. If there was no attempt, the service is listed without details about the most recent attempt to access the service. If the operation fails, the `GetServiceLastAccessedDetails` operation returns the reason that it failed.<br>The `GetServiceLastAccessedDetails` operation returns a list of services. This list includes the number of entities that have attempted to access the service and the date and time of the last attempt. It also returns the ARN of the following entity, depending on the resource ARN that you used to generate the report:<br>- User – Returns the user ARN that you used to generate the report<br>- Group – Returns the ARN of the group member (user) that last attempted to access the service<br>- Role – Returns the role ARN that you used to generate the report<br>- Policy – Returns the ARN of the user or role that last used the policy to attempt to access the service<br>By default, the list is sorted by service namespace.<br>If you specified `ACTION_LEVEL` granularity when you generated the report, this operation returns service and action last accessed data. This includes the most recent access attempt for each tracked action within a service. Otherwise, this operation returns only service data.<br>For more information about service and action last accessed data, see [Reducing permissions using service last accessed data](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_access-advisor.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=GetServiceLastAccessedDetails`
- CLI: `aws iam get-service-last-accessed-details`
- boto3: `get_service_last_accessed_details` (client `iam`)
- IAM actions: `iam:GetServiceLastAccessedDetails`

Request (`GetServiceLastAccessedDetailsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 36..36 | The ID of the request generated by the [GenerateServiceLastAccessedDetails](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GenerateServiceLastAccessedDetails.html) operation. The `JobId` returned by `GenerateServiceLastAccessedDetail` must be used by the same role within a session, or by the same user when used to call `GetServiceLastAccessedDetail`. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |

Response (`GetServiceLastAccessedDetailsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobStatus` | [jobStatusType](shapes-1.md#jobstatustype) |  | The status of the job. |
| `JobType` | [AccessAdvisorUsageGranularityType](shapes-1.md#accessadvisorusagegranularitytype) |  | The type of job. Service jobs return information about when each service was last accessed. Action jobs also include information about when tracked actions within the service were last accessed. |
| `JobCreationDate` | timestamp |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the report job was created. |
| `ServicesLastAccessed` | list<[ServiceLastAccessed](shapes-1.md#servicelastaccessed)> |  | A `ServiceLastAccessed` object that contains details about the most recent attempt to access the service. |
| `JobCompletionDate` | timestamp |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the generated report job was completed or failed.<br>This field is null if the job is still in progress, as indicated by a job status value of `IN_PROGRESS`. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |
| `Error` | [ErrorDetails](shapes-1.md#errordetails) |  | An object that contains details about the reason the operation failed. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception)

Example from the model (`smithy.api#examples` of `GetServiceLastAccessedDetails`, lines 10791-10817 of the model file, verbatim): To get details from a previously-generated report

```json
          {
            "title": "To get details from a previously-generated report",
            "documentation": "The following operation gets details about the report with the job ID: examplef-1305-c245-eba4-71fe298bcda7",
            "input": {
              "JobId": "examplef-1305-c245-eba4-71fe298bcda7"
            },
            "output": {
              "JobStatus": "COMPLETED",
              "JobCreationDate": "2018-10-24T19:47:31.466Z",
              "ServicesLastAccessed": [
                {
                  "TotalAuthenticatedEntities": 2,
                  "LastAuthenticated": "2018-10-24T19:11:00Z",
                  "ServiceNamespace": "iam",
                  "LastAuthenticatedEntity": "arn:aws:iam::123456789012:user/AWSExampleUser01",
                  "ServiceName": "AWS Identity and Access Management"
                },
                {
                  "TotalAuthenticatedEntities": 0,
                  "ServiceNamespace": "s3",
                  "ServiceName": "Amazon Simple Storage Service"
                }
              ],
              "JobCompletionDate": "2018-10-24T19:47:35.241Z",
              "IsTruncated": false
            }
          }
```

### `GetServiceLastAccessedDetailsWithEntities`

- After you generate a group or policy report using the `GenerateServiceLastAccessedDetails` operation, you can use the `JobId` parameter in `GetServiceLastAccessedDetailsWithEntities`. This operation retrieves the status of your report job and a list of entities that could have used group or policy permissions to access the specified service.<br>- Group – For a group report, this operation returns a list of users in the group that could have used the group’s policies in an attempt to access the service.<br>- Policy – For a policy report, this operation returns a list of entities (users or roles) that could have used the policy in an attempt to access the service.<br>You can also use this operation for user or role reports to retrieve details about those entities.<br>If the operation fails, the `GetServiceLastAccessedDetailsWithEntities` operation returns the reason that it failed.<br>By default, the list of associated entities is sorted by date, with the most recent access listed first.
- HTTP: `POST /` with `Action=GetServiceLastAccessedDetailsWithEntities`
- CLI: `aws iam get-service-last-accessed-details-with-entities`
- boto3: `get_service_last_accessed_details_with_entities` (client `iam`)
- IAM actions: `iam:GetServiceLastAccessedDetailsWithEntities`

Request (`GetServiceLastAccessedDetailsWithEntitiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 36..36 | The ID of the request generated by the `GenerateServiceLastAccessedDetails` operation. |
| `ServiceNamespace` | string | yes | length 1..64; pattern `^[\w-]*$` | The service namespace for an Amazon Web Services service. Provide the service namespace to learn when the IAM entity last attempted to access the specified service.<br>To learn the service namespace for a service, see [Actions, resources, and condition keys for Amazon Web Services services](https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html) in the IAM User Guide. Choose the name of the service to view details for that service. In the first paragraph, find the service prefix. For example, `(service prefix: a4b)`. For more information about service namespaces, see [Amazon Web Services service namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#genref-aws-service-namespaces) in the Amazon Web Services General Reference. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |

Response (`GetServiceLastAccessedDetailsWithEntitiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobStatus` | [jobStatusType](shapes-1.md#jobstatustype) |  | The status of the job. |
| `JobCreationDate` | timestamp |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the report job was created. |
| `JobCompletionDate` | timestamp |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the generated report job was completed or failed.<br>This field is null if the job is still in progress, as indicated by a job status value of `IN_PROGRESS`. |
| `EntityDetailsList` | list<[EntityDetails](shapes-1.md#entitydetails)> |  | An `EntityDetailsList` object that contains details about when an IAM entity (user or role) used group or policy permissions in an attempt to access the specified Amazon Web Services service. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |
| `Error` | [ErrorDetails](shapes-1.md#errordetails) |  | An object that contains details about the reason the operation failed. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception)

Example from the model (`smithy.api#examples` of `GetServiceLastAccessedDetailsWithEntities`, lines 10928-10962 of the model file, verbatim): To get sntity details from a previously-generated report

```json
          {
            "title": "To get sntity details from a previously-generated report",
            "documentation": "The following operation returns details about the entities that attempted to access the IAM service.",
            "input": {
              "JobId": "examplef-1305-c245-eba4-71fe298bcda7",
              "ServiceNamespace": "iam"
            },
            "output": {
              "JobStatus": "COMPLETED",
              "JobCreationDate": "2018-10-24T19:47:31.466Z",
              "JobCompletionDate": "2018-10-24T19:47:35.241Z",
              "EntityDetailsList": [
                {
                  "EntityInfo": {
                    "Id": "AIDAEX2EXAMPLEB6IGCDC",
                    "Name": "AWSExampleUser01",
                    "Type": "USER",
                    "Path": "/",
                    "Arn": "arn:aws:iam::123456789012:user/AWSExampleUser01"
                  },
                  "LastAuthenticated": "2018-10-24T19:10:00Z"
                },
                {
                  "EntityInfo": {
                    "Id": "AROAEAEXAMPLEIANXSIU4",
                    "Name": "AWSExampleRole01",
                    "Type": "ROLE",
                    "Path": "/",
                    "Arn": "arn:aws:iam::123456789012:role/AWSExampleRole01"
                  }
                }
              ],
              "IsTruncated": false
            }
          }
```

### `GetServiceLinkedRoleDeletionStatus`

- Retrieves the status of your service-linked role deletion. After you use [DeleteServiceLinkedRole](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteServiceLinkedRole.html) to submit a service-linked role for deletion, you can use the `DeletionTaskId` parameter in `GetServiceLinkedRoleDeletionStatus` to check the status of the deletion. If the deletion fails, this operation returns the reason that it failed, if that information is returned by the service.
- HTTP: `POST /` with `Action=GetServiceLinkedRoleDeletionStatus`
- CLI: `aws iam get-service-linked-role-deletion-status`
- boto3: `get_service_linked_role_deletion_status` (client `iam`)
- IAM actions: `iam:GetServiceLinkedRoleDeletionStatus`

Request (`GetServiceLinkedRoleDeletionStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeletionTaskId` | string | yes | length 1..1000 | The deletion task identifier. This identifier is returned by the [DeleteServiceLinkedRole](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteServiceLinkedRole.html) operation in the format `task/aws-service-role/<service-principal-name>/<role-name>/<task-uuid>`. |

Response (`GetServiceLinkedRoleDeletionStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [DeletionTaskStatusType](shapes-1.md#deletiontaskstatustype) |  | The status of the deletion. |
| `Reason` | [DeletionTaskFailureReasonType](shapes-1.md#deletiontaskfailurereasontype) |  | An object that contains details about the reason the deletion failed. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `GetUser`

- Retrieves information about the specified IAM user, including the user's creation date, path, unique ID, and ARN.<br>If you do not specify a user name, IAM determines the user name implicitly based on the Amazon Web Services access key ID used to sign the request to this operation.
- HTTP: `POST /` with `Action=GetUser`
- CLI: `aws iam get-user`
- boto3: `get_user` (client `iam`)
- IAM actions: `iam:GetUser`

Request (`GetUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the user to get information about.<br>This parameter is optional. If it is not included, it defaults to the user making the request. This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |

Response (`GetUserResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `User` | [User](shapes-1.md#user) |  | A structure containing details about the IAM user.<br>Important:<br>Due to a service issue, password last used data does not include password use from May 3, 2018 22:50 PDT to May 23, 2018 14:08 PDT. This affects [last sign-in](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_finding-unused.html) dates shown in the IAM console and password last used dates in the [IAM credential report](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_getting-report.html), and returned by this operation. If users signed in during the affected time, the password last used date that is returned is the date the user last signed in before May 3, 2018. For users that signed in after May 23, 2018 14:08 PDT, the returned password last used date is accurate.<br>You can use password last used information to identify unused credentials for deletion. For example, you might delete users who did not sign in to Amazon Web Services in the last 90 days. In cases like this, we recommend that you adjust your evaluation window to include dates after May 23, 2018. Alternatively, if your users use access keys to access Amazon Web Services programmatically you can refer to access key last used information because it is accurate for all dates. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `GetUser`, lines 11133-11148 of the model file, verbatim): To get information about an IAM user

```json
          {
            "title": "To get information about an IAM user",
            "documentation": "The following command gets information about the IAM user named Bob.",
            "input": {
              "UserName": "Bob"
            },
            "output": {
              "User": {
                "UserName": "Bob",
                "Path": "/",
                "CreateDate": "2012-09-21T23:03:13Z",
                "UserId": "AKIAIOSFODNN7EXAMPLE",
                "Arn": "arn:aws:iam::123456789012:user/Bob"
              }
            }
          }
```

### `GetUserPolicy`

- Retrieves the specified inline policy document that is embedded in the specified IAM user.<br>Note:<br>Policies returned by this operation are URL-encoded compliant with [RFC 3986](https://tools.ietf.org/html/rfc3986). You can use a URL decoding method to convert the policy back to plain JSON text. For example, if you use Java, you can use the `decode` method of the `java.net.URLDecoder` utility class in the Java SDK. Other languages and SDKs provide similar functionality, and some SDKs do this decoding automatically.<br>An IAM user can also have managed policies attached to it. To retrieve a managed policy document that is attached to a user, use [GetPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetPolicy.html) to determine the policy's default version. Then use [GetPolicyVersion](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetPolicyVersion.html) to retrieve the policy document.<br>For more information about policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=GetUserPolicy`
- CLI: `aws iam get-user-policy`
- boto3: `get_user_policy` (client `iam`)
- IAM actions: `iam:GetUserPolicy`

Request (`GetUserPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the user who the policy is associated with.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `PolicyName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the policy document to get.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |

Response (`GetUserPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserName` | string | length 1..128; pattern `^[\w+=,.@-]+$` | The user the policy is associated with. |
| `PolicyName` | string | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the policy. |
| `PolicyDocument` | string | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The policy document.<br>IAM stores policies in JSON format. However, resources that were created using CloudFormation templates can be formatted in YAML. CloudFormation always converts a YAML policy to JSON format before submitting it to IAM. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iam/service/2010-05-08/iam-2010-05-08.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_iam.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `DisableOrganizationsRootCredentialsManagement`: `iam:DisableOrganizationsRootCredentialsManagement` (linked to https://docs.aws.amazon.com/IAM/latest/APIReference/API_DisableOrganizationsRootCredentialsManagement.html) | `DisableOrganizationsRootSessions`: `iam:DisableOrganizationsRootSessions` (linked to https://docs.aws.amazon.com/IAM/latest/APIReference/API_DisableOrganizationsRootSessions.html) | `EnableOrganizationsRootCredentialsManagement`: `iam:EnableOrganizationsRootCredentialsManagement` (linked to https://docs.aws.amazon.com/IAM/latest/APIReference/API_EnableOrganizationsRootCredentialsManagement.html) | `EnableOrganizationsRootSessions`: `iam:EnableOrganizationsRootSessions` (linked to https://docs.aws.amazon.com/IAM/latest/APIReference/API_EnableOrganizationsRootSessions.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/iam/2010-05-08/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `GenerateServiceLastAccessedDetails` says "returned by GenerateServiceLastAccessedDetail must be used"; the operations are `GenerateServiceLastAccessedDetails` and `GetServiceLastAccessedDetails` (plural); the model has no operations `GenerateServiceLastAccessedDetail` or `GetServiceLastAccessedDetail`, and the API Reference page of `GenerateServiceLastAccessedDetails` repeats the model text. The IAM API Reference (GenerateServiceLastAccessedDetails) (https://docs.aws.amazon.com/IAM/latest/APIReference/API_GenerateServiceLastAccessedDetails.html, retrieved 2026-12-02) states "Generates a report that includes details about when an IAM resource (user, group, role, or policy) was last used in an attempt to access AWS services.". The table keeps the model text.
- Corrected from the official docs: the model documentation of `GenerateServiceLastAccessedDetailsResponse.JobId` says "GenerateServiceLastAccessedDetail must be used"; the operations are `GenerateServiceLastAccessedDetails` and `GetServiceLastAccessedDetails` (plural); the model has no operations `GenerateServiceLastAccessedDetail` or `GetServiceLastAccessedDetail`, and the API Reference page of `GenerateServiceLastAccessedDetails` repeats the model text. The IAM API Reference (GenerateServiceLastAccessedDetails) (https://docs.aws.amazon.com/IAM/latest/APIReference/API_GenerateServiceLastAccessedDetails.html, retrieved 2026-12-02) states "Generates a report that includes details about when an IAM resource (user, group, role, or policy) was last used in an attempt to access AWS services.". The table keeps the model text.
- Corrected from the official docs: the model documentation of `GetAccessKeyLastUsedResponse` says "returned as a member of the AccessKeyMetaData structure"; the structure is `AccessKeyMetadata`; the model has no shape `AccessKeyMetaData`, and the linked page https://docs.aws.amazon.com/IAM/latest/APIReference/API_AccessKeyMetaData.html has no Markdown twin (https://docs.aws.amazon.com/IAM/latest/APIReference/API_AccessKeyMetaData.md returned 404, checked 2026-12-02). The IAM API Reference (ListAccessKeys) (https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListAccessKeys.html, retrieved 2026-12-02) states "Type: Array of AccessKeyMetadata objects". The table keeps the model text.
- Source inconsistency: the model documentation of `GetDelegationRequestResponse.PermissionCheckStatus` says "COMPLETED : The permission check process has completed."; the IAM API Reference (GetDelegationRequest, `PermissionCheckStatus`) (https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetDelegationRequest.html, retrieved 2026-12-02) states "Valid Values: `COMPLETE | IN_PROGRESS | FAILED`"; the enum `permissionCheckStatusType` has `COMPLETE`, not `COMPLETED`; the same page also lists `COMPLETED` in the description. The table keeps the model text.
- Corrected from the official docs: the model documentation of `GetServiceLastAccessedDetailsRequest.JobId` says "GenerateServiceLastAccessedDetail must be used"; the operations are `GenerateServiceLastAccessedDetails` and `GetServiceLastAccessedDetails` (plural); the model has no operations `GenerateServiceLastAccessedDetail` or `GetServiceLastAccessedDetail`, and the API Reference page of `GenerateServiceLastAccessedDetails` repeats the model text. The IAM API Reference (GenerateServiceLastAccessedDetails) (https://docs.aws.amazon.com/IAM/latest/APIReference/API_GenerateServiceLastAccessedDetails.html, retrieved 2026-12-02) states "Generates a report that includes details about when an IAM resource (user, group, role, or policy) was last used in an attempt to access AWS services.". The table keeps the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/iam/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.
- Interim update: the sections `EnableOrganizationsRootCredentialsManagement`, `GenerateOrganizationsAccessReport`, `GetAccountPasswordPolicy`, `GetInstanceProfile`, `GetRole` on this page are generated from api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, the Service Authorization Reference retrieved 2026-12-23, botocore 1.45.7 and AWS CLI 2.44.7; the rest of this page is as described by the Source lines above.

## Related

- [README](README.md)
