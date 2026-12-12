---
source:
  - https://identitytoolkit.googleapis.com/$discovery/rest?version=v3
  - https://identitytoolkit.googleapis.com/$discovery/rest?version=v2
  - https://identitytoolkit.googleapis.com/$discovery/rest?version=v1
---

# Google Identity Toolkit API REST API (identitytoolkit)

## Signature / Usage

Base URL: `https://www.googleapis.com/identitytoolkit/v3/relyingparty`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v3). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `identitytoolkit.accounts.createAuthUri`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/accounts:createAuthUri`
- If an email identifier is specified, checks and returns if any user account is registered with the email. If there is a registered account, fetches all providers associated with the account's email. If email enumeration protection (https://cloud.google.com/identity-platform/docs/admin/email-enumeration-protection) is enabled, this method returns an empty list. If the provider ID of an Identity Provider (IdP) is specified, creates an authorization URI for the IdP. The user can be directed to this URI to sign in with the IdP. An API key (https://cloud.google.com/docs/authentication/api-keys) is required in the request in order to identify the Google Cloud project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1CreateAuthUriRequest`; Response: `GoogleCloudIdentitytoolkitV1CreateAuthUriResponse`

### `identitytoolkit.accounts.delete`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/accounts:delete`
- Deletes a user's account.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1DeleteAccountRequest`; Response: `GoogleCloudIdentitytoolkitV1DeleteAccountResponse`

### `identitytoolkit.accounts.issueSamlResponse`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/accounts:issueSamlResponse`
- Experimental
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1IssueSamlResponseRequest`; Response: `GoogleCloudIdentitytoolkitV1IssueSamlResponseResponse`

### `identitytoolkit.accounts.lookup`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/accounts:lookup`
- Gets account information for all matched accounts. For an end user request, retrieves the account of the end user. For an admin request with Google OAuth 2.0 credential, retrieves one or multiple account(s) with matching criteria.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1GetAccountInfoRequest`; Response: `GoogleCloudIdentitytoolkitV1GetAccountInfoResponse`

### `identitytoolkit.accounts.mfaEnrollment.finalize`

- Versions: v2
- `POST https://identitytoolkit.googleapis.com/v2/accounts/mfaEnrollment:finalize`
- Finishes enrolling a second factor for the user.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV2FinalizeMfaEnrollmentRequest`; Response: `GoogleCloudIdentitytoolkitV2FinalizeMfaEnrollmentResponse`

### `identitytoolkit.accounts.mfaEnrollment.start`

- Versions: v2
- `POST https://identitytoolkit.googleapis.com/v2/accounts/mfaEnrollment:start`
- Step one of the MFA enrollment process. In SMS case, this sends an SMS verification code to the user.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV2StartMfaEnrollmentRequest`; Response: `GoogleCloudIdentitytoolkitV2StartMfaEnrollmentResponse`

### `identitytoolkit.accounts.mfaEnrollment.withdraw`

- Versions: v2
- `POST https://identitytoolkit.googleapis.com/v2/accounts/mfaEnrollment:withdraw`
- Revokes one second factor from the enrolled second factors for an account.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV2WithdrawMfaRequest`; Response: `GoogleCloudIdentitytoolkitV2WithdrawMfaResponse`

### `identitytoolkit.accounts.mfaSignIn.finalize`

- Versions: v2
- `POST https://identitytoolkit.googleapis.com/v2/accounts/mfaSignIn:finalize`
- Verifies the MFA challenge and performs sign-in
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV2FinalizeMfaSignInRequest`; Response: `GoogleCloudIdentitytoolkitV2FinalizeMfaSignInResponse`

### `identitytoolkit.accounts.mfaSignIn.start`

- Versions: v2
- `POST https://identitytoolkit.googleapis.com/v2/accounts/mfaSignIn:start`
- Sends the MFA challenge
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV2StartMfaSignInRequest`; Response: `GoogleCloudIdentitytoolkitV2StartMfaSignInResponse`

### `identitytoolkit.accounts.resetPassword`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/accounts:resetPassword`
- Resets the password of an account either using an out-of-band code generated by sendOobCode or by specifying the email and password of the account to be modified. Can also check the purpose of an out-of-band code without consuming it.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1ResetPasswordRequest`; Response: `GoogleCloudIdentitytoolkitV1ResetPasswordResponse`

### `identitytoolkit.accounts.revokeToken`

- Versions: v2
- `POST https://identitytoolkit.googleapis.com/v2/accounts:revokeToken`
- Revokes a user's token from an Identity Provider (IdP). This is done by manually providing an IdP credential, and the token types for revocation. An API key (https://cloud.google.com/docs/authentication/api-keys) is required in the request in order to identify the Google Cloud project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV2RevokeTokenRequest`; Response: `GoogleCloudIdentitytoolkitV2RevokeTokenResponse`

### `identitytoolkit.accounts.sendOobCode`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/accounts:sendOobCode`
- Sends an out-of-band confirmation code for an account. Requests from a authenticated request can optionally return a link including the OOB code instead of sending it.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1GetOobCodeRequest`; Response: `GoogleCloudIdentitytoolkitV1GetOobCodeResponse`

### `identitytoolkit.accounts.sendVerificationCode`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/accounts:sendVerificationCode`
- Sends a SMS verification code for phone number sign-in. To localize the text of the SMS sent to the user, set the HTTP header `X-Firebase-Locale` to the language code that corresponds with the user's locale. An API key (https://cloud.google.com/docs/authentication/api-keys) is required in the request in order to identify the Google Cloud project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1SendVerificationCodeRequest`; Response: `GoogleCloudIdentitytoolkitV1SendVerificationCodeResponse`

### `identitytoolkit.accounts.signInWithCustomToken`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/accounts:signInWithCustomToken`
- Signs in or signs up a user by exchanging a custom Auth token. Upon a successful sign-in or sign-up, a new Identity Platform ID token and refresh token are issued for the user. An API key (https://cloud.google.com/docs/authentication/api-keys) is required in the request in order to identify the Google Cloud project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1SignInWithCustomTokenRequest`; Response: `GoogleCloudIdentitytoolkitV1SignInWithCustomTokenResponse`

### `identitytoolkit.accounts.signInWithEmailLink`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/accounts:signInWithEmailLink`
- Signs in or signs up a user with a out-of-band code from an email link. If a user does not exist with the given email address, a user record will be created. If the sign-in succeeds, an Identity Platform ID and refresh token are issued for the authenticated user. An API key (https://cloud.google.com/docs/authentication/api-keys) is required in the request in order to identify the Google Cloud project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1SignInWithEmailLinkRequest`; Response: `GoogleCloudIdentitytoolkitV1SignInWithEmailLinkResponse`

### `identitytoolkit.accounts.signInWithGameCenter`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/accounts:signInWithGameCenter`
- Signs in or signs up a user with iOS Game Center credentials. If the sign-in succeeds, a new Identity Platform ID token and refresh token are issued for the authenticated user. The bundle ID is required in the request header as `x-ios-bundle-identifier`. An API key (https://cloud.google.com/docs/authentication/api-keys) is required in the request in order to identify the Google Cloud project. Apple has deprecated the `playerID` field (https://developer.apple.com/documentation/gamekit/gkplayer/1521127-playerid/). The Apple platform Firebase SDK will use `gamePlayerID` and `teamPlayerID` from version 10.5.0 and onwards. Upgrading to SDK version 10.5.0 or later updates existing integrations that use `playerID` to instead use `gamePlayerID` and `teamPlayerID`. When making calls to `signInWithGameCenter`, you must include `playerID` along with the new fields `gamePlayerID` and `teamPlayerID` to successfully identify all existing users. Upgrading existing Game Center sign in integrations to SDK version 10.5.0 or later is irreversible.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1SignInWithGameCenterRequest`; Response: `GoogleCloudIdentitytoolkitV1SignInWithGameCenterResponse`

### `identitytoolkit.accounts.signInWithIdp`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/accounts:signInWithIdp`
- Signs in or signs up a user using credentials from an Identity Provider (IdP). This is done by manually providing an IdP credential, or by providing the authorization response obtained via the authorization request from CreateAuthUri. If the sign-in succeeds, a new Identity Platform ID token and refresh token are issued for the authenticated user. A new Identity Platform user account will be created if the user has not previously signed in to the IdP with the same account. In addition, when the "One account per email address" setting is enabled, there should not be an existing Identity Platform user account with the same email address for a new user account to be created. An API key (https://cloud.google.com/docs/authentication/api-keys) is required in the request in order to identify the Google Cloud project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1SignInWithIdpRequest`; Response: `GoogleCloudIdentitytoolkitV1SignInWithIdpResponse`

### `identitytoolkit.accounts.signInWithPassword`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword`
- Signs in a user with email and password. If the sign-in succeeds, a new Identity Platform ID token and refresh token are issued for the authenticated user. An API key (https://cloud.google.com/docs/authentication/api-keys) is required in the request in order to identify the Google Cloud project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1SignInWithPasswordRequest`; Response: `GoogleCloudIdentitytoolkitV1SignInWithPasswordResponse`

### `identitytoolkit.accounts.signInWithPhoneNumber`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/accounts:signInWithPhoneNumber`
- Completes a phone number authentication attempt. If a user already exists with the given phone number, an ID token is minted for that user. Otherwise, a new user is created and associated with the phone number. This method may also be used to link a phone number to an existing user. To localize the text of the SMS sent to the user, set the HTTP header `X-Firebase-Locale` to the language code that corresponds with the user's locale. An API key (https://cloud.google.com/docs/authentication/api-keys) is required in the request in order to identify the Google Cloud project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1SignInWithPhoneNumberRequest`; Response: `GoogleCloudIdentitytoolkitV1SignInWithPhoneNumberResponse`

### `identitytoolkit.accounts.signUp`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/accounts:signUp`
- Signs up a new email and password user or anonymous user, or upgrades an anonymous user to email and password. For an admin request with a Google OAuth 2.0 credential with the proper permissions (https://cloud.google.com/identity-platform/docs/access-control), creates a new anonymous, email and password, or phone number user. An API key (https://cloud.google.com/docs/authentication/api-keys) is required in the request in order to identify the Google Cloud project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1SignUpRequest`; Response: `GoogleCloudIdentitytoolkitV1SignUpResponse`

### `identitytoolkit.accounts.update`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/accounts:update`
- Updates account-related information for the specified user by setting specific fields or applying action codes. Requests from administrators and end users are supported.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1SetAccountInfoRequest`; Response: `GoogleCloudIdentitytoolkitV1SetAccountInfoResponse`

### `identitytoolkit.accounts.verifyIosClient`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/accounts:verifyIosClient`
- Verifies an iOS client is a real iOS device. If the request is valid, a receipt will be sent in the response and a secret will be sent via Apple Push Notification Service. The client should send both of them back to certain Identity Platform APIs in a later call (for example, /accounts:sendVerificationCode), in order to verify the client. The bundle ID is required in the request header as `x-ios-bundle-identifier`. An API key (https://cloud.google.com/docs/authentication/api-keys) is required in the request in order to identify the Google Cloud project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1VerifyIosClientRequest`; Response: `GoogleCloudIdentitytoolkitV1VerifyIosClientResponse`

### `identitytoolkit.defaultSupportedIdps.list`

- Versions: v2
- `GET https://identitytoolkit.googleapis.com/v2/defaultSupportedIdps`
- List all default supported Idps.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: —; Response: `GoogleCloudIdentitytoolkitAdminV2ListDefaultSupportedIdpsResponse`

### `identitytoolkit.projects.accounts`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/projects/{+targetProjectId}/accounts`
- Signs up a new email and password user or anonymous user, or upgrades an anonymous user to email and password. For an admin request with a Google OAuth 2.0 credential with the proper permissions (https://cloud.google.com/identity-platform/docs/access-control), creates a new anonymous, email and password, or phone number user. An API key (https://cloud.google.com/docs/authentication/api-keys) is required in the request in order to identify the Google Cloud project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1SignUpRequest`; Response: `GoogleCloudIdentitytoolkitV1SignUpResponse`

### `identitytoolkit.projects.accounts.batchCreate`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/projects/{+targetProjectId}/accounts:batchCreate`
- Uploads multiple accounts into the Google Cloud project. If there is a problem uploading one or more of the accounts, the rest will be uploaded, and a list of the errors will be returned. To use this method requires a Google OAuth 2.0 credential with proper permissions (https://cloud.google.com/identity-platform/docs/access-control).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleCloudIdentitytoolkitV1UploadAccountRequest`; Response: `GoogleCloudIdentitytoolkitV1UploadAccountResponse`

### `identitytoolkit.projects.accounts.batchDelete`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/projects/{+targetProjectId}/accounts:batchDelete`
- Batch deletes multiple accounts. For accounts that fail to be deleted, error info is contained in the response. The method ignores accounts that do not exist or are duplicated in the request. This method requires a Google OAuth 2.0 credential with proper permissions (https://cloud.google.com/identity-platform/docs/access-control).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleCloudIdentitytoolkitV1BatchDeleteAccountsRequest`; Response: `GoogleCloudIdentitytoolkitV1BatchDeleteAccountsResponse`

### `identitytoolkit.projects.accounts.batchGet`

- Versions: v1
- `GET https://identitytoolkit.googleapis.com/v1/projects/{+targetProjectId}/accounts:batchGet`
- Download account information for all accounts on the project in a paginated manner. To use this method requires a Google OAuth 2.0 credential with proper permissions (https://cloud.google.com/identity-platform/docs/access-control).. Furthermore, additional permissions are needed to get password hash, password salt, and password version from accounts; otherwise these fields are redacted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: —; Response: `GoogleCloudIdentitytoolkitV1DownloadAccountResponse`

### `identitytoolkit.projects.accounts.delete`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/projects/{+targetProjectId}/accounts:delete`
- Deletes a user's account.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1DeleteAccountRequest`; Response: `GoogleCloudIdentitytoolkitV1DeleteAccountResponse`

### `identitytoolkit.projects.accounts.lookup`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/projects/{+targetProjectId}/accounts:lookup`
- Gets account information for all matched accounts. For an end user request, retrieves the account of the end user. For an admin request with Google OAuth 2.0 credential, retrieves one or multiple account(s) with matching criteria.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1GetAccountInfoRequest`; Response: `GoogleCloudIdentitytoolkitV1GetAccountInfoResponse`

### `identitytoolkit.projects.accounts.query`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/projects/{+targetProjectId}/accounts:query`
- Looks up user accounts within a project or a tenant based on conditions in the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleCloudIdentitytoolkitV1QueryUserInfoRequest`; Response: `GoogleCloudIdentitytoolkitV1QueryUserInfoResponse`

### `identitytoolkit.projects.accounts.sendOobCode`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/projects/{+targetProjectId}/accounts:sendOobCode`
- Sends an out-of-band confirmation code for an account. Requests from a authenticated request can optionally return a link including the OOB code instead of sending it.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1GetOobCodeRequest`; Response: `GoogleCloudIdentitytoolkitV1GetOobCodeResponse`

### `identitytoolkit.projects.accounts.update`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/projects/{+targetProjectId}/accounts:update`
- Updates account-related information for the specified user by setting specific fields or applying action codes. Requests from administrators and end users are supported.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1SetAccountInfoRequest`; Response: `GoogleCloudIdentitytoolkitV1SetAccountInfoResponse`

### `identitytoolkit.projects.createSessionCookie`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/projects/{+targetProjectId}:createSessionCookie`
- Creates a session cookie for the given Identity Platform ID token. The session cookie is used by the client to preserve the user's login state.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1CreateSessionCookieRequest`; Response: `GoogleCloudIdentitytoolkitV1CreateSessionCookieResponse`

### `identitytoolkit.projects.defaultSupportedIdpConfigs.create`

- Versions: v2
- `POST https://identitytoolkit.googleapis.com/v2/{+parent}/defaultSupportedIdpConfigs`
- Create a default supported Idp configuration for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleCloudIdentitytoolkitAdminV2DefaultSupportedIdpConfig`; Response: `GoogleCloudIdentitytoolkitAdminV2DefaultSupportedIdpConfig`

### `identitytoolkit.projects.defaultSupportedIdpConfigs.delete`

- Versions: v2
- `DELETE https://identitytoolkit.googleapis.com/v2/{+name}`
- Delete a default supported Idp configuration for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: —; Response: `GoogleProtobufEmpty`

### `identitytoolkit.projects.defaultSupportedIdpConfigs.get`

- Versions: v2
- `GET https://identitytoolkit.googleapis.com/v2/{+name}`
- Retrieve a default supported Idp configuration for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: —; Response: `GoogleCloudIdentitytoolkitAdminV2DefaultSupportedIdpConfig`

### `identitytoolkit.projects.defaultSupportedIdpConfigs.list`

- Versions: v2
- `GET https://identitytoolkit.googleapis.com/v2/{+parent}/defaultSupportedIdpConfigs`
- List all default supported Idp configurations for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: —; Response: `GoogleCloudIdentitytoolkitAdminV2ListDefaultSupportedIdpConfigsResponse`

### `identitytoolkit.projects.defaultSupportedIdpConfigs.patch`

- Versions: v2
- `PATCH https://identitytoolkit.googleapis.com/v2/{+name}`
- Update a default supported Idp configuration for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleCloudIdentitytoolkitAdminV2DefaultSupportedIdpConfig`; Response: `GoogleCloudIdentitytoolkitAdminV2DefaultSupportedIdpConfig`

### `identitytoolkit.projects.getConfig`

- Versions: v2
- `GET https://identitytoolkit.googleapis.com/v2/{+name}`
- Retrieve an Identity Toolkit project configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudIdentitytoolkitAdminV2Config`

### `identitytoolkit.projects.identityPlatform.initializeAuth`

- Versions: v2
- `POST https://identitytoolkit.googleapis.com/v2/{+project}/identityPlatform:initializeAuth`
- Initialize Identity Platform for a Cloud project. Identity Platform is an end-to-end authentication system for third-party users to access your apps and services. These could include mobile/web apps, games, APIs and beyond. This is the publicly available variant of EnableIdentityPlatform that is only available to billing-enabled projects.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitAdminV2InitializeIdentityPlatformRequest`; Response: `GoogleCloudIdentitytoolkitAdminV2InitializeIdentityPlatformResponse`

### `identitytoolkit.projects.inboundSamlConfigs.create`

- Versions: v2
- `POST https://identitytoolkit.googleapis.com/v2/{+parent}/inboundSamlConfigs`
- Create an inbound SAML configuration for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleCloudIdentitytoolkitAdminV2InboundSamlConfig`; Response: `GoogleCloudIdentitytoolkitAdminV2InboundSamlConfig`

### `identitytoolkit.projects.inboundSamlConfigs.delete`

- Versions: v2
- `DELETE https://identitytoolkit.googleapis.com/v2/{+name}`
- Delete an inbound SAML configuration for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: —; Response: `GoogleProtobufEmpty`

### `identitytoolkit.projects.inboundSamlConfigs.get`

- Versions: v2
- `GET https://identitytoolkit.googleapis.com/v2/{+name}`
- Retrieve an inbound SAML configuration for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: —; Response: `GoogleCloudIdentitytoolkitAdminV2InboundSamlConfig`

### `identitytoolkit.projects.inboundSamlConfigs.list`

- Versions: v2
- `GET https://identitytoolkit.googleapis.com/v2/{+parent}/inboundSamlConfigs`
- List all inbound SAML configurations for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: —; Response: `GoogleCloudIdentitytoolkitAdminV2ListInboundSamlConfigsResponse`

### `identitytoolkit.projects.inboundSamlConfigs.patch`

- Versions: v2
- `PATCH https://identitytoolkit.googleapis.com/v2/{+name}`
- Update an inbound SAML configuration for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleCloudIdentitytoolkitAdminV2InboundSamlConfig`; Response: `GoogleCloudIdentitytoolkitAdminV2InboundSamlConfig`

### `identitytoolkit.projects.oauthIdpConfigs.create`

- Versions: v2
- `POST https://identitytoolkit.googleapis.com/v2/{+parent}/oauthIdpConfigs`
- Create an Oidc Idp configuration for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleCloudIdentitytoolkitAdminV2OAuthIdpConfig`; Response: `GoogleCloudIdentitytoolkitAdminV2OAuthIdpConfig`

### `identitytoolkit.projects.oauthIdpConfigs.delete`

- Versions: v2
- `DELETE https://identitytoolkit.googleapis.com/v2/{+name}`
- Delete an Oidc Idp configuration for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: —; Response: `GoogleProtobufEmpty`

### `identitytoolkit.projects.oauthIdpConfigs.get`

- Versions: v2
- `GET https://identitytoolkit.googleapis.com/v2/{+name}`
- Retrieve an Oidc Idp configuration for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: —; Response: `GoogleCloudIdentitytoolkitAdminV2OAuthIdpConfig`

### `identitytoolkit.projects.oauthIdpConfigs.list`

- Versions: v2
- `GET https://identitytoolkit.googleapis.com/v2/{+parent}/oauthIdpConfigs`
- List all Oidc Idp configurations for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: —; Response: `GoogleCloudIdentitytoolkitAdminV2ListOAuthIdpConfigsResponse`

### `identitytoolkit.projects.oauthIdpConfigs.patch`

- Versions: v2
- `PATCH https://identitytoolkit.googleapis.com/v2/{+name}`
- Update an Oidc Idp configuration for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleCloudIdentitytoolkitAdminV2OAuthIdpConfig`; Response: `GoogleCloudIdentitytoolkitAdminV2OAuthIdpConfig`

### `identitytoolkit.projects.queryAccounts`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/projects/{+targetProjectId}:queryAccounts`
- Looks up user accounts within a project or a tenant based on conditions in the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleCloudIdentitytoolkitV1QueryUserInfoRequest`; Response: `GoogleCloudIdentitytoolkitV1QueryUserInfoResponse`

### `identitytoolkit.projects.tenants.accounts`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/projects/{+targetProjectId}/tenants/{+tenantId}/accounts`
- Signs up a new email and password user or anonymous user, or upgrades an anonymous user to email and password. For an admin request with a Google OAuth 2.0 credential with the proper permissions (https://cloud.google.com/identity-platform/docs/access-control), creates a new anonymous, email and password, or phone number user. An API key (https://cloud.google.com/docs/authentication/api-keys) is required in the request in order to identify the Google Cloud project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1SignUpRequest`; Response: `GoogleCloudIdentitytoolkitV1SignUpResponse`

### `identitytoolkit.projects.tenants.accounts.batchCreate`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/projects/{+targetProjectId}/tenants/{+tenantId}/accounts:batchCreate`
- Uploads multiple accounts into the Google Cloud project. If there is a problem uploading one or more of the accounts, the rest will be uploaded, and a list of the errors will be returned. To use this method requires a Google OAuth 2.0 credential with proper permissions (https://cloud.google.com/identity-platform/docs/access-control).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleCloudIdentitytoolkitV1UploadAccountRequest`; Response: `GoogleCloudIdentitytoolkitV1UploadAccountResponse`

### `identitytoolkit.projects.tenants.accounts.batchDelete`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/projects/{+targetProjectId}/tenants/{+tenantId}/accounts:batchDelete`
- Batch deletes multiple accounts. For accounts that fail to be deleted, error info is contained in the response. The method ignores accounts that do not exist or are duplicated in the request. This method requires a Google OAuth 2.0 credential with proper permissions (https://cloud.google.com/identity-platform/docs/access-control).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleCloudIdentitytoolkitV1BatchDeleteAccountsRequest`; Response: `GoogleCloudIdentitytoolkitV1BatchDeleteAccountsResponse`

### `identitytoolkit.projects.tenants.accounts.batchGet`

- Versions: v1
- `GET https://identitytoolkit.googleapis.com/v1/projects/{+targetProjectId}/tenants/{+tenantId}/accounts:batchGet`
- Download account information for all accounts on the project in a paginated manner. To use this method requires a Google OAuth 2.0 credential with proper permissions (https://cloud.google.com/identity-platform/docs/access-control).. Furthermore, additional permissions are needed to get password hash, password salt, and password version from accounts; otherwise these fields are redacted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: —; Response: `GoogleCloudIdentitytoolkitV1DownloadAccountResponse`

### `identitytoolkit.projects.tenants.accounts.delete`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/projects/{+targetProjectId}/tenants/{+tenantId}/accounts:delete`
- Deletes a user's account.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1DeleteAccountRequest`; Response: `GoogleCloudIdentitytoolkitV1DeleteAccountResponse`

### `identitytoolkit.projects.tenants.accounts.lookup`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/projects/{+targetProjectId}/tenants/{+tenantId}/accounts:lookup`
- Gets account information for all matched accounts. For an end user request, retrieves the account of the end user. For an admin request with Google OAuth 2.0 credential, retrieves one or multiple account(s) with matching criteria.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1GetAccountInfoRequest`; Response: `GoogleCloudIdentitytoolkitV1GetAccountInfoResponse`

### `identitytoolkit.projects.tenants.accounts.query`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/projects/{+targetProjectId}/tenants/{+tenantId}/accounts:query`
- Looks up user accounts within a project or a tenant based on conditions in the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleCloudIdentitytoolkitV1QueryUserInfoRequest`; Response: `GoogleCloudIdentitytoolkitV1QueryUserInfoResponse`

### `identitytoolkit.projects.tenants.accounts.sendOobCode`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/projects/{+targetProjectId}/tenants/{+tenantId}/accounts:sendOobCode`
- Sends an out-of-band confirmation code for an account. Requests from a authenticated request can optionally return a link including the OOB code instead of sending it.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1GetOobCodeRequest`; Response: `GoogleCloudIdentitytoolkitV1GetOobCodeResponse`

### `identitytoolkit.projects.tenants.accounts.update`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/projects/{+targetProjectId}/tenants/{+tenantId}/accounts:update`
- Updates account-related information for the specified user by setting specific fields or applying action codes. Requests from administrators and end users are supported.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1SetAccountInfoRequest`; Response: `GoogleCloudIdentitytoolkitV1SetAccountInfoResponse`

### `identitytoolkit.projects.tenants.create`

- Versions: v2
- `POST https://identitytoolkit.googleapis.com/v2/{+parent}/tenants`
- Create a tenant. Requires write permission on the Agent project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleCloudIdentitytoolkitAdminV2Tenant`; Response: `GoogleCloudIdentitytoolkitAdminV2Tenant`

### `identitytoolkit.projects.tenants.createSessionCookie`

- Versions: v1
- `POST https://identitytoolkit.googleapis.com/v1/projects/{+targetProjectId}/tenants/{+tenantId}:createSessionCookie`
- Creates a session cookie for the given Identity Platform ID token. The session cookie is used by the client to preserve the user's login state.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudIdentitytoolkitV1CreateSessionCookieRequest`; Response: `GoogleCloudIdentitytoolkitV1CreateSessionCookieResponse`

### `identitytoolkit.projects.tenants.defaultSupportedIdpConfigs.create`

- Versions: v2
- `POST https://identitytoolkit.googleapis.com/v2/{+parent}/defaultSupportedIdpConfigs`
- Create a default supported Idp configuration for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleCloudIdentitytoolkitAdminV2DefaultSupportedIdpConfig`; Response: `GoogleCloudIdentitytoolkitAdminV2DefaultSupportedIdpConfig`

### `identitytoolkit.projects.tenants.defaultSupportedIdpConfigs.delete`

- Versions: v2
- `DELETE https://identitytoolkit.googleapis.com/v2/{+name}`
- Delete a default supported Idp configuration for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: —; Response: `GoogleProtobufEmpty`

### `identitytoolkit.projects.tenants.defaultSupportedIdpConfigs.get`

- Versions: v2
- `GET https://identitytoolkit.googleapis.com/v2/{+name}`
- Retrieve a default supported Idp configuration for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: —; Response: `GoogleCloudIdentitytoolkitAdminV2DefaultSupportedIdpConfig`

### `identitytoolkit.projects.tenants.defaultSupportedIdpConfigs.list`

- Versions: v2
- `GET https://identitytoolkit.googleapis.com/v2/{+parent}/defaultSupportedIdpConfigs`
- List all default supported Idp configurations for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: —; Response: `GoogleCloudIdentitytoolkitAdminV2ListDefaultSupportedIdpConfigsResponse`

### `identitytoolkit.projects.tenants.defaultSupportedIdpConfigs.patch`

- Versions: v2
- `PATCH https://identitytoolkit.googleapis.com/v2/{+name}`
- Update a default supported Idp configuration for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleCloudIdentitytoolkitAdminV2DefaultSupportedIdpConfig`; Response: `GoogleCloudIdentitytoolkitAdminV2DefaultSupportedIdpConfig`

### `identitytoolkit.projects.tenants.delete`

- Versions: v2
- `DELETE https://identitytoolkit.googleapis.com/v2/{+name}`
- Delete a tenant. Requires write permission on the Agent project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: —; Response: `GoogleProtobufEmpty`

### `identitytoolkit.projects.tenants.get`

- Versions: v2
- `GET https://identitytoolkit.googleapis.com/v2/{+name}`
- Get a tenant. Requires read permission on the Tenant resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: —; Response: `GoogleCloudIdentitytoolkitAdminV2Tenant`

### `identitytoolkit.projects.tenants.getIamPolicy`

- Versions: v2
- `POST https://identitytoolkit.googleapis.com/v2/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. An error is returned if the resource does not exist. An empty policy is returned if the resource exists but does not have a policy set on it. Caller must have the right Google IAM permission on the resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleIamV1GetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `identitytoolkit.projects.tenants.inboundSamlConfigs.create`

- Versions: v2
- `POST https://identitytoolkit.googleapis.com/v2/{+parent}/inboundSamlConfigs`
- Create an inbound SAML configuration for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleCloudIdentitytoolkitAdminV2InboundSamlConfig`; Response: `GoogleCloudIdentitytoolkitAdminV2InboundSamlConfig`

### `identitytoolkit.projects.tenants.inboundSamlConfigs.delete`

- Versions: v2
- `DELETE https://identitytoolkit.googleapis.com/v2/{+name}`
- Delete an inbound SAML configuration for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: —; Response: `GoogleProtobufEmpty`

### `identitytoolkit.projects.tenants.inboundSamlConfigs.get`

- Versions: v2
- `GET https://identitytoolkit.googleapis.com/v2/{+name}`
- Retrieve an inbound SAML configuration for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: —; Response: `GoogleCloudIdentitytoolkitAdminV2InboundSamlConfig`

### `identitytoolkit.projects.tenants.inboundSamlConfigs.list`

- Versions: v2
- `GET https://identitytoolkit.googleapis.com/v2/{+parent}/inboundSamlConfigs`
- List all inbound SAML configurations for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: —; Response: `GoogleCloudIdentitytoolkitAdminV2ListInboundSamlConfigsResponse`

### `identitytoolkit.projects.tenants.inboundSamlConfigs.patch`

- Versions: v2
- `PATCH https://identitytoolkit.googleapis.com/v2/{+name}`
- Update an inbound SAML configuration for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleCloudIdentitytoolkitAdminV2InboundSamlConfig`; Response: `GoogleCloudIdentitytoolkitAdminV2InboundSamlConfig`

### `identitytoolkit.projects.tenants.list`

- Versions: v2
- `GET https://identitytoolkit.googleapis.com/v2/{+parent}/tenants`
- List tenants under the given agent project. Requires read permission on the Agent project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: —; Response: `GoogleCloudIdentitytoolkitAdminV2ListTenantsResponse`

### `identitytoolkit.projects.tenants.oauthIdpConfigs.create`

- Versions: v2
- `POST https://identitytoolkit.googleapis.com/v2/{+parent}/oauthIdpConfigs`
- Create an Oidc Idp configuration for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleCloudIdentitytoolkitAdminV2OAuthIdpConfig`; Response: `GoogleCloudIdentitytoolkitAdminV2OAuthIdpConfig`

### `identitytoolkit.projects.tenants.oauthIdpConfigs.delete`

- Versions: v2
- `DELETE https://identitytoolkit.googleapis.com/v2/{+name}`
- Delete an Oidc Idp configuration for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: —; Response: `GoogleProtobufEmpty`

### `identitytoolkit.projects.tenants.oauthIdpConfigs.get`

- Versions: v2
- `GET https://identitytoolkit.googleapis.com/v2/{+name}`
- Retrieve an Oidc Idp configuration for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: —; Response: `GoogleCloudIdentitytoolkitAdminV2OAuthIdpConfig`

### `identitytoolkit.projects.tenants.oauthIdpConfigs.list`

- Versions: v2
- `GET https://identitytoolkit.googleapis.com/v2/{+parent}/oauthIdpConfigs`
- List all Oidc Idp configurations for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: —; Response: `GoogleCloudIdentitytoolkitAdminV2ListOAuthIdpConfigsResponse`

### `identitytoolkit.projects.tenants.oauthIdpConfigs.patch`

- Versions: v2
- `PATCH https://identitytoolkit.googleapis.com/v2/{+name}`
- Update an Oidc Idp configuration for an Identity Toolkit project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleCloudIdentitytoolkitAdminV2OAuthIdpConfig`; Response: `GoogleCloudIdentitytoolkitAdminV2OAuthIdpConfig`

### `identitytoolkit.projects.tenants.patch`

- Versions: v2
- `PATCH https://identitytoolkit.googleapis.com/v2/{+name}`
- Update a tenant. Requires write permission on the Tenant resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleCloudIdentitytoolkitAdminV2Tenant`; Response: `GoogleCloudIdentitytoolkitAdminV2Tenant`

### `identitytoolkit.projects.tenants.setIamPolicy`

- Versions: v2
- `POST https://identitytoolkit.googleapis.com/v2/{+resource}:setIamPolicy`
- Sets the access control policy for a resource. If the policy exists, it is replaced. Caller must have the right Google IAM permission on the resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `identitytoolkit.projects.tenants.testIamPermissions`

- Versions: v2
- `POST https://identitytoolkit.googleapis.com/v2/{+resource}:testIamPermissions`
- Returns the caller's permissions on a resource. An error is returned if the resource does not exist. A caller is not required to have Google IAM permission to make this request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleIamV1TestIamPermissionsRequest`; Response: `GoogleIamV1TestIamPermissionsResponse`

### `identitytoolkit.projects.updateConfig`

- Versions: v2
- `PATCH https://identitytoolkit.googleapis.com/v2/{+name}`
- Update an Identity Toolkit project configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `GoogleCloudIdentitytoolkitAdminV2Config`; Response: `GoogleCloudIdentitytoolkitAdminV2Config`

### `identitytoolkit.relyingparty.createAuthUri`

- Versions: v3
- `POST https://www.googleapis.com/identitytoolkit/v3/relyingparty/createAuthUri`
- Creates the URI used by the IdP to authenticate the user.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `IdentitytoolkitRelyingpartyCreateAuthUriRequest`; Response: `CreateAuthUriResponse`

### `identitytoolkit.relyingparty.deleteAccount`

- Versions: v3
- `POST https://www.googleapis.com/identitytoolkit/v3/relyingparty/deleteAccount`
- Delete user account.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `IdentitytoolkitRelyingpartyDeleteAccountRequest`; Response: `DeleteAccountResponse`

### `identitytoolkit.relyingparty.downloadAccount`

- Versions: v3
- `POST https://www.googleapis.com/identitytoolkit/v3/relyingparty/downloadAccount`
- Batch download user accounts.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `IdentitytoolkitRelyingpartyDownloadAccountRequest`; Response: `DownloadAccountResponse`

### `identitytoolkit.relyingparty.emailLinkSignin`

- Versions: v3
- `POST https://www.googleapis.com/identitytoolkit/v3/relyingparty/emailLinkSignin`
- Reset password for a user.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `IdentitytoolkitRelyingpartyEmailLinkSigninRequest`; Response: `EmailLinkSigninResponse`

### `identitytoolkit.relyingparty.getAccountInfo`

- Versions: v3
- `POST https://www.googleapis.com/identitytoolkit/v3/relyingparty/getAccountInfo`
- Returns the account info.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `IdentitytoolkitRelyingpartyGetAccountInfoRequest`; Response: `GetAccountInfoResponse`

### `identitytoolkit.relyingparty.getOobConfirmationCode`

- Versions: v3
- `POST https://www.googleapis.com/identitytoolkit/v3/relyingparty/getOobConfirmationCode`
- Get a code for user action confirmation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Relyingparty`; Response: `GetOobConfirmationCodeResponse`

### `identitytoolkit.relyingparty.getProjectConfig`

- Versions: v3
- `GET https://www.googleapis.com/identitytoolkit/v3/relyingparty/getProjectConfig`
- Get project configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `IdentitytoolkitRelyingpartyGetProjectConfigResponse`

### `identitytoolkit.relyingparty.getPublicKeys`

- Versions: v3
- `GET https://www.googleapis.com/identitytoolkit/v3/relyingparty/publicKeys`
- Get token signing public key.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `IdentitytoolkitRelyingpartyGetPublicKeysResponse`

### `identitytoolkit.relyingparty.getRecaptchaParam`

- Versions: v3
- `GET https://www.googleapis.com/identitytoolkit/v3/relyingparty/getRecaptchaParam`
- Get recaptcha secure param.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GetRecaptchaParamResponse`

### `identitytoolkit.relyingparty.resetPassword`

- Versions: v3
- `POST https://www.googleapis.com/identitytoolkit/v3/relyingparty/resetPassword`
- Reset password for a user.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `IdentitytoolkitRelyingpartyResetPasswordRequest`; Response: `ResetPasswordResponse`

### `identitytoolkit.relyingparty.sendVerificationCode`

- Versions: v3
- `POST https://www.googleapis.com/identitytoolkit/v3/relyingparty/sendVerificationCode`
- Send SMS verification code.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `IdentitytoolkitRelyingpartySendVerificationCodeRequest`; Response: `IdentitytoolkitRelyingpartySendVerificationCodeResponse`

### `identitytoolkit.relyingparty.setAccountInfo`

- Versions: v3
- `POST https://www.googleapis.com/identitytoolkit/v3/relyingparty/setAccountInfo`
- Set account info for a user.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `IdentitytoolkitRelyingpartySetAccountInfoRequest`; Response: `SetAccountInfoResponse`

### `identitytoolkit.relyingparty.setProjectConfig`

- Versions: v3
- `POST https://www.googleapis.com/identitytoolkit/v3/relyingparty/setProjectConfig`
- Set project configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `IdentitytoolkitRelyingpartySetProjectConfigRequest`; Response: `IdentitytoolkitRelyingpartySetProjectConfigResponse`

### `identitytoolkit.relyingparty.signOutUser`

- Versions: v3
- `POST https://www.googleapis.com/identitytoolkit/v3/relyingparty/signOutUser`
- Sign out user.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `IdentitytoolkitRelyingpartySignOutUserRequest`; Response: `IdentitytoolkitRelyingpartySignOutUserResponse`

### `identitytoolkit.relyingparty.signupNewUser`

- Versions: v3
- `POST https://www.googleapis.com/identitytoolkit/v3/relyingparty/signupNewUser`
- Signup new user.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `IdentitytoolkitRelyingpartySignupNewUserRequest`; Response: `SignupNewUserResponse`

### `identitytoolkit.relyingparty.uploadAccount`

- Versions: v3
- `POST https://www.googleapis.com/identitytoolkit/v3/relyingparty/uploadAccount`
- Batch upload existing user accounts.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/firebase`
- Request: `IdentitytoolkitRelyingpartyUploadAccountRequest`; Response: `UploadAccountResponse`

### `identitytoolkit.relyingparty.verifyAssertion`

- Versions: v3
- `POST https://www.googleapis.com/identitytoolkit/v3/relyingparty/verifyAssertion`
- Verifies the assertion returned by the IdP.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `IdentitytoolkitRelyingpartyVerifyAssertionRequest`; Response: `VerifyAssertionResponse`

### `identitytoolkit.relyingparty.verifyCustomToken`

- Versions: v3
- `POST https://www.googleapis.com/identitytoolkit/v3/relyingparty/verifyCustomToken`
- Verifies the developer asserted ID token.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `IdentitytoolkitRelyingpartyVerifyCustomTokenRequest`; Response: `VerifyCustomTokenResponse`

### `identitytoolkit.relyingparty.verifyPassword`

- Versions: v3
- `POST https://www.googleapis.com/identitytoolkit/v3/relyingparty/verifyPassword`
- Verifies the user entered password.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `IdentitytoolkitRelyingpartyVerifyPasswordRequest`; Response: `VerifyPasswordResponse`

### `identitytoolkit.relyingparty.verifyPhoneNumber`

- Versions: v3
- `POST https://www.googleapis.com/identitytoolkit/v3/relyingparty/verifyPhoneNumber`
- Verifies ownership of a phone number and creates/updates the user account accordingly.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `IdentitytoolkitRelyingpartyVerifyPhoneNumberRequest`; Response: `IdentitytoolkitRelyingpartyVerifyPhoneNumberResponse`

### `identitytoolkit.getProjects`

- Versions: v1
- `GET https://identitytoolkit.googleapis.com/v1/projects`
- Gets a project's public Identity Toolkit configuration. (Legacy) This method also supports authenticated calls from a developer to retrieve non-public configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudIdentitytoolkitV1GetProjectConfigResponse`

### `identitytoolkit.getPublicKeys`

- Versions: v1
- `GET https://identitytoolkit.googleapis.com/v1/publicKeys`
- Retrieves public keys of the legacy Identity Toolkit token signer to enable third parties to verify the legacy ID token. For now the X509 pem cert is the only format supported.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `identitytoolkit.getRecaptchaParams`

- Versions: v1
- `GET https://identitytoolkit.googleapis.com/v1/recaptchaParams`
- Gets parameters needed for generating a reCAPTCHA challenge.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudIdentitytoolkitV1GetRecaptchaParamResponse`

### `identitytoolkit.getSessionCookiePublicKeys`

- Versions: v1
- `GET https://identitytoolkit.googleapis.com/v1/sessionCookiePublicKeys`
- Retrieves the set of public keys of the session cookie JSON Web Token (JWT) signer that can be used to validate the session cookie created through createSessionCookie.
- Request: —; Response: `GoogleCloudIdentitytoolkitV1GetSessionCookiePublicKeysResponse`

### `identitytoolkit.getPasswordPolicy`

- Versions: v2
- `GET https://identitytoolkit.googleapis.com/v2/passwordPolicy`
- Gets password policy config set on the project or tenant.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudIdentitytoolkitV2PasswordPolicy`

### `identitytoolkit.getRecaptchaConfig`

- Versions: v2
- `GET https://identitytoolkit.googleapis.com/v2/recaptchaConfig`
- Gets parameters needed for reCAPTCHA analysis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudIdentitytoolkitV2RecaptchaConfig`

### Example request

Generated from the Discovery entry of `identitytoolkit.relyingparty.getProjectConfig` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /identitytoolkit/v3/relyingparty/getProjectConfig HTTP/1.1
Host: www.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `identitytoolkit.defaultSupportedIdps.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. |
| `pageToken` | query | string | no | The next_page_token value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`GoogleCloudIdentitytoolkitAdminV2ListDefaultSupportedIdpsResponse`); pass its value as `pageToken`. |

### `identitytoolkit.projects.accounts` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `targetProjectId` | path | string | yes | The project ID of the project which the user should belong to. Specifying this field requires a Google OAuth 2.0 credential with the proper permissions (https://cloud.google.com/identity-platform/docs/access-control). If this is not set, the target project is inferred from the scope associated to the Bearer access token. |

### `identitytoolkit.projects.accounts.batchCreate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `targetProjectId` | path | string | yes | The Project ID of the Identity Platform project which the account belongs to. |

### `identitytoolkit.projects.accounts.batchDelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `targetProjectId` | path | string | yes | If `tenant_id` is specified, the ID of the Google Cloud project that the Identity Platform tenant belongs to. Otherwise, the ID of the Google Cloud project that accounts belong to. |

### `identitytoolkit.projects.accounts.batchGet` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `targetProjectId` | path | string | yes | If `tenant_id` is specified, the ID of the Google Cloud project that the Identity Platform tenant belongs to. Otherwise, the ID of the Google Cloud project that the accounts belong to. |
| `delegatedProjectNumber` | query | string (int64) | no | — |
| `maxResults` | query | integer (int32) | no | The maximum number of results to return. Must be at least 1 and no greater than 1000. By default, it is 20. |
| `nextPageToken` | query | string | no | The pagination token from the response of a previous request. |
| `tenantId` | query | string | no | The ID of the Identity Platform tenant the accounts belongs to. If not specified, accounts on the Identity Platform project are returned. |

### `identitytoolkit.projects.accounts.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `targetProjectId` | path | string | yes | The ID of the project which the account belongs to. Should only be specified in authenticated requests that specify local_id of an account. |

### `identitytoolkit.projects.accounts.lookup` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `targetProjectId` | path | string | yes | The ID of the Google Cloud project that the account or the Identity Platform tenant specified by `tenant_id` belongs to. Should only be specified by authenticated requests bearing a Google OAuth 2.0 credential with proper permissions (https://cloud.google.com/identity-platform/docs/access-control). |

### `identitytoolkit.projects.accounts.query` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `targetProjectId` | path | string | yes | The ID of the project to which the result is scoped. |

### `identitytoolkit.projects.accounts.sendOobCode` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `targetProjectId` | path | string | yes | The Project ID of the Identity Platform project which the account belongs to. To specify this field, it requires a Google OAuth 2.0 credential with proper permissions (https://cloud.google.com/identity-platform/docs/access-control). |

### `identitytoolkit.projects.accounts.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `targetProjectId` | path | string | yes | The project ID for the project that the account belongs to. Specifying this field requires Google OAuth 2.0 credential with proper permissions (https://cloud.google.com/identity-platform/docs/access-control). Requests from end users should pass an Identity Platform ID token instead. |

### `identitytoolkit.projects.createSessionCookie` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `targetProjectId` | path | string | yes | The ID of the project that the account belongs to. |

### `identitytoolkit.projects.defaultSupportedIdpConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The parent resource name where the config to be created, for example: "projects/my-awesome-project". Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `idpId` | query | string | no | The id of the Idp to create a config for. Call ListDefaultSupportedIdps for list of all default supported Idps. |

### `identitytoolkit.projects.defaultSupportedIdpConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the config, for example: "projects/my-awesome-project/defaultSupportedIdpConfigs/google.com". Format for this method (from its `flatPath`): `projects/{projectsId}/defaultSupportedIdpConfigs/{defaultSupportedIdpConfigsId}`. |

### `identitytoolkit.projects.defaultSupportedIdpConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the config, for example: "projects/my-awesome-project/defaultSupportedIdpConfigs/google.com". Format for this method (from its `flatPath`): `projects/{projectsId}/defaultSupportedIdpConfigs/{defaultSupportedIdpConfigsId}`. |

### `identitytoolkit.projects.defaultSupportedIdpConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The parent resource name, for example, "projects/my-awesome-project". Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. |
| `pageToken` | query | string | no | The next_page_token value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`GoogleCloudIdentitytoolkitAdminV2ListDefaultSupportedIdpConfigsResponse`); pass its value as `pageToken`. |

### `identitytoolkit.projects.defaultSupportedIdpConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the DefaultSupportedIdpConfig resource, for example: "projects/my-awesome-project/defaultSupportedIdpConfigs/google.com". Format for this method (from its `flatPath`): `projects/{projectsId}/defaultSupportedIdpConfigs/{defaultSupportedIdpConfigsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The update mask applies to the resource. For the `FieldMask` definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask |

### `identitytoolkit.projects.getConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the config, for example: "projects/my-awesome-project/config". Format for this method (from its `flatPath`): `projects/{projectsId}/config`. |

### `identitytoolkit.projects.identityPlatform.initializeAuth` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | The resource name of the target project the developer wants to enable Identity Platform for. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `identitytoolkit.projects.inboundSamlConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The parent resource name where the config to be created, for example: "projects/my-awesome-project". Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `inboundSamlConfigId` | query | string | no | The id to use for this config. |

### `identitytoolkit.projects.inboundSamlConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the config to be deleted, for example: 'projects/my-awesome-project/inboundSamlConfigs/my-config-id'. Format for this method (from its `flatPath`): `projects/{projectsId}/inboundSamlConfigs/{inboundSamlConfigsId}`. |

### `identitytoolkit.projects.inboundSamlConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the config, for example: 'projects/my-awesome-project/inboundSamlConfigs/my-config-id'. Format for this method (from its `flatPath`): `projects/{projectsId}/inboundSamlConfigs/{inboundSamlConfigsId}`. |

### `identitytoolkit.projects.inboundSamlConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The parent resource name, for example, "projects/my-awesome-project". Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. |
| `pageToken` | query | string | no | The next_page_token value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`GoogleCloudIdentitytoolkitAdminV2ListInboundSamlConfigsResponse`); pass its value as `pageToken`. |

### `identitytoolkit.projects.inboundSamlConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the InboundSamlConfig resource, for example: 'projects/my-awesome-project/inboundSamlConfigs/my-config-id'. Ignored during create requests. Format for this method (from its `flatPath`): `projects/{projectsId}/inboundSamlConfigs/{inboundSamlConfigsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The update mask applies to the resource. Empty update mask will result in updating nothing. For the `FieldMask` definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask |

### `identitytoolkit.projects.oauthIdpConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The parent resource name where the config to be created, for example: "projects/my-awesome-project". Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `oauthIdpConfigId` | query | string | no | The id to use for this config. |

### `identitytoolkit.projects.oauthIdpConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the config to be deleted, for example: 'projects/my-awesome-project/oauthIdpConfigs/oauth-config-id'. Format for this method (from its `flatPath`): `projects/{projectsId}/oauthIdpConfigs/{oauthIdpConfigsId}`. |

### `identitytoolkit.projects.oauthIdpConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the config, for example: 'projects/my-awesome-project/oauthIdpConfigs/oauth-config-id'. Format for this method (from its `flatPath`): `projects/{projectsId}/oauthIdpConfigs/{oauthIdpConfigsId}`. |

### `identitytoolkit.projects.oauthIdpConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The parent resource name, for example, "projects/my-awesome-project". Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. |
| `pageToken` | query | string | no | The next_page_token value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`GoogleCloudIdentitytoolkitAdminV2ListOAuthIdpConfigsResponse`); pass its value as `pageToken`. |

### `identitytoolkit.projects.oauthIdpConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the OAuthIdpConfig resource, for example: 'projects/my-awesome-project/oauthIdpConfigs/oauth-config-id'. Ignored during create requests. Format for this method (from its `flatPath`): `projects/{projectsId}/oauthIdpConfigs/{oauthIdpConfigsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The update mask applies to the resource. Empty update mask will result in updating nothing. For the `FieldMask` definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask |

### `identitytoolkit.projects.queryAccounts` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `targetProjectId` | path | string | yes | The ID of the project to which the result is scoped. |

### `identitytoolkit.projects.tenants.accounts` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `targetProjectId` | path | string | yes | The project ID of the project which the user should belong to. Specifying this field requires a Google OAuth 2.0 credential with the proper permissions (https://cloud.google.com/identity-platform/docs/access-control). If this is not set, the target project is inferred from the scope associated to the Bearer access token. |
| `tenantId` | path | string | yes | The ID of the Identity Platform tenant to create a user under. If not set, the user will be created under the default Identity Platform project. |

### `identitytoolkit.projects.tenants.accounts.batchCreate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `targetProjectId` | path | string | yes | The Project ID of the Identity Platform project which the account belongs to. |
| `tenantId` | path | string | yes | The ID of the Identity Platform tenant the account belongs to. |

### `identitytoolkit.projects.tenants.accounts.batchDelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `targetProjectId` | path | string | yes | If `tenant_id` is specified, the ID of the Google Cloud project that the Identity Platform tenant belongs to. Otherwise, the ID of the Google Cloud project that accounts belong to. |
| `tenantId` | path | string | yes | If the accounts belong to an Identity Platform tenant, the ID of the tenant. If the accounts belong to a default Identity Platform project, the field is not needed. |

### `identitytoolkit.projects.tenants.accounts.batchGet` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `targetProjectId` | path | string | yes | If `tenant_id` is specified, the ID of the Google Cloud project that the Identity Platform tenant belongs to. Otherwise, the ID of the Google Cloud project that the accounts belong to. |
| `tenantId` | path | string | yes | The ID of the Identity Platform tenant the accounts belongs to. If not specified, accounts on the Identity Platform project are returned. |
| `delegatedProjectNumber` | query | string (int64) | no | — |
| `maxResults` | query | integer (int32) | no | The maximum number of results to return. Must be at least 1 and no greater than 1000. By default, it is 20. |
| `nextPageToken` | query | string | no | The pagination token from the response of a previous request. |

### `identitytoolkit.projects.tenants.accounts.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `targetProjectId` | path | string | yes | The ID of the project which the account belongs to. Should only be specified in authenticated requests that specify local_id of an account. |
| `tenantId` | path | string | yes | The ID of the tenant that the account belongs to, if applicable. Only require to be specified for authenticated requests bearing a Google OAuth 2.0 credential that specify local_id of an account that belongs to an Identity Platform tenant. |

### `identitytoolkit.projects.tenants.accounts.lookup` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `targetProjectId` | path | string | yes | The ID of the Google Cloud project that the account or the Identity Platform tenant specified by `tenant_id` belongs to. Should only be specified by authenticated requests bearing a Google OAuth 2.0 credential with proper permissions (https://cloud.google.com/identity-platform/docs/access-control). |
| `tenantId` | path | string | yes | The ID of the tenant that the account belongs to. Should only be specified by authenticated requests from a developer. |

### `identitytoolkit.projects.tenants.accounts.query` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `targetProjectId` | path | string | yes | The ID of the project to which the result is scoped. |
| `tenantId` | path | string | yes | The ID of the tenant to which the result is scoped. |

### `identitytoolkit.projects.tenants.accounts.sendOobCode` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `targetProjectId` | path | string | yes | The Project ID of the Identity Platform project which the account belongs to. To specify this field, it requires a Google OAuth 2.0 credential with proper permissions (https://cloud.google.com/identity-platform/docs/access-control). |
| `tenantId` | path | string | yes | The tenant ID of the Identity Platform tenant the account belongs to. |

### `identitytoolkit.projects.tenants.accounts.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `targetProjectId` | path | string | yes | The project ID for the project that the account belongs to. Specifying this field requires Google OAuth 2.0 credential with proper permissions (https://cloud.google.com/identity-platform/docs/access-control). Requests from end users should pass an Identity Platform ID token instead. |
| `tenantId` | path | string | yes | The tenant ID of the Identity Platform tenant that the account belongs to. Requests from end users should pass an Identity Platform ID token rather than setting this field. |

### `identitytoolkit.projects.tenants.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The parent resource name where the tenant will be created. For example, "projects/project1". |

### `identitytoolkit.projects.tenants.createSessionCookie` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `targetProjectId` | path | string | yes | The ID of the project that the account belongs to. |
| `tenantId` | path | string | yes | The tenant ID of the Identity Platform tenant the account belongs to. |

### `identitytoolkit.projects.tenants.defaultSupportedIdpConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The parent resource name where the config to be created, for example: "projects/my-awesome-project". Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}`. |
| `idpId` | query | string | no | The id of the Idp to create a config for. Call ListDefaultSupportedIdps for list of all default supported Idps. |

### `identitytoolkit.projects.tenants.defaultSupportedIdpConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the config, for example: "projects/my-awesome-project/defaultSupportedIdpConfigs/google.com". Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}/defaultSupportedIdpConfigs/{defaultSupportedIdpConfigsId}`. |

### `identitytoolkit.projects.tenants.defaultSupportedIdpConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the config, for example: "projects/my-awesome-project/defaultSupportedIdpConfigs/google.com". Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}/defaultSupportedIdpConfigs/{defaultSupportedIdpConfigsId}`. |

### `identitytoolkit.projects.tenants.defaultSupportedIdpConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The parent resource name, for example, "projects/my-awesome-project". Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. |
| `pageToken` | query | string | no | The next_page_token value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`GoogleCloudIdentitytoolkitAdminV2ListDefaultSupportedIdpConfigsResponse`); pass its value as `pageToken`. |

### `identitytoolkit.projects.tenants.defaultSupportedIdpConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the DefaultSupportedIdpConfig resource, for example: "projects/my-awesome-project/defaultSupportedIdpConfigs/google.com". Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}/defaultSupportedIdpConfigs/{defaultSupportedIdpConfigsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The update mask applies to the resource. For the `FieldMask` definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask |

### `identitytoolkit.projects.tenants.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name of the tenant to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}`. |

### `identitytoolkit.projects.tenants.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name of the tenant to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}`. |

### `identitytoolkit.projects.tenants.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}`. |

### `identitytoolkit.projects.tenants.inboundSamlConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The parent resource name where the config to be created, for example: "projects/my-awesome-project". Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}`. |
| `inboundSamlConfigId` | query | string | no | The id to use for this config. |

### `identitytoolkit.projects.tenants.inboundSamlConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the config to be deleted, for example: 'projects/my-awesome-project/inboundSamlConfigs/my-config-id'. Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}/inboundSamlConfigs/{inboundSamlConfigsId}`. |

### `identitytoolkit.projects.tenants.inboundSamlConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the config, for example: 'projects/my-awesome-project/inboundSamlConfigs/my-config-id'. Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}/inboundSamlConfigs/{inboundSamlConfigsId}`. |

### `identitytoolkit.projects.tenants.inboundSamlConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The parent resource name, for example, "projects/my-awesome-project". Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. |
| `pageToken` | query | string | no | The next_page_token value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`GoogleCloudIdentitytoolkitAdminV2ListInboundSamlConfigsResponse`); pass its value as `pageToken`. |

### `identitytoolkit.projects.tenants.inboundSamlConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the InboundSamlConfig resource, for example: 'projects/my-awesome-project/inboundSamlConfigs/my-config-id'. Ignored during create requests. Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}/inboundSamlConfigs/{inboundSamlConfigsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The update mask applies to the resource. Empty update mask will result in updating nothing. For the `FieldMask` definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask |

### `identitytoolkit.projects.tenants.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name to list tenants for. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return, capped at 1000. If not specified, the default value is 20. |
| `pageToken` | query | string | no | The pagination token from the response of a previous request. In the REST JSON response the field is `nextPageToken` (`GoogleCloudIdentitytoolkitAdminV2ListTenantsResponse`); pass its value as `pageToken`. |

### `identitytoolkit.projects.tenants.oauthIdpConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The parent resource name where the config to be created, for example: "projects/my-awesome-project". Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}`. |
| `oauthIdpConfigId` | query | string | no | The id to use for this config. |

### `identitytoolkit.projects.tenants.oauthIdpConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the config to be deleted, for example: 'projects/my-awesome-project/oauthIdpConfigs/oauth-config-id'. Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}/oauthIdpConfigs/{oauthIdpConfigsId}`. |

### `identitytoolkit.projects.tenants.oauthIdpConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the config, for example: 'projects/my-awesome-project/oauthIdpConfigs/oauth-config-id'. Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}/oauthIdpConfigs/{oauthIdpConfigsId}`. |

### `identitytoolkit.projects.tenants.oauthIdpConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The parent resource name, for example, "projects/my-awesome-project". Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. |
| `pageToken` | query | string | no | The next_page_token value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`GoogleCloudIdentitytoolkitAdminV2ListOAuthIdpConfigsResponse`); pass its value as `pageToken`. |

### `identitytoolkit.projects.tenants.oauthIdpConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the OAuthIdpConfig resource, for example: 'projects/my-awesome-project/oauthIdpConfigs/oauth-config-id'. Ignored during create requests. Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}/oauthIdpConfigs/{oauthIdpConfigsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The update mask applies to the resource. Empty update mask will result in updating nothing. For the `FieldMask` definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask |

### `identitytoolkit.projects.tenants.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Resource name of a tenant. For example: "projects/{project-id}/tenants/{tenant-id}". Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | If provided, only update fields set in the update mask. Otherwise, all settable fields will be updated. For the `FieldMask` definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask |

### `identitytoolkit.projects.tenants.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}`. |

### `identitytoolkit.projects.tenants.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/tenants/{tenantsId}`. |

### `identitytoolkit.projects.updateConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The name of the Config resource. Example: "projects/my-awesome-project/config". Format for this method (from its `flatPath`): `projects/{projectsId}/config`. |
| `updateMask` | query | string (google-fieldmask) | no | The update mask applies to the resource. Fields set in the config but not included in this update mask will be ignored. For the `FieldMask` definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask |

### `identitytoolkit.relyingparty.getProjectConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `delegatedProjectNumber` | query | string | no | Delegated GCP project number of the request. |
| `projectNumber` | query | string | no | GCP project number of the request. |

### `identitytoolkit.getProjects` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `androidPackageName` | query | string | no | Android package name to check against the real android package name. If this field is provided, and sha1_cert_hash is not provided, the action will throw an error if this does not match the real android package name. |
| `clientId` | query | string | no | The RP OAuth client ID. If set, a check will be performed to ensure that the OAuth client is valid for the retrieved project and the request rejected with a client error if not valid. |
| `delegatedProjectNumber` | query | string (int64) | no | Project Number of the delegated project request. This field should only be used as part of the Firebase V1 migration. |
| `firebaseAppId` | query | string | no | The Firebase app ID, for applications that use Firebase. This can be found in the Firebase console for your project. If set, a check will be performed to ensure that the app ID is valid for the retrieved project. If not valid, the request will be rejected with a client error. |
| `iosBundleId` | query | string | no | iOS bundle id to check against the real ios bundle id. If this field is provided, the action will throw an error if this does not match the real iOS bundle id. |
| `projectNumber` | query | string (int64) | no | Project number of the configuration to retrieve. This field is deprecated and should not be used by new integrations. |
| `returnDynamicLink` | query | boolean | no | Whether dynamic link should be returned. |
| `sha1Cert` | query | string | no | SHA-1 Android application cert hash. If set, a check will be performed to ensure that the cert hash is valid for the retrieved project and android_package_name. |

### `identitytoolkit.getPasswordPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tenantId` | query | string | no | The id of a tenant. |

### `identitytoolkit.getRecaptchaConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `clientType` | query | string enum | no | reCAPTCHA Enterprise uses separate site keys for different client types. Specify the client type to get the corresponding key. Values: `CLIENT_TYPE_UNSPECIFIED`, `CLIENT_TYPE_WEB`, `CLIENT_TYPE_ANDROID`, `CLIENT_TYPE_IOS`. |
| `tenantId` | query | string | no | The id of a tenant. |
| `version` | query | string enum | no | The reCAPTCHA version. Values: `RECAPTCHA_VERSION_UNSPECIFIED`, `RECAPTCHA_ENTERPRISE`. |

## Notes

- Generated from the Discovery document(s) v3, v2, v1 of `identitytoolkit` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/identitytoolkit.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v3 (revision 20180723) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/identitytoolkit.v3.json, v2 (revision 20250130) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/identitytoolkit.v2.json, v1 (revision 20261026) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/identitytoolkit.v1.json). Resources on this page: accounts, defaultSupportedIdps, projects, relyingparty, v1, v2.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/identitytoolkit/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Methods whose description mentions deprecation (this can be about the method itself or about the deprecation status of the resources it handles, such as deprecated images; these methods are not marked `deprecated: true` in Discovery): `identitytoolkit.accounts.signInWithGameCenter`; read the method description above to see which applies and whether it names a replacement.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `identitytoolkit.projects.tenants.patch`, `name` in `identitytoolkit.projects.updateConfig`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Added to the Discovery description: the `pageToken` rows of 8 methods (`identitytoolkit.defaultSupportedIdps.list` … `identitytoolkit.projects.tenants.oauthIdpConfigs.list`) end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Source: https://identitytoolkit.googleapis.com/$discovery/rest?version=v3, https://identitytoolkit.googleapis.com/$discovery/rest?version=v2, https://identitytoolkit.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
