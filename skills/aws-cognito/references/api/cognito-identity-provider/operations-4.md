---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/cognito-identity-provider/service/2016-04-18/cognito-identity-provider-2016-04-18.json
---

# Amazon Cognito Identity Provider operations (cognito-identity-provider) (part 4/4)

## Signature / Usage

Operations of `cognito-identity-provider` (sdkId `Cognito Identity Provider`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AssociateManagedLoginBranding`

- Assigns an Amazon Cognito managed login branding style to an app client. The app client then displays that style in managed login. You can assign one style to multiple app clients and reuse a single style across your user pool.<br>When the app client currently displays another style, this operation moves it to the requested style in one step, so that managed login is never without a style. The style that the app client left remains in your user pool, even when it has no other app clients. You can assign it to app clients again, or delete it.<br>When the app client already displays the requested style, this operation changes nothing and returns the existing assignment.<br>You can assign a style to a maximum of 100 app clients. For more information about quotas, see [Quotas in Amazon Cognito](https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AssociateManagedLoginBranding`
- CLI: `aws cognito-idp associate-managed-login-branding`
- boto3: `associate_managed_login_branding` (client `cognito-idp`)
- IAM actions: not listed in the Service Authorization Reference

Request (`AssociateManagedLoginBrandingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the branding style and the app client. |
| `ManagedLoginBrandingId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[4][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The ID of the branding style that you want the app client to display. |
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client that you want to display the requested branding style. Must be an app client in the requested user pool. |

Response (`AssociateManagedLoginBrandingResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ManagedLoginBrandingAssociation` | [ManagedLoginBrandingAssociationType](shapes-2.md#managedloginbrandingassociationtype) |  | The details of the assignment between the branding style and the app client. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `AssociateTerms`

- Assigns a set of Amazon Cognito terms documents to an app client. The app client then displays links to those documents in the sign-up page of managed login. You can assign one set of terms documents to multiple app clients and reuse a single set across your user pool.<br>An app client displays one set of terms documents for each `TermsName`, for example one `terms-of-use` document and one `privacy-policy` document. When the app client is already assigned another set with the same `TermsName`, this operation moves it to the requested set in one step. The set that the app client left remains in your user pool, even when it has no other app clients. You can assign it to app clients again, or delete it.<br>When the `TermsName` differs, the app client keeps its existing assignment and gains an additional one.<br>When the app client is already assigned the requested terms documents, this operation changes nothing and returns the existing assignment.<br>You can assign a set of terms documents to a maximum of 100 app clients. For more information about quotas, see [Quotas in Amazon Cognito](https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html).<br>For more information, see [Terms documents](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html#managed-login-terms-documents).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AssociateTerms`
- CLI: `aws cognito-idp associate-terms`
- boto3: `associate_terms` (client `cognito-idp`)
- IAM actions: not listed in the Service Authorization Reference

Request (`AssociateTermsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the terms documents and the app client. |
| `TermsId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[4][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The ID of the terms documents that you want the app client to display. |
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client that you want to display the requested terms documents. Must be an app client in the requested user pool. |

Response (`AssociateTermsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TermsAssociation` | [TermsAssociationType](shapes-2.md#termsassociationtype) |  | The details of the assignment between the terms documents and the app client. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DisassociateManagedLoginBranding`

- Removes the assignment of a managed login branding style from an app client. The app client then displays the default Amazon Cognito style in managed login.<br>The branding style remains in your user pool, even when the requested app client was its last one. You can assign it to app clients again, or delete it with .<br>When the requested app client doesn't display the requested style, this operation changes nothing and succeeds. When the requested style doesn't exist, this operation returns a `ResourceNotFoundException` error.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DisassociateManagedLoginBranding`
- CLI: `aws cognito-idp disassociate-managed-login-branding`
- boto3: `disassociate_managed_login_branding` (client `cognito-idp`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DisassociateManagedLoginBrandingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the branding style and the app client. |
| `ManagedLoginBrandingId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[4][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The ID of the branding style that you want the app client to stop displaying. |
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client that you want to stop displaying the requested branding style. |

Response (`DisassociateManagedLoginBrandingResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DisassociateTerms`

- Removes the assignment of a set of terms documents from an app client. The sign-up page of managed login for the app client stops displaying links to those documents.<br>The terms documents remain in your user pool, even when the requested app client was their last one. You can assign them to app clients again, or delete them with .<br>When the requested app client isn't assigned the requested terms documents, this operation changes nothing and succeeds. When the requested terms documents don't exist, this operation returns a `ResourceNotFoundException` error.<br>For more information, see [Terms documents](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html#managed-login-terms-documents).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DisassociateTerms`
- CLI: `aws cognito-idp disassociate-terms`
- boto3: `disassociate_terms` (client `cognito-idp`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DisassociateTermsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the terms documents and the app client. |
| `TermsId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[4][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The ID of the terms documents that you want the app client to stop displaying. |
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client that you want to stop displaying the requested terms documents. |

Response (`DisassociateTermsResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListManagedLoginBrandingAssociations`

- Returns the app clients that display a managed login branding style. Results are paginated. To retrieve additional results, present the pagination token from the response in a new request with the same parameters.<br>A pagination token is bound to the user pool and the branding style that you requested it with. To list the app clients of another style, start a new request without a pagination token.<br>When the requested style doesn't exist in the requested user pool, this operation returns a `ResourceNotFoundException` error.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ListManagedLoginBrandingAssociations`
- CLI: `aws cognito-idp list-managed-login-branding-associations`
- boto3: `list_managed_login_branding_associations` (client `cognito-idp`)
- IAM actions: not listed in the Service Authorization Reference

Request (`ListManagedLoginBrandingAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the branding style. |
| `ManagedLoginBrandingId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[4][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The ID of the branding style whose app clients you want to list. |
| `MaxResults` | integer | no | range 1..60 | The maximum number of app clients that you want Amazon Cognito to return in the response. When you don't provide a value, Amazon Cognito returns up to 60 app clients. |
| `NextToken` | string | no | length 0..131072 | This API operation returns a limited number of results. The pagination token is an identifier that you can present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of this token, you can paginate through the full list of items. |

Response (`ListManagedLoginBrandingAssociationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ManagedLoginBrandingAssociations` | list<[ManagedLoginBrandingAssociationType](shapes-2.md#managedloginbrandingassociationtype)> | length 0..60 | The assignments between the requested branding style and the app clients that display it. |
| `NextToken` | string | length 0..131072 | The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListManagedLoginBrandings`

- Returns the managed login branding styles in a user pool, with a summary of each. Results are paginated. To retrieve additional results, present the pagination token from the response in a new request with the same parameters.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ListManagedLoginBrandings`
- CLI: `aws cognito-idp list-managed-login-brandings`
- boto3: `list_managed_login_brandings` (client `cognito-idp`)
- IAM actions: not listed in the Service Authorization Reference

Request (`ListManagedLoginBrandingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to list branding styles. |
| `MaxResults` | integer | no | range 1..60 | The maximum number of branding styles that you want Amazon Cognito to return in the response. When you don't provide a value, Amazon Cognito returns up to 60 branding styles. |
| `NextToken` | string | no | length 0..131072 | This API operation returns a limited number of results. The pagination token is an identifier that you can present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of this token, you can paginate through the full list of items. |

Response (`ListManagedLoginBrandingsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ManagedLoginBrandings` | list<[ManagedLoginBrandingsDescriptionType](shapes-2.md#managedloginbrandingsdescriptiontype)> |  | A summary of each branding style in the requested user pool. Includes the unique identifier for later changes to a style. |
| `NextToken` | string | length 0..131072 | The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListTermsAssociations`

- Returns the app clients that display a set of terms documents. Results are paginated. To retrieve additional results, present the pagination token from the response in a new request with the same parameters.<br>A pagination token is bound to the user pool and the terms documents that you requested it with. To list the app clients of another set of terms documents, start a new request without a pagination token.<br>When the requested terms documents don't exist in the requested user pool, this operation returns a `ResourceNotFoundException` error.<br>For more information, see [Terms documents](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html#managed-login-terms-documents).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ListTermsAssociations`
- CLI: `aws cognito-idp list-terms-associations`
- boto3: `list_terms_associations` (client `cognito-idp`)
- IAM actions: not listed in the Service Authorization Reference

Request (`ListTermsAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the terms documents. |
| `TermsId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[4][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The ID of the terms documents whose app clients you want to list. |
| `MaxResults` | integer | no | range 1..60 | The maximum number of app clients that you want Amazon Cognito to return in the response. When you don't provide a value, Amazon Cognito returns up to 60 app clients. |
| `NextToken` | string | no | length 0..131072 | This API operation returns a limited number of results. The pagination token is an identifier that you can present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of this token, you can paginate through the full list of items. |

Response (`ListTermsAssociationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TermsAssociations` | list<[TermsAssociationType](shapes-2.md#termsassociationtype)> | length 0..60 | The assignments between the requested terms documents and the app clients that display them. |
| `NextToken` | string | length 0..131072 | The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `StartUserImportJob`

- Instructs your user pool to start importing users from a CSV file that contains their usernames and attributes. For more information about importing users from a CSV file, see [Importing users from a CSV file](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-using-import-tool.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.StartUserImportJob`
- CLI: `aws cognito-idp start-user-import-job`
- boto3: `start_user_import_job` (client `cognito-idp`)
- IAM actions: `cognito-idp:StartUserImportJob`

Request (`StartUserImportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that you want to start importing users into. |
| `JobId` | string | yes | length 1..55; pattern `^import-[0-9a-zA-Z-]+$` | The ID of a user import job that you previously created. |

Response (`StartUserImportJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserImportJob` | [UserImportJobType](shapes-2.md#userimportjobtype) |  | The details of the user import job. Includes logging destination, status, and the Amazon S3 pre-signed URL for CSV upload. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PreconditionNotMetException`](shapes-2.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `StartWebAuthnRegistration`

- Requests credential creation options from your user pool for the currently signed-in user. Returns information about the user pool, the user profile, and authentication requirements. Users must provide this information in their request to enroll your application with their passkey provider.<br>Authorize this action with a signed-in user's access token. It must include the scope `aws.cognito.signin.user.admin`.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.StartWebAuthnRegistration`
- CLI: `aws cognito-idp start-web-authn-registration`
- boto3: `start_web_authn_registration` (client `cognito-idp`)
- IAM actions: not listed in the Service Authorization Reference

Request (`StartWebAuthnRegistrationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessToken` | string | yes | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for `aws.cognito.signin.user.admin`. |

Response (`StartWebAuthnRegistrationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CredentialCreationOptions` | document |  | The information that a user can provide in their request to register with their passkey provider. |

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`WebAuthnConfigurationMissingException`](shapes-2.md#webauthnconfigurationmissingexception), [`WebAuthnNotEnabledException`](shapes-2.md#webauthnnotenabledexception)

### `StopUserImportJob`

- Instructs your user pool to stop a running job that's importing users from a CSV file that contains their usernames and attributes. For more information about importing users from a CSV file, see [Importing users from a CSV file](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-using-import-tool.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.StopUserImportJob`
- CLI: `aws cognito-idp stop-user-import-job`
- boto3: `stop_user_import_job` (client `cognito-idp`)
- IAM actions: `cognito-idp:StopUserImportJob`

Request (`StopUserImportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that you want to stop. |
| `JobId` | string | yes | length 1..55; pattern `^import-[0-9a-zA-Z-]+$` | The ID of a running user import job. |

Response (`StopUserImportJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserImportJob` | [UserImportJobType](shapes-2.md#userimportjobtype) |  | The details of the user import job. Includes logging destination, status, and the Amazon S3 pre-signed URL for CSV upload. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PreconditionNotMetException`](shapes-2.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `TagResource`

- Assigns a set of tags to an Amazon Cognito user pool. A tag is a label that you can use to categorize and manage user pools in different ways, such as by purpose, owner, environment, or other criteria.<br>Each tag consists of a key and value, both of which you define. A key is a general category for more specific values. For example, if you have two versions of a user pool, one for testing and another for production, you might assign an `Environment` tag key to both user pools. The value of this key might be `Test` for one user pool, and `Production` for the other.<br>Tags are useful for cost tracking and access control. You can activate your tags so that they appear on the Billing and Cost Management console, where you can track the costs associated with your user pools. In an Identity and Access Management policy, you can constrain permissions for user pools based on specific tags or tag values.<br>You can use this action up to 5 times per second, per account. A user pool can have as many as 50 tags.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.TagResource`
- CLI: `aws cognito-idp tag-resource`
- boto3: `tag_resource` (client `cognito-idp`)
- IAM actions: `cognito-idp:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The Amazon Resource Name (ARN) of the user pool to assign the tags to. |
| `Tags` | map<string, string> | yes |  | An array of tag keys and values that you want to assign to the user pool. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UntagResource`

- Given tag IDs that you previously assigned to a user pool, removes them.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.UntagResource`
- CLI: `aws cognito-idp untag-resource`
- boto3: `untag_resource` (client `cognito-idp`)
- IAM actions: `cognito-idp:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The Amazon Resource Name (ARN) of the user pool that the tags are assigned to. |
| `TagKeys` | list<string> | yes |  | An array of tag keys that you want to remove from the user pool. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UpdateAuthEventFeedback`

- Provides the feedback for an authentication event generated by threat protection features. The user's response indicates that you think that the event either was from a valid user or was an unwanted authentication attempt. This feedback improves the risk evaluation decision for the user pool as part of Amazon Cognito threat protection. To activate this setting, your user pool must be on the [Plus tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-plus.html).<br>This operation requires a `FeedbackToken` that Amazon Cognito generates and adds to notification emails when users have potentially suspicious authentication events. Users invoke this operation when they select the link that corresponds to `{one-click-link-valid}` or `{one-click-link-invalid}` in your notification template. Because `FeedbackToken` is a required parameter, you can't make requests to `UpdateAuthEventFeedback` without the contents of the notification email message.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.UpdateAuthEventFeedback`
- CLI: `aws cognito-idp update-auth-event-feedback`
- boto3: `update_auth_event_feedback` (client `cognito-idp`)
- IAM actions: `cognito-idp:UpdateAuthEventFeedback`

Request (`UpdateAuthEventFeedbackRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to update auth event feedback. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |
| `EventId` | string | yes | length 1..50; pattern `^[\w+-]+$` | The ID of the authentication event that you want to submit feedback for. |
| `FeedbackToken` | string | yes | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | The feedback token, an encrypted object generated by Amazon Cognito and passed to your user in the notification email message from the event. |
| `FeedbackValue` | [FeedbackValueType](shapes-1.md#feedbackvaluetype) | yes |  | Your feedback to the authentication event. When you provide a `FeedbackValue` value of `valid`, you tell Amazon Cognito that you trust a user session where Amazon Cognito has evaluated some level of risk. When you provide a `FeedbackValue` value of `invalid`, you tell Amazon Cognito that you don't trust a user session, or you don't believe that Amazon Cognito evaluated a high-enough risk level. |

Response (`UpdateAuthEventFeedbackResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception), [`UserPoolAddOnNotEnabledException`](shapes-2.md#userpooladdonnotenabledexception)

### `UpdateCIMDPolicy`

- Updates the configuration of a Client ID Metadata Document (CIMD) policy.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.UpdateCIMDPolicy`
- CLI: `aws cognito-idp update-cimd-policy`
- boto3: `update_cimd_policy` (client `cognito-idp`)
- IAM actions: `cognito-idp:UpdateCIMDPolicy`

Request (`UpdateCIMDPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the CIMD policy. |
| `CIMDPolicyId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The ID of the CIMD policy that you want to update. |
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client that you want to associate with the CIMD policy. |
| `PolicyName` | string | no | length 1..32; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\p{Z}]+$` | A friendly name for the CIMD policy. If you don't set a value, Amazon Cognito keeps the current name. |
| `CacheDuration` | integer | no | range 86400..31556952 | The length of time, in seconds, that Amazon Cognito caches a client metadata document when the document's `Cache-Control` header doesn't set a `max-age` between one day and one year. When the header sets a `max-age` in that range, Amazon Cognito uses the header value instead. The value must be between 86,400 seconds (one day) and 31,556,952 seconds (one year). If you don't set a value, Amazon Cognito keeps the current cache duration. |
| `URLPatterns` | list<string> | yes | length 1..5 | One to five HTTPS URL patterns. Amazon Cognito accepts a client ID metadata document URL only when it matches one of these patterns. Each pattern can contain at most one `*` wildcard, which must replace a whole domain label or path segment. For example, `https://*.example.com/client.json` or `https://client.example.com/cimd/*`. |

Response (`UpdateCIMDPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CIMDPolicy` | [CIMDPolicyType](shapes-1.md#cimdpolicytype) |  | The updated CIMD policy. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`FeatureUnavailableInTierException`](shapes-1.md#featureunavailableintierexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UpdateClientMetadataURLState`

- Changes the cache state of a client metadata document URL for a Client ID Metadata Document (CIMD) policy. Refresh a URL to make Amazon Cognito retrieve the client metadata document again, or invalidate it to remove the cached document.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.UpdateClientMetadataURLState`
- CLI: `aws cognito-idp update-client-metadata-url-state`
- boto3: `update_client_metadata_url_state` (client `cognito-idp`)
- IAM actions: `cognito-idp:UpdateClientMetadataURLState`

Request (`UpdateClientMetadataURLStateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the CIMD policy. |
| `CIMDPolicyId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The ID of the CIMD policy that the URL belongs to. |
| `URL` | string | yes | length 12..256; pattern `^https://[^\s]+$` | The client metadata document URL whose cache state you want to change. |
| `Action` | [CIMDCacheActionType](shapes-1.md#cimdcacheactiontype) | yes |  | The action to take on the cached client metadata document. Valid values are as follows:<br>- `REFRESH`: Retrieve the document from the URL again.<br>- `INVALIDATE`: Remove the cached document. |

Response (`UpdateClientMetadataURLStateResponse`):

(no members)

Errors: [`CachedCIMDURLDoesNotExistException`](shapes-1.md#cachedcimdurldoesnotexistexception), [`FeatureUnavailableInTierException`](shapes-1.md#featureunavailableintierexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UpdateDeviceStatus`

- Updates the status of a the currently signed-in user's device so that it is marked as remembered or not remembered for the purpose of device authentication. Device authentication is a "remember me" mechanism that silently completes sign-in from trusted devices with a device key instead of a user-provided MFA code. This operation changes the status of a device without deleting it, so you can enable it again later. For more information about device authentication, see [Working with devices](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html).<br>Authorize this action with a signed-in user's access token. It must include the scope `aws.cognito.signin.user.admin`.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.UpdateDeviceStatus`
- CLI: `aws cognito-idp update-device-status`
- boto3: `update_device_status` (client `cognito-idp`)
- IAM actions: `cognito-idp:UpdateDeviceStatus`

Request (`UpdateDeviceStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessToken` | string | yes | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for `aws.cognito.signin.user.admin`. |
| `DeviceKey` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-f-]+$` | The device key of the device you want to update, for example `us-west-2_a1b2c3d4-5678-90ab-cdef-EXAMPLE11111`. |
| `DeviceRememberedStatus` | [DeviceRememberedStatusType](shapes-1.md#devicerememberedstatustype) | no |  | To enable device authentication with the specified device, set to `remembered`.To disable, set to `not_remembered`. |

Response (`UpdateDeviceStatusResponse`):

(no members)

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidUserPoolConfigurationException`](shapes-1.md#invaliduserpoolconfigurationexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `UpdateGroup`

- Given the name of a user pool group, updates any of the properties for precedence, IAM role, or description. For more information about user pool groups, see [Adding groups to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-user-groups.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.UpdateGroup`
- CLI: `aws cognito-idp update-group`
- boto3: `update_group` (client `cognito-idp`)
- IAM actions: `cognito-idp:UpdateGroup`, `iam:PassRole`

Request (`UpdateGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$` | The name of the group that you want to update. |
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the group you want to update. |
| `Description` | string | no | length 0..2048 | A new description of the existing group. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The Amazon Resource Name (ARN) of an IAM role that you want to associate with the group. The role assignment contributes to the `cognito:roles` and `cognito:preferred_role` claims in group members' tokens. |
| `Precedence` | integer | no | range 0.. | A non-negative integer value that specifies the precedence of this group relative to the other groups that a user can belong to in the user pool. Zero is the highest precedence value. Groups with lower `Precedence` values take precedence over groups with higher or null `Precedence` values. If a user belongs to two or more groups, it is the group with the lowest precedence value whose role ARN is given in the user's tokens for the `cognito:roles` and `cognito:preferred_role` claims.<br>Two groups can have the same `Precedence` value. If this happens, neither group takes precedence over the other. If two groups with the same `Precedence` have the same role ARN, that role is used in the `cognito:preferred_role` claim in tokens for users in each group. If the two groups have different role ARNs, the `cognito:preferred_role` claim isn't set in users' tokens.<br>The default `Precedence` value is null. The maximum `Precedence` value is `2^31-1`. |

Response (`UpdateGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Group` | [GroupType](shapes-1.md#grouptype) |  | Contains the updated details of the group, including precedence, IAM role, and description. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UpdateIdentityProvider`

- Modifies the configuration and trust relationship between a third-party identity provider (IdP) and a user pool. Amazon Cognito accepts sign-in with third-party identity providers through managed login and OIDC relying-party libraries. For more information, see [Third-party IdP sign-in](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-identity-federation.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.UpdateIdentityProvider`
- CLI: `aws cognito-idp update-identity-provider`
- boto3: `update_identity_provider` (client `cognito-idp`)
- IAM actions: `cognito-idp:UpdateIdentityProvider`

Request (`UpdateIdentityProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The Id of the user pool where you want to update your IdP. |
| `ProviderName` | string | yes | length 1..32; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\p{Z}]+$` | The name of the IdP that you want to update. You can pass the identity provider name in the `identity_provider` query parameter of requests to the [Authorize endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html) to silently redirect to sign-in with the associated IdP. |
| `ProviderDetails` | map<string, string> | no |  | The scopes, URLs, and identifiers for your external identity provider. The following examples describe the provider detail keys for each IdP type. These values and their schema are subject to change. Social IdP `authorize_scopes` values must match the values listed here.<br>OpenID Connect (OIDC)<br>Amazon Cognito accepts the following elements when it can't discover endpoint URLs from `oidc_issuer`: `attributes_url`, `authorize_url`, `jwks_uri`, `token_url`.<br>Create or update request: `"ProviderDetails": { "attributes_request_method": "GET", "attributes_url": "https://auth.example.com/userInfo", "authorize_scopes": "openid profile email", "authorize_url": "https://auth.example.com/authorize", "client_id": "1example23456789", "client_secret": "provider-app-client-secret", "jwks_uri": "https://auth.example.com/.well-known/jwks.json", "oidc_issuer": "https://auth.example.com", "token_url": "https://example.com/token" }`<br>Describe response: `"ProviderDetails": { "attributes_request_method": "GET", "attributes_url": "https://auth.example.com/userInfo", "attributes_url_add_attributes": "false", "authorize_scopes": "openid profile email", "authorize_url": "https://auth.example.com/authorize", "client_id": "1example23456789", "client_secret": "provider-app-client-secret", "jwks_uri": "https://auth.example.com/.well-known/jwks.json", "oidc_issuer": "https://auth.example.com", "token_url": "https://example.com/token" }`<br>SAML<br>Create or update request with Metadata URL: `"ProviderDetails": { "IDPInit": "true", "IDPSignout": "true", "EncryptedResponses" : "true", "MetadataURL": "https://auth.example.com/sso/saml/metadata", "RequestSigningAlgorithm": "rsa-sha256" }`<br>Create or update request with Metadata file: `"ProviderDetails": { "IDPInit": "true", "IDPSignout": "true", "EncryptedResponses" : "true", "MetadataFile": "[metadata XML]", "RequestSigningAlgorithm": "rsa-sha256" }`<br>The value of `MetadataFile` must be the plaintext metadata document with all quote (") characters escaped by backslashes.<br>Describe response: `"ProviderDetails": { "IDPInit": "true", "IDPSignout": "true", "EncryptedResponses" : "true", "ActiveEncryptionCertificate": "[certificate]", "MetadataURL": "https://auth.example.com/sso/saml/metadata", "RequestSigningAlgorithm": "rsa-sha256", "SLORedirectBindingURI": "https://auth.example.com/slo/saml", "SSORedirectBindingURI": "https://auth.example.com/sso/saml" }`<br>LoginWithAmazon<br>Create or update request: `"ProviderDetails": { "authorize_scopes": "profile postal_code", "client_id": "amzn1.application-oa2-client.1example23456789", "client_secret": "provider-app-client-secret"`<br>Describe response: `"ProviderDetails": { "attributes_url": "https://api.amazon.com/user/profile", "attributes_url_add_attributes": "false", "authorize_scopes": "profile postal_code", "authorize_url": "https://www.amazon.com/ap/oa", "client_id": "amzn1.application-oa2-client.1example23456789", "client_secret": "provider-app-client-secret", "token_request_method": "POST", "token_url": "https://api.amazon.com/auth/o2/token" }`<br>Google<br>Create or update request: `"ProviderDetails": { "authorize_scopes": "email profile openid", "client_id": "1example23456789.apps.googleusercontent.com", "client_secret": "provider-app-client-secret" }`<br>Describe response: `"ProviderDetails": { "attributes_url": "https://people.googleapis.com/v1/people/me?personFields=", "attributes_url_add_attributes": "true", "authorize_scopes": "email profile openid", "authorize_url": "https://accounts.google.com/o/oauth2/v2/auth", "client_id": "1example23456789.apps.googleusercontent.com", "client_secret": "provider-app-client-secret", "oidc_issuer": "https://accounts.google.com", "token_request_method": "POST", "token_url": "https://www.googleapis.com/oauth2/v4/token" }`<br>SignInWithApple<br>Create or update request: `"ProviderDetails": { "authorize_scopes": "email name", "client_id": "com.example.cognito", "private_key": "1EXAMPLE", "key_id": "2EXAMPLE", "team_id": "3EXAMPLE" }`<br>Describe response: `"ProviderDetails": { "attributes_url_add_attributes": "false", "authorize_scopes": "email name", "authorize_url": "https://appleid.apple.com/auth/authorize", "client_id": "com.example.cognito", "key_id": "1EXAMPLE", "oidc_issuer": "https://appleid.apple.com", "team_id": "2EXAMPLE", "token_request_method": "POST", "token_url": "https://appleid.apple.com/auth/token" }`<br>Facebook<br>Create or update request: `"ProviderDetails": { "api_version": "v17.0", "authorize_scopes": "public_profile, email", "client_id": "1example23456789", "client_secret": "provider-app-client-secret" }`<br>Describe response: `"ProviderDetails": { "api_version": "v17.0", "attributes_url": "https://graph.facebook.com/v17.0/me?fields=", "attributes_url_add_attributes": "true", "authorize_scopes": "public_profile, email", "authorize_url": "https://www.facebook.com/v17.0/dialog/oauth", "client_id": "1example23456789", "client_secret": "provider-app-client-secret", "token_request_method": "GET", "token_url": "https://graph.facebook.com/v17.0/oauth/access_token" }` |
| `AttributeMapping` | map<string, string> | no |  | A mapping of IdP attributes to standard and custom user pool attributes. Specify a user pool attribute as the key of the key-value pair, and the IdP attribute claim name as the value. |
| `IdpIdentifiers` | list<string> | no | length 0..50 | An array of IdP identifiers, for example `"IdPIdentifiers": [ "MyIdP", "MyIdP2" ]`. Identifiers are friendly names that you can pass in the `idp_identifier` query parameter of requests to the [Authorize endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html) to silently redirect to sign-in with the associated IdP. Identifiers in a domain format also enable the use of [email-address matching with SAML providers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managing-saml-idp-naming.html). |
| `AcrMapping` | map<string, string> | no | length 0..4 | A mapping between the authentication context class reference (ACR) levels of your user pool and the ACR values of the external OpenID Connect (OIDC) identity provider (IdP). This mapping has the same behavior as it does when you create an identity provider. Only OIDC IdPs support ACR mapping.<br>Setting `AcrMapping` is available in all feature plans. It isn't restricted to the Essentials or Plus feature plan. |

Response (`UpdateIdentityProviderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityProvider` | [IdentityProviderType](shapes-1.md#identityprovidertype) |  | The identity provider details. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnsupportedIdentityProviderException`](shapes-2.md#unsupportedidentityproviderexception)

### `UpdateManagedLoginBranding`

- Configures the branding settings for a user pool style. This operation is the programmatic option for the configuration of a style in the branding editor.<br>Provides values for UI customization in a `Settings` JSON object and image files in an `Assets` array.<br>This operation has a 2-megabyte request-size limit and include the CSS settings and image assets for your app client. Your branding settings might exceed 2MB in size. Amazon Cognito doesn't require that you pass all parameters in one request and preserves existing style settings that you don't specify. If your request is larger than 2MB, separate it into multiple requests, each with a size smaller than the limit.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.UpdateManagedLoginBranding`
- CLI: `aws cognito-idp update-managed-login-branding`
- boto3: `update_managed_login_branding` (client `cognito-idp`)
- IAM actions: `cognito-idp:UpdateManagedLoginBranding`

Request (`UpdateManagedLoginBrandingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | no | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the managed login branding style that you want to update. |
| `ManagedLoginBrandingId` | string | no | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[4][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The ID of the managed login branding style that you want to update. |
| `ManagedLoginBrandingName` | string | no | length 1..128; pattern `^[\w\s+=,.@-]+$` | The new friendly name that you want to apply to the requested branding style. Amazon Cognito returns this name in responses and displays it in the branding editor. |
| `UseCognitoProvidedValues` | boolean | no | model default `false` | When `true`, applies the default branding style options. This option reverts to default style options that are managed by Amazon Cognito. You can modify them later in the branding editor.<br>When you specify `true` for this option, you must also omit values for `Settings` and `Assets` in the request. |
| `Settings` | document | no |  | A JSON file, encoded as a `Document` type, with the the settings that you want to apply to your style.<br>The following components are not currently implemented and reserved for future use:<br>- `signUp`<br>- `instructions`<br>- `sessionTimerDisplay`<br>- `languageSelector` (for localization, see [Managed login localization)](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html#managed-login-localization) |
| `Assets` | list<[AssetType](shapes-1.md#assettype)> | no | length 0..40 | An array of image files that you want to apply to roles like backgrounds, logos, and icons. Each object must also indicate whether it is for dark mode, light mode, or browser-adaptive mode. |

Response (`UpdateManagedLoginBrandingResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ManagedLoginBranding` | [ManagedLoginBrandingType](shapes-1.md#managedloginbrandingtype) |  | The details of the branding style that you updated. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UpdateProvisionedLimit`

- Sets the provisioned limit for a specific API category. The value must be between the default limit and your account-level maximum limit in Service Quotas.<br>If you use managed login user pools, submit an Amazon Web Services Support case and receive Amazon Cognito approval before you adjust the `UserAuthentication` or `UserFederation` categories. Without approval, adjustments succeed but don't apply to managed login.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.UpdateProvisionedLimit`
- CLI: `aws cognito-idp update-provisioned-limit`
- boto3: `update_provisioned_limit` (client `cognito-idp`)
- IAM actions: `cognito-idp:UpdateProvisionedLimit`

Request (`UpdateProvisionedLimitRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LimitDefinition` | [LimitDefinitionType](shapes-1.md#limitdefinitiontype) | yes |  | The limit to update. Specify the limit class and the attributes that identify the limit. |
| `RequestedLimitValue` | integer | yes | model default `0` | The provisioned rate to set, in requests per second (RPS). |

Response (`UpdateProvisionedLimitResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Limit` | [LimitType](shapes-1.md#limittype) |  | The updated provisioned and default limit values. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `UpdateProvisionedLimit`, lines 22815-22839 of the model file, verbatim): Example update a provisioned limit

```json
          {
            "title": "Example update a provisioned limit",
            "documentation": "The following example sets the provisioned limit for the UserAuthentication API category to 300 RPS.",
            "input": {
              "LimitDefinition": {
                "LimitClass": "API_CATEGORY",
                "Attributes": {
                  "Category": "UserAuthentication"
                }
              },
              "RequestedLimitValue": 300
            },
            "output": {
              "Limit": {
                "LimitDefinition": {
                  "LimitClass": "API_CATEGORY",
                  "Attributes": {
                    "Category": "UserAuthentication"
                  }
                },
                "ProvisionedLimitValue": 300,
                "FreeLimitValue": 120
              }
            }
          }
```

### `UpdateResourceServer`

- Updates the name and scopes of a resource server. All other fields are read-only. For more information about resource servers, see [Access control with resource servers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html).<br>Important:<br>If you don't provide a value for an attribute, it is set to the default value.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.UpdateResourceServer`
- CLI: `aws cognito-idp update-resource-server`
- boto3: `update_resource_server` (client `cognito-idp`)
- IAM actions: `cognito-idp:UpdateResourceServer`

Request (`UpdateResourceServerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the resource server that you want to update. |
| `Identifier` | string | yes | length 1..256; pattern `^[\x21\x23-\x5B\x5D-\x7E]+$` | A unique resource server identifier for the resource server. The identifier can be an API friendly name like `solar-system-data`. You can also set an API URL like `https://solar-system-data-api.example.com` as your identifier.<br>Amazon Cognito represents scopes in the access token in the format `$resource-server-identifier/$scope`. Longer scope-identifier strings increase the size of your access tokens. |
| `Name` | string | yes | length 1..256; pattern `^[\w\s+=,.@-]+$` | The updated name of the resource server. |
| `Scopes` | list<[ResourceServerScopeType](shapes-2.md#resourceserverscopetype)> | no | length 0..100 | An array of updated custom scope names and descriptions that you want to associate with your resource server. |

Response (`UpdateResourceServerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceServer` | [ResourceServerType](shapes-2.md#resourceservertype) |  | The updated details of the requested resource server. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UpdateTerms`

- Modifies existing terms documents for the requested app client. When Terms and conditions and Privacy policy documents are configured, the app client displays links to them in the sign-up page of managed login for the app client.<br>You can provide URLs for terms documents in the languages that are supported by [managed login localization](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html#managed-login-localization). Amazon Cognito directs users to the terms documents for their current language, with fallback to `default` if no document exists for the language.<br>Each request accepts one type of terms document and a map of language-to-link for that document type. You must provide both types of terms documents in at least one language before Amazon Cognito displays your terms documents. Supply each type in separate requests.<br>For more information, see [Terms documents](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html#managed-login-terms-documents).<br>Note:<br>You can't rename terms documents that more than one app client displays. To give an app client terms documents with a different name, assign it another set of documents with . To change where the current documents point, update `Links`.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.UpdateTerms`
- CLI: `aws cognito-idp update-terms`
- boto3: `update_terms` (client `cognito-idp`)
- IAM actions: `cognito-idp:UpdateTerms`

Request (`UpdateTermsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TermsId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[4][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The ID of the terms document that you want to update. |
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the terms that you want to update. |
| `TermsName` | string | no | pattern `^(terms-of-use\|privacy-policy)$` | The new name that you want to apply to the requested terms documents. You can't rename terms documents that more than one app client displays. |
| `TermsSource` | [TermsSourceType](shapes-2.md#termssourcetype) | no |  | This parameter is reserved for future use and currently accepts only one value. |
| `Enforcement` | [TermsEnforcementType](shapes-2.md#termsenforcementtype) | no |  | This parameter is reserved for future use and currently accepts only one value. |
| `Links` | map<string, string> | no | length 1..13 | A map of URLs to languages. For each localized language that will view the requested `TermsName`, assign a URL. A selection of `cognito:default` displays for all languages that don't have a language-specific URL.<br>For example, `"cognito:default": "https://terms.example.com", "cognito:spanish": "https://terms.example.com/es"`. |

Response (`UpdateTermsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Terms` | [TermsType](shapes-2.md#termstype) |  | A summary of the updates to your terms documents. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TermsExistsException`](shapes-2.md#termsexistsexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UpdateUserAttributes`

- Updates the currently signed-in user's attributes. To delete an attribute from the user, submit the attribute in your API request with a blank value.<br>For custom attributes, you must add a `custom:` prefix to the attribute name, for example `custom:department`.<br>Authorize this action with a signed-in user's access token. It must include the scope `aws.cognito.signin.user.admin`.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).<br>Note:<br>This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with [Amazon Pinpoint](https://console.aws.amazon.com/pinpoint/home/). Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in.<br>If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In [sandbox mode](https://docs.aws.amazon.com/sns/latest/dg/sns-sms-sandbox.html) , you can send messages only to verified phone numbers. After you test your app while in the sandbox environment, you can move out of the sandbox and into production. For more information, see [SMS message settings for Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-sms-settings.html) in the Amazon Cognito Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.UpdateUserAttributes`
- CLI: `aws cognito-idp update-user-attributes`
- boto3: `update_user_attributes` (client `cognito-idp`)
- IAM actions: `cognito-idp:UpdateUserAttributes`

Request (`UpdateUserAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserAttributes` | list<[AttributeType](shapes-1.md#attributetype)> | yes |  | An array of name-value pairs representing user attributes.<br>For custom attributes, you must add a `custom:` prefix to the attribute name.<br>If you have set an attribute to require verification before Amazon Cognito updates its value, this request doesn’t immediately update the value of that attribute. After your user receives and responds to a verification message to verify the new value, Amazon Cognito updates the attribute value. Your user can sign in and receive messages with the original attribute value until they verify the new value. |
| `AccessToken` | string | yes | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for `aws.cognito.signin.user.admin`. |
| `ClientMetadata` | map<string, string> | no |  | A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers. You create custom workflows by assigning Lambda functions to user pool triggers.<br>When Amazon Cognito invokes any of these functions, it passes a JSON payload, which the function receives as input. This payload contains a `clientMetadata` attribute that provides the data that you assigned to the ClientMetadata parameter in your request. In your function code, you can process the `clientMetadata` value to enhance your workflow for your specific needs.<br>To review the Lambda trigger types that Amazon Cognito invokes at runtime with API requests, see [Connecting API actions to Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html#lambda-triggers-by-event) in the Amazon Cognito Developer Guide.<br>Note:<br>When you use the `ClientMetadata` parameter, note that Amazon Cognito won't do the following:<br>- Store the `ClientMetadata` value. This data is available only to Lambda triggers that are assigned to a user pool to support custom workflows. If your user pool configuration doesn't include triggers, the `ClientMetadata` parameter serves no purpose.<br>- Validate the `ClientMetadata` value.<br>- Encrypt the `ClientMetadata` value. Don't send sensitive information in this parameter. |

Response (`UpdateUserAttributesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CodeDeliveryDetailsList` | list<[CodeDeliveryDetailsType](shapes-1.md#codedeliverydetailstype)> |  | When the attribute-update request includes an email address or phone number attribute, Amazon Cognito sends a message to users with a code that confirms ownership of the new value that they entered. The `CodeDeliveryDetails` object is information about the delivery destination for that link or code. This behavior happens in user pools configured to automatically verify changes to those attributes. For more information, see [Verifying when users change their email or phone number](https://docs.aws.amazon.com/cognito/latest/developerguide/signing-up-users-in-your-app.html#verifying-when-users-change-their-email-or-phone-number). |

Errors: [`AliasExistsException`](shapes-1.md#aliasexistsexception), [`CodeDeliveryFailureException`](shapes-1.md#codedeliveryfailureexception), [`CodeMismatchException`](shapes-1.md#codemismatchexception), [`ExpiredCodeException`](shapes-1.md#expiredcodeexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidEmailRoleAccessPolicyException`](shapes-1.md#invalidemailroleaccesspolicyexception), [`InvalidLambdaResponseException`](shapes-1.md#invalidlambdaresponseexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidSmsRoleAccessPolicyException`](shapes-1.md#invalidsmsroleaccesspolicyexception), [`InvalidSmsRoleTrustRelationshipException`](shapes-1.md#invalidsmsroletrustrelationshipexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnexpectedLambdaException`](shapes-2.md#unexpectedlambdaexception), [`UserLambdaValidationException`](shapes-2.md#userlambdavalidationexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `UpdateUserPool`

- Updates the configuration of a user pool. To avoid setting parameters to Amazon Cognito defaults, construct this API request to pass the existing configuration of your user pool, modified to include the changes that you want to make.<br>Important:<br>If you don't provide a value for an attribute, Amazon Cognito sets it to its default value.<br>In secondary regions for user pools with multi-region replication, regional configurations for email, SMS, Lambda functions, and tags can be updated. Both global and regional settings must be provided as inputs, with global settings required to match existing values to maintain consistency across replicas.<br>Note:<br>This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with [Amazon Pinpoint](https://console.aws.amazon.com/pinpoint/home/). Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in.<br>If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In [sandbox mode](https://docs.aws.amazon.com/sns/latest/dg/sns-sms-sandbox.html) , you can send messages only to verified phone numbers. After you test your app while in the sandbox environment, you can move out of the sandbox and into production. For more information, see [SMS message settings for Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-sms-settings.html) in the Amazon Cognito Developer Guide.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.UpdateUserPool`
- CLI: `aws cognito-idp update-user-pool`
- boto3: `update_user_pool` (client `cognito-idp`)
- IAM actions: `cognito-idp:TagResource`, `cognito-idp:UntagResource`, `cognito-idp:UpdateUserPool`, `iam:PassRole`

Request (`UpdateUserPoolRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool you want to update. |
| `Policies` | [UserPoolPolicyType](shapes-2.md#userpoolpolicytype) | no |  | The password policy and sign-in policy in the user pool. The password policy sets options like password complexity requirements and password history. The sign-in policy sets the options available to applications in [choice-based authentication](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flows-selection-sdk.html#authentication-flows-selection-choice). |
| `DeletionProtection` | [DeletionProtectionType](shapes-1.md#deletionprotectiontype) | no |  | When active, `DeletionProtection` prevents accidental deletion of your user pool. Before you can delete a user pool that you have protected against deletion, you must deactivate this feature.<br>When you try to delete a protected user pool in a `DeleteUserPool` API request, Amazon Cognito returns an `InvalidParameterException` error. To delete a protected user pool, send a new `DeleteUserPool` request after you deactivate deletion protection in an `UpdateUserPool` API request. |
| `LambdaConfig` | [LambdaConfigType](shapes-1.md#lambdaconfigtype) | no |  | A collection of user pool Lambda triggers. Amazon Cognito invokes triggers at several possible stages of authentication operations. Triggers can modify the outcome of the operations that invoked them. |
| `AutoVerifiedAttributes` | list<[VerifiedAttributeType](shapes-2.md#verifiedattributetype)> | no |  | The attributes that you want your user pool to automatically verify. Possible values: email, phone_number. For more information see [Verifying contact information at sign-up](https://docs.aws.amazon.com/cognito/latest/developerguide/signing-up-users-in-your-app.html#allowing-users-to-sign-up-and-confirm-themselves). |
| `SmsVerificationMessage` | string | no | length 6..140; pattern `\{####\}` | This parameter is no longer used. |
| `EmailVerificationMessage` | string | no | length 6..20000; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\s*]*\{####\}[\p{L}\p{M}\p{S}\p{N}\p{P}\s*]*$` | This parameter is no longer used. |
| `EmailVerificationSubject` | string | no | length 1..140; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\s]+$` | This parameter is no longer used. |
| `VerificationMessageTemplate` | [VerificationMessageTemplateType](shapes-2.md#verificationmessagetemplatetype) | no |  | The template for the verification message that your user pool delivers to users who set an email address or phone number attribute.<br>Set the email message type that corresponds to your `DefaultEmailOption` selection. For `CONFIRM_WITH_LINK`, specify an `EmailMessageByLink` and leave `EmailMessage` blank. For `CONFIRM_WITH_CODE`, specify an `EmailMessage` and leave `EmailMessageByLink` blank. When you supply both parameters with either choice, Amazon Cognito returns an error. |
| `SmsAuthenticationMessage` | string | no | length 6..140; pattern `\{####\}` | The contents of the SMS message that your user pool sends to users in SMS authentication. |
| `UserAttributeUpdateSettings` | [UserAttributeUpdateSettingsType](shapes-2.md#userattributeupdatesettingstype) | no |  | The settings for updates to user attributes. These settings include the property `AttributesRequireVerificationBeforeUpdate`, a user-pool setting that tells Amazon Cognito how to handle changes to the value of your users' email address and phone number attributes. For more information, see [Verifying updates to email addresses and phone numbers](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-email-phone-verification.html#user-pool-settings-verifications-verify-attribute-updates). |
| `MfaConfiguration` | [UserPoolMfaType](shapes-2.md#userpoolmfatype) | no |  | Sets multi-factor authentication (MFA) to be on, off, or optional. When `ON`, all users must set up MFA before they can sign in. When `OPTIONAL`, your application must make a client-side determination of whether a user wants to register an MFA device. For user pools with adaptive authentication with threat protection, choose `OPTIONAL`.<br>When `MfaConfiguration` is `OPTIONAL`, managed login doesn't automatically prompt users to set up MFA. Amazon Cognito generates MFA prompts in API responses and in managed login for users who have chosen and configured a preferred MFA factor. |
| `DeviceConfiguration` | [DeviceConfigurationType](shapes-1.md#deviceconfigurationtype) | no |  | The device-remembering configuration for a user pool. Device remembering or device tracking is a "Remember me on this device" option for user pools that perform authentication with the device key of a trusted device in the back end, instead of a user-provided MFA code. For more information about device authentication, see [Working with user devices in your user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html). A null value indicates that you have deactivated device remembering in your user pool.<br>Note:<br>When you provide a value for any `DeviceConfiguration` field, you activate the Amazon Cognito device-remembering feature. For more information, see [Working with devices](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html). |
| `EmailConfiguration` | [EmailConfigurationType](shapes-1.md#emailconfigurationtype) | no |  | The email configuration of your user pool. The email configuration type sets your preferred sending method, Amazon Web Services Region, and sender for email invitation and verification messages from your user pool. |
| `SmsConfiguration` | [SmsConfigurationType](shapes-2.md#smsconfigurationtype) | no |  | The SMS configuration with the settings for your Amazon Cognito user pool to send SMS message with Amazon Simple Notification Service. To send SMS messages with Amazon SNS in the Amazon Web Services Region that you want, the Amazon Cognito user pool uses an Identity and Access Management (IAM) role in your Amazon Web Services account. For more information see [SMS message settings](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-sms-settings.html). |
| `UserPoolTags` | map<string, string> | no |  | The tag keys and values to assign to the user pool. A tag is a label that you can use to categorize and manage user pools in different ways, such as by purpose, owner, environment, or other criteria. |
| `AdminCreateUserConfig` | [AdminCreateUserConfigType](shapes-1.md#admincreateuserconfigtype) | no |  | The configuration for administrative creation of users. Includes the template for the invitation message for new users, the duration of temporary passwords, and permitting self-service sign-up. |
| `UserPoolAddOns` | [UserPoolAddOnsType](shapes-2.md#userpooladdonstype) | no |  | Contains settings for activation of threat protection, including the operating mode and additional authentication types. To log user security information but take no action, set to `AUDIT`. To configure automatic security responses to potentially unwanted traffic to your user pool, set to `ENFORCED`.<br>For more information, see [Adding advanced security to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-advanced-security.html). To activate this setting, your user pool must be on the [Plus tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-plus.html). |
| `DcrConfiguration` | [DcrConfigurationType](shapes-1.md#dcrconfigurationtype) | no |  | The dynamic client registration configuration for the user pool. With dynamic client registration, applications can register their own app clients at runtime through the registration endpoint of your user pool domain. To activate this setting, your user pool must be in the [Essentials tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-essentials.html) or higher.<br>If you omit this parameter, Amazon Cognito keeps the existing configuration. If you include it, Amazon Cognito replaces the existing configuration with the one that you provide. Members that you omit revert to their default values, and an omitted `EnableStatus` turns dynamic client registration on.<br>To change the feature plan of the user pool to Lite, you must also set `EnableStatus` to `Disabled`. |
| `AccountRecoverySetting` | [AccountRecoverySettingType](shapes-1.md#accountrecoverysettingtype) | no |  | The available verified method a user can use to recover their password when they call `ForgotPassword`. You can use this setting to define a preferred method when a user has more than one method available. With this setting, SMS doesn't qualify for a valid password recovery mechanism if the user also has SMS multi-factor authentication (MFA) activated. In the absence of this setting, Amazon Cognito uses the legacy behavior to determine the recovery method where SMS is preferred through email. |
| `PoolName` | string | no | length 1..128; pattern `^[\w\s+=,.@-]+$` | The updated name of your user pool. |
| `UserPoolTier` | [UserPoolTierType](shapes-2.md#userpooltiertype) | no |  | The user pool [feature plan](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html), or tier. This parameter determines the eligibility of the user pool for features like managed login, access-token customization, and threat protection. Defaults to `ESSENTIALS`. |
| `KeyConfiguration` | [KeyConfigurationType](shapes-1.md#keyconfigurationtype) | no |  | The key configuration for the user pool. In secondary regions, this parameter must match the existing configuration and cannot be modified. |
| `IssuerConfiguration` | [IssuerConfigurationType](shapes-1.md#issuerconfigurationtype) | no |  | The issuer configuration for the user pool. In secondary regions, this parameter must match the existing configuration and cannot be modified. |
| `AcrConfiguration` | map<string, [AcrLevelConfigType](shapes-1.md#acrlevelconfigtype)> | no | length 0..4 | The custom names for the authentication context class reference (ACR) levels in your user pool. This configuration has the same behavior as it does when you create a user pool: you customize only the URI name that Amazon Cognito reports for each of the four fixed ACR levels, and any level that you don't specify keeps its default name. Each name must be unique across all four levels, including default names.<br>Configuring custom ACR level names requires the Essentials or Plus feature plan. To activate this setting, your user pool must be in the [Essentials tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-essentials.html) or higher. |

Response (`UpdateUserPoolResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`FeatureUnavailableInTierException`](shapes-1.md#featureunavailableintierexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidEmailRoleAccessPolicyException`](shapes-1.md#invalidemailroleaccesspolicyexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidSmsRoleAccessPolicyException`](shapes-1.md#invalidsmsroleaccesspolicyexception), [`InvalidSmsRoleTrustRelationshipException`](shapes-1.md#invalidsmsroletrustrelationshipexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TierChangeNotAllowedException`](shapes-2.md#tierchangenotallowedexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserImportInProgressException`](shapes-2.md#userimportinprogressexception), [`UserPoolTaggingException`](shapes-2.md#userpooltaggingexception)

### `UpdateUserPoolClient`

- Given a user pool app client ID, updates the configuration. To avoid setting parameters to Amazon Cognito defaults, construct this API request to pass the existing configuration of your app client, modified to include the changes that you want to make.<br>Important:<br>If you don't provide a value for an attribute, Amazon Cognito sets it to its default value.<br>Unlike app clients created in the console, Amazon Cognito doesn't automatically assign a branding style to app clients that you configure with this API operation. Managed login and classic hosted UI pages aren't available for your client until after you apply a branding style.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.UpdateUserPoolClient`
- CLI: `aws cognito-idp update-user-pool-client`
- boto3: `update_user_pool_client` (client `cognito-idp`)
- IAM actions: `cognito-idp:UpdateUserPoolClient`, `iam:PassRole`

Request (`UpdateUserPoolClientRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to update the app client. |
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client that you want to update. |
| `ClientName` | string | no | length 1..128; pattern `^[\w\s+=,.@-]+$` | A friendly name for the app client. |
| `RefreshTokenValidity` | integer | no | range 0..315360000; model default `0` | The refresh token time limit. After this limit expires, your user can't use their refresh token. To specify the time unit for `RefreshTokenValidity` as `seconds`, `minutes`, `hours`, or `days`, set a `TokenValidityUnits` value in your API request.<br>For example, when you set `RefreshTokenValidity` as `10` and `TokenValidityUnits` as `days`, your user can refresh their session and retrieve new access and ID tokens for 10 days.<br>The default time unit for `RefreshTokenValidity` in an API request is days. You can't set `RefreshTokenValidity` to 0. If you do, Amazon Cognito overrides the value with the default value of 30 days. Valid range is displayed below in seconds.<br>If you don't specify otherwise in the configuration of your app client, your refresh tokens are valid for 30 days. |
| `AccessTokenValidity` | integer | no | range 1..86400 | The access token time limit. After this limit expires, your user can't use their access token. To specify the time unit for `AccessTokenValidity` as `seconds`, `minutes`, `hours`, or `days`, set a `TokenValidityUnits` value in your API request.<br>For example, when you set `AccessTokenValidity` to `10` and `TokenValidityUnits` to `hours`, your user can authorize access with their access token for 10 hours.<br>The default time unit for `AccessTokenValidity` in an API request is hours. Valid range is displayed below in seconds.<br>If you don't specify otherwise in the configuration of your app client, your access tokens are valid for one hour. |
| `IdTokenValidity` | integer | no | range 1..86400 | The ID token time limit. After this limit expires, your user can't use their ID token. To specify the time unit for `IdTokenValidity` as `seconds`, `minutes`, `hours`, or `days`, set a `TokenValidityUnits` value in your API request.<br>For example, when you set `IdTokenValidity` as `10` and `TokenValidityUnits` as `hours`, your user can authenticate their session with their ID token for 10 hours.<br>The default time unit for `IdTokenValidity` in an API request is hours. Valid range is displayed below in seconds.<br>If you don't specify otherwise in the configuration of your app client, your ID tokens are valid for one hour. |
| `TokenValidityUnits` | [TokenValidityUnitsType](shapes-2.md#tokenvalidityunitstype) | no |  | The units that validity times are represented in. The default unit for refresh tokens is days, and the default for ID and access tokens are hours. |
| `ReadAttributes` | list<string> | no |  | The list of user attributes that you want your app client to have read access to. After your user authenticates in your app, their access token authorizes them to read their own attribute value for any attribute in this list.<br>When you don't specify the `ReadAttributes` for your app client, your app can read the values of `email_verified`, `phone_number_verified`, and the standard attributes of your user pool. When your user pool app client has read access to these default attributes, `ReadAttributes` doesn't return any information. Amazon Cognito only populates `ReadAttributes` in the API response if you have specified your own custom set of read attributes. |
| `WriteAttributes` | list<string> | no |  | The list of user attributes that you want your app client to have write access to. After your user authenticates in your app, their access token authorizes them to set or modify their own attribute value for any attribute in this list.<br>When you don't specify the `WriteAttributes` for your app client, your app can write the values of all standard and custom attributes of your user pool. When your user pool has write access to these default attributes, `WriteAttributes` doesn't return any information. Amazon Cognito only populates `WriteAttributes` in the API response if you have specified your own custom set of write attributes.<br>User attributes are shared by all app clients in a user pool. A value that a user writes through one app client appears in the tokens that every app client issues for that user. If you use an attribute for authorization decisions, for example as a principal tag in an identity pool, remove that attribute from the `WriteAttributes` of every app client in your user pool. For more information, see [Using attributes for access control](https://docs.aws.amazon.com/cognito/latest/developerguide/attributes-for-access-control.html).<br>If your app client allows users to sign in through an IdP, this array must include all attributes that you have mapped to IdP attributes. Amazon Cognito updates mapped attributes when users sign in to your application through an IdP. If your app client does not have write access to a mapped attribute, Amazon Cognito throws an error when it tries to update the attribute. For more information, see [Specifying IdP Attribute Mappings for Your user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-specifying-attribute-mapping.html). |
| `ExplicitAuthFlows` | list<[ExplicitAuthFlowsType](shapes-1.md#explicitauthflowstype)> | no |  | The [authentication flows](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-authentication-flow-methods.html) that you want your user pool client to support. For each app client in your user pool, you can sign in your users with any combination of one or more flows, including with a user name and Secure Remote Password (SRP), a user name and password, or a custom authentication process that you define with Lambda functions.<br>Note:<br>If you don't specify a value for `ExplicitAuthFlows`, your app client supports `ALLOW_REFRESH_TOKEN_AUTH`, `ALLOW_USER_SRP_AUTH`, and `ALLOW_CUSTOM_AUTH`.<br>The values for authentication flow options include the following.<br>- `ALLOW_USER_AUTH`: Enable selection-based sign-in with `USER_AUTH`. This setting covers username-password, secure remote password (SRP), passwordless, and passkey authentication. This authentiation flow can do username-password and SRP authentication without other `ExplicitAuthFlows` permitting them. For example users can complete an SRP challenge through `USER_AUTH` without the flow `USER_SRP_AUTH` being active for the app client. This flow doesn't include `CUSTOM_AUTH`.<br>To activate this setting, your user pool must be in the [Essentials tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-essentials.html) or higher.<br>- `ALLOW_ADMIN_USER_PASSWORD_AUTH`: Enable admin based user password authentication flow `ADMIN_USER_PASSWORD_AUTH`. This setting replaces the `ADMIN_NO_SRP_AUTH` setting. With this authentication flow, your app passes a user name and password to Amazon Cognito in the request, instead of using the Secure Remote Password (SRP) protocol to securely transmit the password.<br>- `ALLOW_CUSTOM_AUTH`: Enable Lambda trigger based authentication.<br>- `ALLOW_USER_PASSWORD_AUTH`: Enable user password-based authentication. In this flow, Amazon Cognito receives the password in the request instead of using the SRP protocol to verify passwords.<br>- `ALLOW_USER_SRP_AUTH`: Enable SRP-based authentication.<br>- `ALLOW_REFRESH_TOKEN_AUTH`: Enable authflow to refresh tokens.<br>- `ALLOW_TOKEN_EXCHANGE_IMPERSONATION` – Use this flow to request `GetDerivedToken` token exchanges without an `ActorToken`. The issued token represents the subject user directly.<br>- `ALLOW_TOKEN_EXCHANGE_DELEGATION` – Use this flow to request `GetDerivedToken` token exchanges that include an `ActorToken`. The issued token carries an `act` claim that identifies the intermediary acting on the behalf of the subject.<br>In some environments, you will see the values `ADMIN_NO_SRP_AUTH`, `CUSTOM_AUTH_FLOW_ONLY`, or `USER_PASSWORD_AUTH`. You can't assign these legacy `ExplicitAuthFlows` values to user pool clients at the same time as values that begin with `ALLOW_`, like `ALLOW_USER_SRP_AUTH`. |
| `SupportedIdentityProviders` | list<string> | no |  | A list of provider names for the identity providers (IdPs) that are supported on this client. The following are supported: `COGNITO`, `Facebook`, `Google`, `SignInWithApple`, and `LoginWithAmazon`. You can also specify the names that you configured for the SAML and OIDC IdPs in your user pool, for example `MySAMLIdP` or `MyOIDCIdP`.<br>This parameter sets the IdPs that [managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html) will display on the login page for your app client. The removal of `COGNITO` from this list doesn't prevent authentication operations for local users with the user pools API in an Amazon Web Services SDK. The only way to prevent SDK-based authentication is to block access with a [WAF rule](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-waf.html). |
| `CallbackURLs` | list<string> | no | length 0..100 | A list of allowed redirect, or callback, URLs for managed login authentication. These URLs are the paths where you want to send your users' browsers after they complete authentication with managed login or a third-party IdP. Typically, callback URLs are the home of an application that uses OAuth or OIDC libraries to process authentication outcomes.<br>A redirect URI must meet the following requirements:<br>- Be an absolute URI.<br>- Be registered with the authorization server. Amazon Cognito doesn't accept authorization requests with `redirect_uri` values that aren't in the list of `CallbackURLs` that you provide in this parameter.<br>- Not include a fragment component.<br>See [OAuth 2.0 - Redirection Endpoint](https://tools.ietf.org/html/rfc6749#section-3.1.2).<br>Amazon Cognito requires HTTPS over HTTP except for http://localhost for testing purposes only.<br>App callback URLs such as `myapp://example` are also supported. |
| `LogoutURLs` | list<string> | no | length 0..100 | A list of allowed logout URLs for managed login authentication. When you pass `logout_uri` and `client_id` parameters to `/logout`, Amazon Cognito signs out your user and redirects them to the logout URL. This parameter describes the URLs that you want to be the permitted targets of `logout_uri`. A typical use of these URLs is when a user selects "Sign out" and you redirect them to your public homepage. For more information, see [Logout endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/logout-endpoint.html). |
| `DefaultRedirectURI` | string | no | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$` | The default redirect URI. In app clients with one assigned IdP, replaces `redirect_uri` in authentication requests. Must be in the `CallbackURLs` list. |
| `AllowedOAuthFlows` | list<[OAuthFlowType](shapes-1.md#oauthflowtype)> | no | length 0..3 | The OAuth grant types that you want your app client to generate. To create an app client that generates client credentials grants, you must add `client_credentials` as the only allowed OAuth flow.<br>code<br>Use a code grant flow, which provides an authorization code as the response. This code can be exchanged for access tokens with the `/oauth2/token` endpoint.<br>implicit<br>Issue the access token (and, optionally, ID token, based on scopes) directly to your user.<br>client_credentials<br>Issue the access token from the `/oauth2/token` endpoint directly to a non-person user using a combination of the client ID and client secret. |
| `AllowedOAuthScopes` | list<string> | no | length 0..50 | The OAuth, OpenID Connect (OIDC), and custom scopes that you want to permit your app client to authorize access with. Scopes govern access control to user pool self-service API operations, user data from the `userInfo` endpoint, and third-party APIs. Scope values include `phone`, `email`, `openid`, and `profile`. The `aws.cognito.signin.user.admin` scope authorizes user self-service operations. Custom scopes with resource servers authorize access to external APIs. |
| `AllowedOAuthFlowsUserPoolClient` | boolean | no | model default `false` | Set to `true` to use OAuth 2.0 authorization server features in your app client.<br>This parameter must have a value of `true` before you can configure the following features in your app client.<br>- `CallBackURLs`: Callback URLs.<br>- `LogoutURLs`: Sign-out redirect URLs.<br>- `AllowedOAuthScopes`: OAuth 2.0 scopes.<br>- `AllowedOAuthFlows`: Support for authorization code, implicit, and client credentials OAuth 2.0 grants.<br>To use authorization server features, configure one of these features in the Amazon Cognito console or set `AllowedOAuthFlowsUserPoolClient` to `true` in a `CreateUserPoolClient` or `UpdateUserPoolClient` API request. If you don't set a value for `AllowedOAuthFlowsUserPoolClient` in a request with the CLI or SDKs, it defaults to `false`. When `false`, only SDK-based API sign-in is permitted. |
| `AnalyticsConfiguration` | [AnalyticsConfigurationType](shapes-1.md#analyticsconfigurationtype) | no |  | The user pool analytics configuration for collecting metrics and sending them to your Amazon Pinpoint campaign.<br>In Amazon Web Services Regions where Amazon Pinpoint isn't available, user pools might not have access to analytics or might be configurable with campaigns in the US East (N. Virginia) Region. For more information, see [Using Amazon Pinpoint analytics](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-pinpoint-integration.html). |
| `PreventUserExistenceErrors` | [PreventUserExistenceErrorTypes](shapes-2.md#preventuserexistenceerrortypes) | no |  | When `ENABLED`, suppresses messages that might indicate a valid user exists when someone attempts sign-in. This parameters sets your preference for the errors and responses that you want Amazon Cognito APIs to return during authentication, account confirmation, and password recovery when the user doesn't exist in the user pool. When set to `ENABLED` and the user doesn't exist, authentication returns an error indicating either the username or password was incorrect. Account confirmation and password recovery return a response indicating a code was sent to a simulated destination. When set to `LEGACY`, those APIs return a `UserNotFoundException` exception if the user doesn't exist in the user pool.<br>Defaults to `LEGACY`. |
| `EnableTokenRevocation` | boolean | no |  | Activates or deactivates [token revocation](https://docs.aws.amazon.com/cognito/latest/developerguide/token-revocation.html) in the target app client. |
| `EnablePropagateAdditionalUserContextData` | boolean | no |  | When `true`, your application can include additional `UserContextData` in authentication requests. This data includes the IP address, and contributes to analysis by threat protection features. For more information about propagation of user context data, see [Adding session data to API requests](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-adaptive-authentication.html#user-pool-settings-adaptive-authentication-device-fingerprint). If you don’t include this parameter, you can't send the source IP address to Amazon Cognito threat protection features. You can only activate `EnablePropagateAdditionalUserContextData` in an app client that has a client secret. |
| `AuthSessionValidity` | integer | no | range 3..15 | Amazon Cognito creates a session token for each API request in an authentication flow. `AuthSessionValidity` is the duration, in minutes, of that session token. Your user pool native user must respond to each authentication challenge before the session expires. |
| `RefreshTokenRotation` | [RefreshTokenRotationType](shapes-2.md#refreshtokenrotationtype) | no |  | The configuration of your app client for refresh token rotation. When enabled, your app client issues new ID, access, and refresh tokens when users renew their sessions with refresh tokens. When disabled, token refresh issues only ID and access tokens. |
| `PublishSecretsInAWSSecretsManager` | boolean | no |  | Specifies whether Amazon Cognito stores and manages this app client's secret in [Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html) instead of returning the plaintext value. When you set this parameter to `true`, the response returns `ClientSecretArn` instead of `ClientSecret`. By default, Amazon Cognito rotates the secret every 7 days. You can change the rotation schedule in Secrets Manager.<br>Set to `true` to migrate an existing generated secret into Secrets Manager, or `false` to move it back to Amazon Cognito and delete the Secrets Manager secret. If you omit this parameter, Amazon Cognito doesn't change how it manages the existing secret. Applies only to app clients that already have a generated secret.<br>When you set it to `true`, Amazon Cognito starts managing the app client's secret in Secrets Manager and rotates it right away. If the app client has two secrets, that first rotation deletes the older one.<br>Important:<br>When you set this parameter to `false`, Amazon Cognito immediately and permanently deletes the Secrets Manager secret. There's no recovery window. Applications that read the secret from Secrets Manager can no longer get it. |

Response (`UpdateUserPoolClientResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserPoolClient` | [UserPoolClientType](shapes-2.md#userpoolclienttype) |  | The updated details of your app client. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`FeatureUnavailableInTierException`](shapes-1.md#featureunavailableintierexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOAuthFlowException`](shapes-1.md#invalidoauthflowexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ScopeDoesNotExistException`](shapes-2.md#scopedoesnotexistexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UpdateUserPoolDomain`

- A user pool domain hosts managed login, an authorization server and web server for authentication in your application. This operation updates the branding version for user pool domains between `1` for hosted UI (classic) and `2` for managed login. It also updates the SSL certificate for user pool custom domains.<br>Changes to the domain branding version take up to one minute to take effect for a prefix domain and up to five minutes for a custom domain.<br>This operation doesn't change the name of your user pool domain. To change your domain, delete it with `DeleteUserPoolDomain` and create a new domain with `CreateUserPoolDomain`.<br>You can pass the ARN of a new Certificate Manager certificate in this request. Typically, ACM certificates automatically renew and you user pool can continue to use the same ARN. But if you generate a new certificate for your custom domain name, replace the original configuration with the new ARN in this request.<br>ACM certificates for custom domains must be in the US East (N. Virginia) Amazon Web Services Region. After you submit your request, Amazon Cognito requires up to 1 hour to distribute your new certificate to your custom domain.<br>For more information about adding a custom domain to your user pool, see [Configuring a user pool domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-add-custom-domain.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.UpdateUserPoolDomain`
- CLI: `aws cognito-idp update-user-pool-domain`
- boto3: `update_user_pool_domain` (client `cognito-idp`)
- IAM actions: `cognito-idp:UpdateUserPoolDomain`

Request (`UpdateUserPoolDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | yes | length 1..63; pattern `^[a-z0-9](?:[a-z0-9\-]{0,61}[a-z0-9])?$` | The name of the domain that you want to update. For custom domains, this is the fully-qualified domain name, for example `auth.example.com`. For prefix domains, this is the prefix alone, such as `myprefix`. |
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that is associated with the domain you're updating. |
| `ManagedLoginVersion` | integer | no |  | A version number that indicates the state of managed login for your domain. Version `1` is hosted UI (classic). Version `2` is the newer managed login with the branding editor. For more information, see [Managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html). |
| `CustomDomainConfig` | [CustomDomainConfigType](shapes-1.md#customdomainconfigtype) | no |  | The configuration for a custom domain that hosts managed login for your application. In an `UpdateUserPoolDomain` request, this parameter specifies an SSL certificate for the managed login hosted webserver. The certificate must be an ACM ARN in `us-east-1`.<br>When you create a custom domain, the passkey RP ID defaults to the custom domain. If you had a prefix domain active, this will cause passkey integration for your prefix domain to stop working due to a mismatch in RP ID. To keep the prefix domain passkey integration working, you can explicitly set RP ID to the prefix domain. |
| `Routing` | [RoutingType](shapes-2.md#routingtype) | no |  | The routing configuration for the user pool domain. Specifies failover settings for multi-region deployments. |

Response (`UpdateUserPoolDomainResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ManagedLoginVersion` | integer |  | A version number that indicates the state of managed login for your domain. Version `1` is hosted UI (classic). Version `2` is the newer managed login with the branding editor. For more information, see [Managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html). |
| `CloudFrontDomain` | string | length 1..63; pattern `^[a-z0-9](?:[a-z0-9\-]{0,61}[a-z0-9])?$` | The fully-qualified domain name (FQDN) of the Amazon CloudFront distribution that hosts your managed login or classic hosted UI pages. You domain-name authority must have an alias record that points requests for your custom domain to this FQDN. Amazon Cognito returns this value if you set a custom domain with `CustomDomainConfig`. If you set an Amazon Cognito prefix domain, this operation returns a blank response. |
| `Routing` | [RoutingType](shapes-2.md#routingtype) |  | The updated routing configuration for the user pool domain. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`FeatureUnavailableInTierException`](shapes-1.md#featureunavailableintierexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UpdateUserPoolReplica`

- Updates replica-specific settings for a user pool replica. You can modify the status to activate or deactivate the replica. This request can be made in both primary and secondary regions of the user pool.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.UpdateUserPoolReplica`
- CLI: `aws cognito-idp update-user-pool-replica`
- boto3: `update_user_pool_replica` (client `cognito-idp`)
- IAM actions: `cognito-idp:UpdateUserPoolReplica`

Request (`UpdateUserPoolReplicaRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the replica to update. |
| `RegionName` | string | yes | length 5..32 | The Amazon Web Services Region of the replica to update. |
| `Status` | [UpdateReplicaStatusType](shapes-2.md#updatereplicastatustype) | yes |  | The status to set for the replica. Valid values are ACTIVE and INACTIVE. |

Response (`UpdateUserPoolReplicaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserPoolReplica` | [UserPoolReplicaType](shapes-2.md#userpoolreplicatype) |  | Information about the updated user pool replica. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `UpdateUserPoolReplica`, lines 23607-23623 of the model file, verbatim): Example update a user pool replica

```json
          {
            "title": "Example update a user pool replica",
            "documentation": "The following example sets the status of a user pool replica in the us-east-1 Region to ACTIVE.",
            "input": {
              "UserPoolId": "ap-south-1_abcd12345",
              "RegionName": "us-east-1",
              "Status": "ACTIVE"
            },
            "output": {
              "UserPoolReplica": {
                "RegionName": "us-east-1",
                "Status": "ACTIVE",
                "Role": "SECONDARY",
                "UserPoolArn": "arn:aws:cognito-idp:us-east-1:123456789012:userpool/ap-south-1_abcd12345"
              }
            }
          }
```

### `VerifySoftwareToken`

- Registers the current user's time-based one-time password (TOTP) authenticator with a code generated in their authenticator app from a private key that's supplied by your user pool. Marks the user's software token MFA status as "verified" if successful. The request takes an access token or a session string, but not both.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.VerifySoftwareToken`
- CLI: `aws cognito-idp verify-software-token`
- boto3: `verify_software_token` (client `cognito-idp`)
- IAM actions: `cognito-idp:VerifySoftwareToken`

Request (`VerifySoftwareTokenRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessToken` | string | no | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for `aws.cognito.signin.user.admin`. |
| `Session` | string | no | length 20..4096; sensitive | The session ID from an `AssociateSoftwareToken` request. |
| `UserCode` | string | yes | length 6..6; pattern `^[0-9]+$`; sensitive | A TOTP that the user generated in their configured authenticator app. |
| `FriendlyDeviceName` | string | no | length 0..131072 | A friendly name for the device that's running the TOTP authenticator. |

Response (`VerifySoftwareTokenResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [VerifySoftwareTokenResponseType](shapes-2.md#verifysoftwaretokenresponsetype) |  | Amazon Cognito can accept or reject the code that you provide. This response parameter indicates the success of TOTP verification. Some reasons that this operation might return an error are clock skew on the user's device and excessive retries. |
| `Session` | string | length 20..4096; sensitive | This session ID satisfies an `MFA_SETUP` challenge. Supply the session ID in your challenge response. |

Errors: [`CodeMismatchException`](shapes-1.md#codemismatchexception), [`EnableSoftwareTokenMFAException`](shapes-1.md#enablesoftwaretokenmfaexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidUserPoolConfigurationException`](shapes-1.md#invaliduserpoolconfigurationexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`SoftwareTokenMFANotFoundException`](shapes-2.md#softwaretokenmfanotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `VerifyUserAttribute`

- Submits a verification code for a signed-in user who has added or changed a value of an auto-verified attribute. When successful, the user's attribute becomes verified and the attribute `email_verified` or `phone_number_verified` becomes `true`.<br>If your user pool requires verification before Amazon Cognito updates the attribute value, this operation updates the affected attribute to its pending value.<br>Authorize this action with a signed-in user's access token. It must include the scope `aws.cognito.signin.user.admin`.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.VerifyUserAttribute`
- CLI: `aws cognito-idp verify-user-attribute`
- boto3: `verify_user_attribute` (client `cognito-idp`)
- IAM actions: `cognito-idp:VerifyUserAttribute`

Request (`VerifyUserAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessToken` | string | yes | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for `aws.cognito.signin.user.admin`. |
| `AttributeName` | string | yes | length 1..32; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r ]+$` | The name of the attribute that you want to verify. |
| `Code` | string | yes | length 1..2048; pattern `^[\S]+$` | The verification code that your user pool sent to the added or changed attribute, for example the user's email address. |

Response (`VerifyUserAttributeResponse`):

(no members)

Errors: [`AliasExistsException`](shapes-1.md#aliasexistsexception), [`CodeMismatchException`](shapes-1.md#codemismatchexception), [`ExpiredCodeException`](shapes-1.md#expiredcodeexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/cognito-identity-provider/service/2016-04-18/cognito-identity-provider-2016-04-18.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cognito-idp.html (Service Authorization Reference, retrieved 2026-12-26 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/93adfcc4416bbc214dd719b54710844bd8b16394/botocore/data/cognito-idp/2016-04-18/service-2.json (botocore 1.45.8: tag object `8b3527426eb0010989a84c5932a38b68700aa79c`, commit `93adfcc4416bbc214dd719b54710844bd8b16394`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source inconsistency: the model documentation of `DisassociateManagedLoginBranding` says "or delete it with ."; the Amazon Cognito user pools API Reference (DisassociateManagedLoginBranding) (https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_DisassociateManagedLoginBranding.html, retrieved 2026-12-26) states "You can assign it to app clients again, or delete it with DeleteManagedLoginBranding."; the model text drops the name of the operation after "with"; the API Reference page of this operation names `DeleteManagedLoginBranding` there. The table keeps the model text.
- Source inconsistency: the model documentation of `DisassociateManagedLoginBranding` says "The app client then displays the default Amazon Cognito style in managed login."; the Amazon Cognito Developer Guide (managed login) (https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html, retrieved 2026-12-26) states "The app client has no style until you assign one, and its managed login pages are unavailable."; the two official sources disagree on what the app client displays after the style is removed, so do not rely on the managed login pages staying available. The table keeps the model text.
- Source inconsistency: the model documentation of `DisassociateTerms` says "or delete them with ."; the Amazon Cognito user pools API Reference (DisassociateTerms) (https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_DisassociateTerms.html, retrieved 2026-12-26) states "You can assign them to app clients again, or delete them with DeleteTerms."; the model text drops the name of the operation after "with"; the API Reference page of this operation names `DeleteTerms` there. The table keeps the model text.
- Source inconsistency: the model documentation of `UpdateTerms` says "assign it another set of documents with ."; the Amazon Cognito user pools API Reference (UpdateTerms) (https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_UpdateTerms.html, retrieved 2026-12-26) states "To give an app client terms documents with a different name, assign it another set of documents with AssociateTerms."; the model text drops the operation name there; the API Reference page of this operation names `AssociateTerms`. The table keeps the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cognito-idp/index.html (AWS CLI v2 command reference 2.44.8, retrieved 2026-12-26). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
