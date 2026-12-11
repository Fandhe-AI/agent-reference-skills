---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cognito-identity/service/2014-06-30/cognito-identity-2014-06-30.json
---

# Amazon Cognito Identity data types (cognito-identity)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cognito-identity`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cognito-identity/service/2014-06-30/cognito-identity-2014-06-30.json#L2564-L2578 (shape `InternalErrorException`, lines 2564-2578 of the model file, verbatim):

```json
    "com.amazonaws.cognitoidentity#InternalErrorException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.cognitoidentity#String",
          "traits": {
            "smithy.api#documentation": "<p>The message returned by an InternalErrorException.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Thrown when the service encounters an error during processing the request.</p>",
        "smithy.api#error": "server"
      }
    },
```

## Options / Props

### AmbiguousRoleResolutionType

- Kind: enum

| Value | Description |
|---|---|
| `AuthenticatedRole` |  |
| `Deny` |  |

### CognitoIdentityProvider

- Kind: structure
- A provider representing an Amazon Cognito user pool and its client ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProviderName` | string | no | length 1..128; pattern `^[\w._:/-]+$` | The provider name for an Amazon Cognito user pool. For example, `cognito-idp.us-east-1.amazonaws.com/us-east-1_123456789`. |
| `ClientId` | string | no | length 1..128; pattern `^[\w_]+$` | The client ID for the Amazon Cognito user pool. |
| `ServerSideTokenCheck` | boolean | no |  | TRUE if server-side token validation is enabled for the identity provider’s token.<br>Once you set `ServerSideTokenCheck` to TRUE for an identity pool, that identity pool will check with the integrated user pools to make sure that the user has not been globally signed out or deleted before the identity pool provides an OIDC token or Amazon Web Services credentials for the user.<br>If the user is signed out or deleted, the identity pool will return a 400 Not Authorized error. |

### ConcurrentModificationException

- Kind: structure (error, client, HTTP 400)
- Thrown if there are parallel requests to modify a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned by a ConcurrentModificationException. |

### Credentials

- Kind: structure
- Credentials for the provided identity ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessKeyId` | string | no |  | The Access Key portion of the credentials. |
| `SecretKey` | string | no | sensitive | The Secret Access Key portion of the credentials |
| `SessionToken` | string | no |  | The Session Token portion of the credentials |
| `Expiration` | timestamp | no |  | The date at which these credentials will expire. |

### DeveloperUserAlreadyRegisteredException

- Kind: structure (error, client, HTTP 400)
- The provided developer user identifier is already registered with Cognito under a different identity ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | This developer user identifier is already registered with Cognito. |

### ErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `AccessDenied` |  |
| `InternalServerError` |  |

### ExternalServiceException

- Kind: structure (error, client, HTTP 400)
- An exception thrown when a dependent service such as Facebook or Twitter is not responding

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned by an ExternalServiceException |

### IdentityDescription

- Kind: structure
- A description of the identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityId` | string | no | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A unique identifier in the format REGION:GUID. |
| `Logins` | list<string> | no |  | The provider names. |
| `CreationDate` | timestamp | no |  | Date on which the identity was created. |
| `LastModifiedDate` | timestamp | no |  | Date on which the identity was last modified. |

### IdentityPoolShortDescription

- Kind: structure
- A description of the identity pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityPoolId` | string | no | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | An identity pool ID in the format REGION:GUID. |
| `IdentityPoolName` | string | no | length 1..128; pattern `^[\w\s+=,.@-]+$` | A string that you provide. |

### InternalErrorException

- Kind: structure (error, server)
- Thrown when the service encounters an error during processing the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned by an InternalErrorException. |

### InvalidIdentityPoolConfigurationException

- Kind: structure (error, client, HTTP 400)
- If you provided authentication information in the request, the identity pool has no authenticated role configured, or STS returned an error response to the request to assume the authenticated role from the identity pool. If you provided no authentication information in the request, the identity pool has no unauthenticated role configured, or STS returned an error response to the request to assume the unauthenticated role from the identity pool.<br>Your role trust policy must grant `AssumeRoleWithWebIdentity` permissions to `cognito-identity.amazonaws.com`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned for an `InvalidIdentityPoolConfigurationException` |

### InvalidParameterException

- Kind: structure (error, client, HTTP 400)
- Thrown for missing or bad input parameter(s).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned by an InvalidParameterException. |

### LimitExceededException

- Kind: structure (error, client, HTTP 400)
- Thrown when the total number of user pools has exceeded a preset limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned by a LimitExceededException. |

### MappingRule

- Kind: structure
- A rule that maps a claim name, a claim value, and a match type to a role ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Claim` | string | yes | length 1..64; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$` | The claim name that must be present in the token, for example, "isAdmin" or "paid". |
| `MatchType` | [MappingRuleMatchType](shapes-1.md#mappingrulematchtype) | yes |  | The match condition that specifies how closely the claim value in the IdP token must match `Value`. |
| `Value` | string | yes | length 1..128 | A brief string that the claim must match, for example, "paid" or "yes". |
| `RoleARN` | string | yes | length 20..2048 | The role ARN. |

### MappingRuleMatchType

- Kind: enum

| Value | Description |
|---|---|
| `Equals` |  |
| `Contains` |  |
| `StartsWith` |  |
| `NotEqual` |  |

### NotAuthorizedException

- Kind: structure (error, client, HTTP 403)
- Thrown when a user is not authorized to access the requested resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned by a NotAuthorizedException |

### ResourceConflictException

- Kind: structure (error, client, HTTP 409)
- Thrown when a user tries to use a login which is already linked to another account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned by a ResourceConflictException. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Thrown when the requested resource (for example, a dataset or record) does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned by a ResourceNotFoundException. |

### RoleMapping

- Kind: structure
- A role mapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [RoleMappingType](shapes-1.md#rolemappingtype) | yes |  | The role mapping type. Token will use `cognito:roles` and `cognito:preferred_role` claims from the Cognito identity provider token to map groups to roles. Rules will attempt to match claims from the token to map to a role. |
| `AmbiguousRoleResolution` | [AmbiguousRoleResolutionType](shapes-1.md#ambiguousroleresolutiontype) | no |  | If you specify Token or Rules as the `Type`, `AmbiguousRoleResolution` is required.<br>Specifies the action to be taken if either no rules match the claim value for the `Rules` type, or there is no `cognito:preferred_role` claim and there are multiple `cognito:roles` matches for the `Token` type. |
| `RulesConfiguration` | [RulesConfigurationType](shapes-1.md#rulesconfigurationtype) | no |  | The rules to be used for mapping users to roles.<br>If you specify Rules as the role mapping type, `RulesConfiguration` is required. |

### RoleMappingType

- Kind: enum

| Value | Description |
|---|---|
| `Token` |  |
| `Rules` |  |

### RulesConfigurationType

- Kind: structure
- A container for rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Rules` | list<[MappingRule](shapes-1.md#mappingrule)> | yes | length 1..400 | An array of rules. You can specify up to 25 rules per identity provider.<br>Rules are evaluated in order. The first one to match specifies the role. |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- Thrown when a request is throttled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message returned by a TooManyRequestsException |

### UnprocessedIdentityId

- Kind: structure
- An array of UnprocessedIdentityId objects, each of which contains an ErrorCode and IdentityId.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityId` | string | no | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A unique identifier in the format REGION:GUID. |
| `ErrorCode` | [ErrorCode](shapes-1.md#errorcode) | no |  | The error code indicating the type of error that occurred. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cognito-identity/service/2014-06-30/cognito-identity-2014-06-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
