# AWS Sign-In Service API (signin)

| Name | Description | Path |
|---|---|---|
| `BatchRevokeSessions` | Revokes up to five sign-in sessions. | [operations-1.md](operations-1.md#batchrevokesessions) |
| `CreateBearerToken` | Creates a bearer token that represents your IAM credentials and can be used to access a supported AWS service. | [operations-1.md](operations-1.md#createbearertoken) |
| `CreateOAuth2Token` | Exchanges an authorization code or refresh token for an OAuth 2.0 access token and refresh token. | [operations-1.md](operations-1.md#createoauth2token) |
| `CreateOAuth2TokenWithIAM` | Exchanges client credentials for an OAuth 2.0 access token scoped to a resource, which you can use to access AWS ... | [operations-1.md](operations-1.md#createoauth2tokenwithiam) |
| `CreateOAuth2TokenWithTokenExchange` | Exchanges a supported token for an OAuth 2.0 access token scoped to a resource, which you can use to access AWS ... | [operations-1.md](operations-1.md#createoauth2tokenwithtokenexchange) |
| `DeleteConsoleAuthorizationConfiguration` | Delete console authorization configuration with automatic scope detection | [operations-1.md](operations-1.md#deleteconsoleauthorizationconfiguration) |
| `DeleteResourcePermissionStatement` | Remove a permission statement from the account's SignIn resource-based policy | [operations-1.md](operations-1.md#deleteresourcepermissionstatement) |
| `GetConsoleAuthorizationConfiguration` | Get console authorization configuration with automatic scope detection | [operations-1.md](operations-1.md#getconsoleauthorizationconfiguration) |
| `GetResourcePolicy` | Retrieve the account's consolidated SignIn resource-based policy | [operations-1.md](operations-1.md#getresourcepolicy) |
| `GetSession` | Returns the details of a single sign-in session. | [operations-1.md](operations-1.md#getsession) |
| `IntrospectOAuth2TokenWithIAM` | Inspects the metadata and active state of an OAuth 2.0 access token or refresh token. | [operations-1.md](operations-1.md#introspectoauth2tokenwithiam) |
| `ListResourcePermissionStatements` | Retrieve all permission statements in the account's SignIn resource-based policy | [operations-1.md](operations-1.md#listresourcepermissionstatements) |
| `ListSessions` | Lists sign-in sessions for an IAM identity in your account. | [operations-1.md](operations-1.md#listsessions) |
| `PutConsoleAuthorizationConfiguration` | Enable console authorization configuration with automatic scope detection | [operations-1.md](operations-1.md#putconsoleauthorizationconfiguration) |
| `PutResourcePermissionStatement` | Create a permission statement in the account's SignIn resource-based policy | [operations-1.md](operations-1.md#putresourcepermissionstatement) |
| `RevokeOAuth2TokenWithIAM` | Revokes an OAuth 2.0 refresh token and its associated token chain. | [operations-1.md](operations-1.md#revokeoauth2tokenwithiam) |
| Data types | Structures, unions, enums and errors referenced by the operations of `signin`. | [shapes-1.md](shapes-1.md) |
