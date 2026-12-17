---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sso-admin/service/2020-07-20/sso-admin-2020-07-20.json
---

# AWS Single Sign-On Admin operations (sso-admin) (part 2/2)

## Signature / Usage

Operations of `sso-admin` (sdkId `SSO Admin`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ListPermissionSetsProvisionedToAccount`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: SWBExternalService.ListPermissionSetsProvisionedToAccount
```

## Options / Props

### `ListPermissionSetsProvisionedToAccount`

- Lists all the permission sets that are provisioned to a specified Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.ListPermissionSetsProvisionedToAccount`
- CLI: `aws sso-admin list-permission-sets-provisioned-to-account`
- boto3: `list_permission_sets_provisioned_to_account` (client `sso-admin`)
- IAM actions: `sso:GetProfile`, `sso:ListPermissionSetsProvisionedToAccount`, `sso:ListProfiles`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `PermissionSets`

Request (`ListPermissionSetsProvisionedToAccountRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` | The identifier of the Amazon Web Services account from which to list the assignments. |
| `ProvisioningStatus` | [ProvisioningStatus](shapes-1.md#provisioningstatus) | no |  | The status object for the permission set provisioning operation. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to display for the assignment. |
| `NextToken` | string | no | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls. |

Response (`ListPermissionSetsProvisionedToAccountResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls. |
| `PermissionSets` | list<string> |  | Defines the level of access that an Amazon Web Services account has. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRegions`

- Lists all enabled Regions of an IAM Identity Center instance, including those that are being added or removed. This operation returns Regions with ACTIVE, ADDING, or REMOVING status.<br>The following actions are related to `ListRegions`:<br>- [AddRegion](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_AddRegion.html)<br>- [RemoveRegion](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_RemoveRegion.html)<br>- [DescribeRegion](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_DescribeRegion.html)
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.ListRegions`
- CLI: `aws sso-admin list-regions`
- boto3: `list_regions` (client `sso-admin`)
- IAM actions: `sso:ListRegions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Regions`, pageSize `MaxResults`

Request (`ListRegionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The Amazon Resource Name (ARN) of the IAM Identity Center instance. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return in a single call. Default is 100. |
| `NextToken` | string | no | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls. |

Response (`ListRegionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Regions` | list<[RegionMetadata](shapes-1.md#regionmetadata)> |  | The list of Regions enabled in the IAM Identity Center instance, including Regions with ACTIVE, ADDING, or REMOVING status. |
| `NextToken` | string | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | The pagination token to be used in subsequent calls. If the value is null, then there are no more entries. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags that are attached to a specified resource.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.ListTagsForResource`
- CLI: `aws sso-admin list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `sso-admin`)
- IAM actions: `sso:ListTagsForResource`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Tags`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | no | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `ResourceArn` | string | yes | length 10..2048; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::((:instance/(sso)?ins-[a-zA-Z0-9-.]{16})\|(:permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16})\|(\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16})\|(\d{12}:trustedTokenIssuer/(sso)?ins-[a-zA-Z0-9-.]{16}/tti-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}))$` | The ARN of the resource with the tags to be listed. |
| `NextToken` | string | no | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..75 | A set of key-value pairs that are used to manage the resource. |
| `NextToken` | string | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTrustedTokenIssuers`

- Lists all the trusted token issuers configured in an instance of IAM Identity Center.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.ListTrustedTokenIssuers`
- CLI: `aws sso-admin list-trusted-token-issuers`
- boto3: `list_trusted_token_issuers` (client `sso-admin`)
- IAM actions: `sso:ListTrustedTokenIssuers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `TrustedTokenIssuers`

Request (`ListTrustedTokenIssuersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | Specifies the ARN of the instance of IAM Identity Center with the trusted token issuer configurations that you want to list. |
| `MaxResults` | integer | no | range 1..100 | Specifies the total number of results that you want included in each response. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next set of results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |
| `NextToken` | string | no | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |

Response (`ListTrustedTokenIssuersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrustedTokenIssuers` | list<[TrustedTokenIssuerMetadata](shapes-1.md#trustedtokenissuermetadata)> |  | An array list of the trusted token issuer configurations. |
| `NextToken` | string | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ProvisionPermissionSet`

- The process by which a specified permission set is provisioned to the specified target.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.ProvisionPermissionSet`
- CLI: `aws sso-admin provision-permission-set`
- boto3: `provision_permission_set` (client `sso-admin`)
- IAM actions: `sso:ProvisionPermissionSet`

Request (`ProvisionPermissionSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `PermissionSetArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the permission set. |
| `TargetId` | string | no | length 12..12; pattern `^\d{12}$` | TargetID is an Amazon Web Services account identifier, (For example, 123456789012). |
| `TargetType` | [ProvisionTargetType](shapes-1.md#provisiontargettype) | yes |  | The entity type for which the assignment will be created. |

Response (`ProvisionPermissionSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PermissionSetProvisioningStatus` | [PermissionSetProvisioningStatus](shapes-1.md#permissionsetprovisioningstatus) |  | The status object for the permission set provisioning operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutApplicationAccessScope`

- Adds or updates the list of authorized targets for an IAM Identity Center access scope for an application.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.PutApplicationAccessScope`
- CLI: `aws sso-admin put-application-access-scope`
- boto3: `put_application_access_scope` (client `sso-admin`)
- IAM actions: `sso:PutApplicationAccessScope`
- Idempotent

Request (`PutApplicationAccessScopeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | string | yes | pattern `^([A-Za-z0-9_]{1,50})(:[A-Za-z0-9_]{1,50}){0,1}(:[A-Za-z0-9_]{1,50}){0,1}$` | Specifies the name of the access scope to be associated with the specified targets. |
| `AuthorizedTargets` | list<string> | no | length 1..10 | Specifies an array list of ARNs that represent the authorized targets for this access scope. |
| `ApplicationArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | Specifies the ARN of the application with the access scope with the targets to add or update. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutApplicationAssignmentConfiguration`

- Configure how users gain access to an application. If `AssignmentsRequired` is `true` (default value), users don’t have access to the application unless an assignment is created using the [CreateApplicationAssignment API](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_CreateApplicationAssignment.html). If `false`, all users have access to the application. If an assignment is created using [CreateApplicationAssignment](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_CreateApplicationAssignment.html)., the user retains access if `AssignmentsRequired` is set to `true`.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.PutApplicationAssignmentConfiguration`
- CLI: `aws sso-admin put-application-assignment-configuration`
- boto3: `put_application_assignment_configuration` (client `sso-admin`)
- IAM actions: `sso:PutApplicationAssignmentConfiguration`
- Idempotent

Request (`PutApplicationAssignmentConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | Specifies the ARN of the application. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `AssignmentRequired` | boolean | yes | model default `true` | If `AssignmentsRequired` is `true` (default value), users don’t have access to the application unless an assignment is created using the [CreateApplicationAssignment API](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_CreateApplicationAssignment.html). If `false`, all users have access to the application. |

Response (`PutApplicationAssignmentConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutApplicationAuthenticationMethod`

- Adds or updates an authentication method for an application.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.PutApplicationAuthenticationMethod`
- CLI: `aws sso-admin put-application-authentication-method`
- boto3: `put_application_authentication_method` (client `sso-admin`)
- IAM actions: `sso:CreateManagedApplicationInstance`, `sso:PutApplicationAuthenticationMethod`
- Idempotent

Request (`PutApplicationAuthenticationMethodRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | Specifies the ARN of the application with the authentication method to add or update. |
| `AuthenticationMethodType` | [AuthenticationMethodType](shapes-1.md#authenticationmethodtype) | yes |  | Specifies the type of the authentication method that you want to add or update. |
| `AuthenticationMethod` | [AuthenticationMethod](shapes-1.md#authenticationmethod) | yes |  | Specifies a structure that describes the authentication method to add or update. The structure type you provide is determined by the `AuthenticationMethodType` parameter. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutApplicationGrant`

- Creates a configuration for an application to use grants. Conceptually grants are authorization to request actions related to tokens. This configuration will be used when parties are requesting and receiving tokens during the trusted identity propagation process. For more information on the IAM Identity Center supported grant workflows, see [SAML 2.0 and OAuth 2.0](https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps-saml2-oauth2.html).<br>A grant is created between your applications and Identity Center instance which enables an application to use specified mechanisms to obtain tokens. These tokens are used by your applications to gain access to Amazon Web Services resources on behalf of users. The following elements are within these exchanges:<br>- Requester - The application requesting access to Amazon Web Services resources.<br>- Subject - Typically the user that is requesting access to Amazon Web Services resources.<br>- Grant - Conceptually, a grant is authorization to access Amazon Web Services resources. These grants authorize token generation for authenticating access to the requester and for the request to make requests on behalf of the subjects. There are four types of grants:<br>- AuthorizationCode - Allows an application to request authorization through a series of user-agent redirects.<br>- JWT bearer - Authorizes an application to exchange a JSON Web Token that came from an external identity provider. To learn more, see [RFC 6479](https://datatracker.ietf.org/doc/html/rfc6749).<br>- Refresh token - Enables application to request new access tokens to replace expiring or expired access tokens.<br>- Exchange token - A grant that requests tokens from the authorization server by providing a ‘subject’ token with access scope authorizing trusted identity propagation to this application. To learn more, see [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693).<br>- Authorization server - IAM Identity Center requests tokens.<br>User credentials are never shared directly within these exchanges. Instead, applications use grants to request access tokens from IAM Identity Center. For more information, see [RFC 6479](https://datatracker.ietf.org/doc/html/rfc6749).<br>Use cases<br>- Connecting to custom applications.<br>- Configuring an Amazon Web Services service to make calls to another Amazon Web Services services using JWT tokens.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.PutApplicationGrant`
- CLI: `aws sso-admin put-application-grant`
- boto3: `put_application_grant` (client `sso-admin`)
- IAM actions: `sso:CreateManagedApplicationInstance`, `sso:PutApplicationGrant`
- Idempotent

Request (`PutApplicationGrantRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | Specifies the ARN of the application to update. |
| `GrantType` | [GrantType](shapes-1.md#granttype) | yes |  | Specifies the type of grant to update. |
| `Grant` | [Grant](shapes-1.md#grant) | yes |  | Specifies a structure that describes the grant to update. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutApplicationSessionConfiguration`

- Updates the session configuration for an application in IAM Identity Center.<br>The session configuration determines how users can access an application. This includes whether user background sessions are enabled. User background sessions allow users to start a job on a supported Amazon Web Services managed application without having to remain signed in to an active session while the job runs.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.PutApplicationSessionConfiguration`
- CLI: `aws sso-admin put-application-session-configuration`
- boto3: `put_application_session_configuration` (client `sso-admin`)
- IAM actions: `sso:PutApplicationSessionConfiguration`
- Idempotent

Request (`PutApplicationSessionConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | The Amazon Resource Name (ARN) of the application for which to update the session configuration. |
| `UserBackgroundSessionApplicationStatus` | [UserBackgroundSessionApplicationStatus](shapes-1.md#userbackgroundsessionapplicationstatus) | no |  | The status of user background sessions for the application. |

Response (`PutApplicationSessionConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutInlinePolicyToPermissionSet`

- Attaches an inline policy to a permission set.<br>Note:<br>If the permission set is already referenced by one or more account assignments, you will need to call `ProvisionPermissionSet` after this action to apply the corresponding IAM policy updates to all assigned accounts.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.PutInlinePolicyToPermissionSet`
- CLI: `aws sso-admin put-inline-policy-to-permission-set`
- boto3: `put_inline_policy_to_permission_set` (client `sso-admin`)
- IAM actions: `sso:PutInlinePolicyToPermissionSet`, `sso:PutPermissionsPolicy`

Request (`PutInlinePolicyToPermissionSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `PermissionSetArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the permission set. |
| `InlinePolicy` | string | yes | length 1..32768; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The inline policy to attach to a PermissionSet. |

Response (`PutInlinePolicyToPermissionSetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutPermissionsBoundaryToPermissionSet`

- Attaches an Amazon Web Services managed or customer managed policy to the specified PermissionSet as a permissions boundary.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.PutPermissionsBoundaryToPermissionSet`
- CLI: `aws sso-admin put-permissions-boundary-to-permission-set`
- boto3: `put_permissions_boundary_to_permission_set` (client `sso-admin`)
- IAM actions: `sso:PutPermissionsBoundaryToPermissionSet`

Request (`PutPermissionsBoundaryToPermissionSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. |
| `PermissionSetArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the `PermissionSet`. |
| `PermissionsBoundary` | [PermissionsBoundary](shapes-1.md#permissionsboundary) | yes |  | The permissions boundary that you want to attach to a `PermissionSet`. |

Response (`PutPermissionsBoundaryToPermissionSetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `RemoveRegion`

- Removes an additional Region from an IAM Identity Center instance. This operation initiates an asynchronous workflow to clean up IAM Identity Center resources in the specified additional Region. The Region status is set to REMOVING and the Region record is deleted when the workflow completes. The request must be made from the primary Region. The target Region cannot be the primary Region, and no other add or remove Region workflows can be in progress.<br>The following actions are related to `RemoveRegion`:<br>- [AddRegion](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_AddRegion.html)<br>- [DescribeRegion](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_DescribeRegion.html)<br>- [ListRegions](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_ListRegions.html)
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.RemoveRegion`
- CLI: `aws sso-admin remove-region`
- boto3: `remove_region` (client `sso-admin`)
- IAM actions: `sso:RemoveRegion`

Request (`RemoveRegionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The Amazon Resource Name (ARN) of the IAM Identity Center instance. |
| `RegionName` | string | yes | length 1..32; pattern `^([a-z]+-){2,3}\d$` | The name of the Amazon Web Services Region to remove from the IAM Identity Center instance. The Region name must be 1-32 characters long and follow the pattern of Amazon Web Services Region names (for example, us-east-1). The primary Region cannot be removed. |

Response (`RemoveRegionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [RegionStatus](shapes-1.md#regionstatus) |  | The status of the Region after the remove operation. The status is REMOVING when the asynchronous workflow is in progress. The Region record is deleted when the workflow completes. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Associates a set of tags with a specified resource.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.TagResource`
- CLI: `aws sso-admin tag-resource`
- boto3: `tag_resource` (client `sso-admin`)
- IAM actions: `sso:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | no | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `ResourceArn` | string | yes | length 10..2048; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::((:instance/(sso)?ins-[a-zA-Z0-9-.]{16})\|(:permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16})\|(\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16})\|(\d{12}:trustedTokenIssuer/(sso)?ins-[a-zA-Z0-9-.]{16}/tti-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}))$` | The ARN of the resource with the tags to be listed. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..75 | A set of key-value pairs that are used to manage the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Disassociates a set of tags from a specified resource.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.UntagResource`
- CLI: `aws sso-admin untag-resource`
- boto3: `untag_resource` (client `sso-admin`)
- IAM actions: `sso:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | no | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `ResourceArn` | string | yes | length 10..2048; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::((:instance/(sso)?ins-[a-zA-Z0-9-.]{16})\|(:permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16})\|(\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16})\|(\d{12}:trustedTokenIssuer/(sso)?ins-[a-zA-Z0-9-.]{16}/tti-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}))$` | The ARN of the resource with the tags to be listed. |
| `TagKeys` | list<string> | yes | length 1..75 | The keys of tags that are attached to the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateApplication`

- Updates application properties.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.UpdateApplication`
- CLI: `aws sso-admin update-application`
- boto3: `update_application` (client `sso-admin`)
- IAM actions: `sso:PutApplicationAssignmentConfiguration`, `sso:UpdateApplication`, `sso:UpdateApplicationInstanceDisplayData`, `sso:UpdateApplicationInstanceStatus`, `sso:UpdateManagedApplicationInstanceStatus`

Request (`UpdateApplicationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | Specifies the ARN of the application. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `Name` | string | no | length 1..100; pattern `^[\S\s]*$` | Specifies the updated name for the application. |
| `Description` | string | no | length 1..128 | The description of the . |
| `Status` | [ApplicationStatus](shapes-1.md#applicationstatus) | no |  | Specifies whether the application is enabled or disabled. |
| `PortalOptions` | [UpdateApplicationPortalOptions](shapes-1.md#updateapplicationportaloptions) | no |  | A structure that describes the options for the portal associated with an application. |

Response (`UpdateApplicationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateInstance`

- Update the details for the instance of IAM Identity Center that is owned by the Amazon Web Services account.<br>In a single `UpdateInstance` request, you can perform only one of the following operations:<br>- Update the encryption configuration of the instance by specifying `EncryptionConfiguration`.<br>- Enable permission sets for the instance by specifying `PermissionSetsEnabled`.<br>- Update the network configuration of the instance by specifying `NetworkConfiguration`.<br>A request that specifies more than one of `EncryptionConfiguration`, `PermissionSetsEnabled`, and `NetworkConfiguration` returns a `ValidationException`. To perform more than one of these operations, call `UpdateInstance` separately for each. The calls can be made in parallel.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.UpdateInstance`
- CLI: `aws sso-admin update-instance`
- boto3: `update_instance` (client `sso-admin`)
- IAM actions: `sso:UpdateInstance`

Request (`UpdateInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..255; pattern `^[\w+=,.@-]+$` | Updates the instance name. |
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the instance of IAM Identity Center under which the operation will run. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | Specifies the encryption configuration for your IAM Identity Center instance. You can use this to configure customer managed KMS keys or Amazon Web Services owned KMS keys for encrypting your instance data.<br>Note:<br>You can't set more than one of `EncryptionConfiguration`, `PermissionSetsEnabled`, and `NetworkConfiguration` in the same request. To configure more than one of them, make a separate `UpdateInstance` call for each. These calls can be made in parallel. |
| `PermissionSetsEnabled` | boolean | no |  | Enables permission sets for this Identity Center instance. The only accepted value is `true`. After permission sets are enabled, they cannot be disabled. |
| `NetworkConfiguration` | [NetworkConfigurationInfo](shapes-1.md#networkconfigurationinfo) | no |  | Specifies the network access controls for your Identity Center instance. Use this to require that access to your instance and to applications originates from VPC endpoints, and to optionally restrict which VPCs are permitted, allow specific IP address ranges that bypass the VPC endpoint requirement, or exempt specific applications from the controls.<br>If you omit `NetworkConfiguration`, the stored network configuration is preserved. If you specify `NetworkConfiguration`, it replaces the stored network configuration in its entirety. Any list that you omit from the object, or include as an empty list, is cleared. |

Response (`UpdateInstanceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateInstanceAccessControlAttributeConfiguration`

- Updates the IAM Identity Center identity store attributes that you can use with the IAM Identity Center instance for attributes-based access control (ABAC). When using an external identity provider as an identity source, you can pass attributes through the SAML assertion as an alternative to configuring attributes from the IAM Identity Center identity store. If a SAML assertion passes any of these attributes, IAM Identity Center replaces the attribute value with the value from the IAM Identity Center identity store. For more information about ABAC, see Attribute-Based Access Control in the IAM Identity Center User Guide.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.UpdateInstanceAccessControlAttributeConfiguration`
- CLI: `aws sso-admin update-instance-access-control-attribute-configuration`
- boto3: `update_instance_access_control_attribute_configuration` (client `sso-admin`)
- IAM actions: `sso:UpdateInstanceAccessControlAttributeConfiguration`

Request (`UpdateInstanceAccessControlAttributeConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. |
| `InstanceAccessControlAttributeConfiguration` | [InstanceAccessControlAttributeConfiguration](shapes-1.md#instanceaccesscontrolattributeconfiguration) | yes |  | Updates the attributes for your ABAC configuration. |

Response (`UpdateInstanceAccessControlAttributeConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdatePermissionSet`

- Updates an existing permission set.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.UpdatePermissionSet`
- CLI: `aws sso-admin update-permission-set`
- boto3: `update_permission_set` (client `sso-admin`)
- IAM actions: `sso:UpdatePermissionSet`

Request (`UpdatePermissionSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `PermissionSetArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the permission set. |
| `Description` | string | no | length 1..700; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | The description of the PermissionSet. |
| `SessionDuration` | string | no | length 1..100; pattern `^(-?)P(?=\d\|T\d)(?:(\d+)Y)?(?:(\d+)M)?(?:(\d+)([DW]))?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+(?:\.\d+)?)S)?)?$` | The length of time that the application user sessions are valid for in the ISO-8601 standard. |
| `RelayState` | string | no | length 1..240; pattern `^[a-zA-Z0-9&$@#\\\/%?=~\-_'"\|!:,.;*+\[\]\ \(\)\{\}]+$` | Used to redirect users within the application during the federation authentication process. |

Response (`UpdatePermissionSetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateTrustedTokenIssuer`

- Updates the name of the trusted token issuer, or the path of a source attribute or destination attribute for a trusted token issuer configuration.<br>Note:<br>Updating this trusted token issuer configuration might cause users to lose access to any applications that are configured to use the trusted token issuer.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.UpdateTrustedTokenIssuer`
- CLI: `aws sso-admin update-trusted-token-issuer`
- boto3: `update_trusted_token_issuer` (client `sso-admin`)
- IAM actions: `sso:UpdateTrustedTokenIssuer`

Request (`UpdateTrustedTokenIssuerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustedTokenIssuerArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:trustedTokenIssuer/(sso)?ins-[a-zA-Z0-9-.]{16}/tti-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | Specifies the ARN of the trusted token issuer configuration that you want to update. |
| `Name` | string | no | length 1..255; pattern `^[\w+=,.@-]+$` | Specifies the updated name to be applied to the trusted token issuer configuration. |
| `TrustedTokenIssuerConfiguration` | [TrustedTokenIssuerUpdateConfiguration](shapes-1.md#trustedtokenissuerupdateconfiguration) | no |  | Specifies a structure with settings to apply to the specified trusted token issuer. The settings that you can provide are determined by the type of the trusted token issuer that you are updating. |

Response (`UpdateTrustedTokenIssuerResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sso-admin/service/2020-07-20/sso-admin-2020-07-20.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_iam-identity-center.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/sso-admin/2020-07-20/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sso-admin/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
