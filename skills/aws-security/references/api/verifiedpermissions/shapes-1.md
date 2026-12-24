---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/verifiedpermissions/service/2021-12-01/verifiedpermissions-2021-12-01.json
---

# Amazon Verified Permissions data types (verifiedpermissions)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `verifiedpermissions`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/verifiedpermissions/service/2021-12-01/verifiedpermissions-2021-12-01.json#L5537-L5547 (shape `OpenIdIssuer`, lines 5537-5547 of the model file, verbatim):

```json
    "com.amazonaws.verifiedpermissions#OpenIdIssuer": {
      "type": "enum",
      "members": {
        "COGNITO": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "COGNITO"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ActionIdentifier

- Kind: structure
- Contains information about an action for a request for which an authorization decision is made.<br>This data type is used as a request parameter to the [IsAuthorized](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_IsAuthorized.html), [BatchIsAuthorized](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_BatchIsAuthorized.html), and [IsAuthorizedWithToken](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_IsAuthorizedWithToken.html) operations.<br>Example: `{ "actionId": "<action name>", "actionType": "Action" }`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionType` | string | yes | length 1..200; pattern `^Action$\|^.+::Action$`; sensitive | The type of an action. |
| `actionId` | string | yes | length 1..512; pattern `^.*$`; sensitive | The ID of an action. |

### AliasState

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `PendingDeletion` |  |

### AttributeValue

- Kind: union
- The value of an attribute.<br>Contains information about the runtime context for a request for which an authorization decision is made.<br>This data type is used as a member of the [ContextDefinition](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ContextDefinition.html) structure which is used as a request parameter for the [IsAuthorized](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_IsAuthorized.html), [BatchIsAuthorized](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_BatchIsAuthorized.html), and [IsAuthorizedWithToken](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_IsAuthorizedWithToken.html) operations.

Adapted (not in the official docs): the example in the `ipaddr` row keys the value by the member name `ipaddr` instead of `ip`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `boolean` | boolean | no | sensitive | An attribute value of [Boolean](https://docs.cedarpolicy.com/policies/syntax-datatypes.html#datatype-bool) type.<br>Example: `{"boolean": true}` |
| `entityIdentifier` | [EntityIdentifier](shapes-1.md#entityidentifier) | no |  | An attribute value of type [EntityIdentifier](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_EntityIdentifier.html).<br>Example: `{"entityIdentifier": { "entityId": "alice", "entityType": "User"} }` |
| `long` | long | no | sensitive | An attribute value of [Long](https://docs.cedarpolicy.com/policies/syntax-datatypes.html#datatype-long) type.<br>Example: `{"long": 0}` |
| `string` | string | no | sensitive | An attribute value of [String](https://docs.cedarpolicy.com/policies/syntax-datatypes.html#datatype-string) type.<br>Example: `{"string": "abc"}` |
| `set` | list<[AttributeValue](shapes-1.md#attributevalue)> | no |  | An attribute value of [Set](https://docs.cedarpolicy.com/policies/syntax-datatypes.html#datatype-set) type.<br>Example: `{"set": [ {} ] }` |
| `record` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | An attribute value of [Record](https://docs.cedarpolicy.com/policies/syntax-datatypes.html#datatype-record) type.<br>Example: `{"record": { "keyName": {} } }` |
| `ipaddr` | string | no | length 1..44; pattern `^[0-9a-fA-F\.:\/]*$`; sensitive | An attribute value of [ipaddr](https://docs.cedarpolicy.com/policies/syntax-datatypes.html#datatype-ipaddr) type.<br>Example: `{"ipaddr": "192.168.1.100"}` |
| `decimal` | string | no | length 3..23; pattern `^-?\d{1,15}\.\d{1,4}$`; sensitive | An attribute value of [decimal](https://docs.cedarpolicy.com/policies/syntax-datatypes.html#datatype-decimal) type.<br>Example: `{"decimal": "1.1"}` |
| `datetime` | string | no | length 10..28; pattern `^\d{4}-\d{2}-\d{2}(T\d{2}:\d{2}:\d{2}(\.\d{3})?(Z\|[+-]\d{4}))?$`; sensitive | An attribute value of [datetime](https://docs.cedarpolicy.com/policies/syntax-datatypes.html#datatype-datetime) type.<br>Example: `{"datetime": "2024-10-15T11:35:00Z"}` |
| `duration` | string | no | length 2..100; pattern `^-?(\d+d)?(\d+h)?(\d+m)?(\d+s)?(\d+ms)?$`; sensitive | An attribute value of [duration](https://docs.cedarpolicy.com/policies/syntax-datatypes.html#datatype-duration) type.<br>Example: `{"duration": "1h30m"}` |

### BatchGetPolicyErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `POLICY_STORE_NOT_FOUND` |  |
| `POLICY_NOT_FOUND` |  |
| `POLICY_STORE_ALIAS_NOT_FOUND` |  |

### BatchGetPolicyErrorItem

- Kind: structure
- Contains the information about an error resulting from a `BatchGetPolicy` API call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [BatchGetPolicyErrorCode](shapes-1.md#batchgetpolicyerrorcode) | yes |  | The error code that was returned. |
| `policyStoreId` | string | yes |  | The identifier of the policy store associated with the failed request. |
| `policyId` | string | yes |  | The identifier of the policy associated with the failed request. |
| `message` | string | yes |  | A detailed error message. |

### BatchGetPolicyInputItem

- Kind: structure
- Information about a policy that you include in a `BatchGetPolicy` API request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The identifier of the policy store where the policy you want information about is stored. |
| `policyId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The identifier of the policy you want information about.<br>You can use the policy name in place of the policy ID. When using a name, prefix it with `name/`. For example:<br>- ID: `SPEXAMPLEabcdefg111111`<br>- Name: `name/example-policy` |

### BatchGetPolicyOutputItem

- Kind: structure
- Contains information about a policy returned from a `BatchGetPolicy` API request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The identifier of the policy store where the policy you want information about is stored. |
| `policyId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The identifier of the policy you want information about. |
| `policyType` | [PolicyType](shapes-1.md#policytype) | yes |  | The type of the policy. This is one of the following values:<br>- `STATIC`<br>- `TEMPLATE_LINKED` |
| `definition` | [PolicyDefinitionDetail](shapes-1.md#policydefinitiondetail) | yes |  | The policy definition of an item in the list of policies returned. |
| `createdDate` | timestamp | yes |  | The date and time the policy was created. |
| `lastUpdatedDate` | timestamp | yes |  | The date and time the policy was most recently updated. |
| `name` | string | no | length 0..150; pattern `^[a-zA-Z0-9-/_]*$` | The name of the policy, if one was assigned when the policy was created or last updated. |

### BatchIsAuthorizedInputItem

- Kind: structure
- An authorization request that you include in a `BatchIsAuthorized` API request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principal` | [EntityIdentifier](shapes-1.md#entityidentifier) | no |  | Specifies the principal for which the authorization decision is to be made. |
| `action` | [ActionIdentifier](shapes-1.md#actionidentifier) | no |  | Specifies the requested action to be authorized. For example, `PhotoFlash::ReadPhoto`. |
| `resource` | [EntityIdentifier](shapes-1.md#entityidentifier) | no |  | Specifies the resource that you want an authorization decision for. For example, `PhotoFlash::Photo`. |
| `context` | [ContextDefinition](shapes-1.md#contextdefinition) | no |  | Specifies additional context that can be used to make more granular authorization decisions. |

### BatchIsAuthorizedOutputItem

- Kind: structure
- The decision, based on policy evaluation, from an individual authorization request in a `BatchIsAuthorized` API request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `request` | [BatchIsAuthorizedInputItem](shapes-1.md#batchisauthorizedinputitem) | yes |  | The authorization request that initiated the decision. |
| `decision` | [Decision](shapes-1.md#decision) | yes |  | An authorization decision that indicates if the authorization request should be allowed or denied. |
| `determiningPolicies` | list<[DeterminingPolicyItem](shapes-1.md#determiningpolicyitem)> | yes |  | The list of determining policies used to make the authorization decision. For example, if there are two matching policies, where one is a forbid and the other is a permit, then the forbid policy will be the determining policy. In the case of multiple matching permit policies then there would be multiple determining policies. In the case that no policies match, and hence the response is DENY, there would be no determining policies. |
| `errors` | list<[EvaluationErrorItem](shapes-1.md#evaluationerroritem)> | yes |  | Errors that occurred while making an authorization decision. For example, a policy might reference an entity or attribute that doesn't exist in the request. |

### BatchIsAuthorizedWithTokenInputItem

- Kind: structure
- An authorization request that you include in a `BatchIsAuthorizedWithToken` API request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | [ActionIdentifier](shapes-1.md#actionidentifier) | no |  | Specifies the requested action to be authorized. For example, `PhotoFlash::ReadPhoto`. |
| `resource` | [EntityIdentifier](shapes-1.md#entityidentifier) | no |  | Specifies the resource that you want an authorization decision for. For example, `PhotoFlash::Photo`. |
| `context` | [ContextDefinition](shapes-1.md#contextdefinition) | no |  | Specifies additional context that can be used to make more granular authorization decisions. |

### BatchIsAuthorizedWithTokenOutputItem

- Kind: structure
- The decision, based on policy evaluation, from an individual authorization request in a `BatchIsAuthorizedWithToken` API request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `request` | [BatchIsAuthorizedWithTokenInputItem](shapes-1.md#batchisauthorizedwithtokeninputitem) | yes |  | The authorization request that initiated the decision. |
| `decision` | [Decision](shapes-1.md#decision) | yes |  | An authorization decision that indicates if the authorization request should be allowed or denied. |
| `determiningPolicies` | list<[DeterminingPolicyItem](shapes-1.md#determiningpolicyitem)> | yes |  | The list of determining policies used to make the authorization decision. For example, if there are two matching policies, where one is a forbid and the other is a permit, then the forbid policy will be the determining policy. In the case of multiple matching permit policies then there would be multiple determining policies. In the case that no policies match, and hence the response is DENY, there would be no determining policies. |
| `errors` | list<[EvaluationErrorItem](shapes-1.md#evaluationerroritem)> | yes |  | Errors that occurred while making an authorization decision. For example, a policy might reference an entity or attribute that doesn't exist in the request. |

### CedarTagValue

- Kind: union
- The value of an entity's Cedar tag.<br>This data type is used as a member of the [EntityItem](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_EntityItem.html) structure that forms the body of the `Entities` request parameter for the [IsAuthorized](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_IsAuthorized.html), [BatchIsAuthorized](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_BatchIsAuthorized.html), [IsAuthorizedWithToken](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_IsAuthorizedWithToken.html), and [BatchIsAuthorizedWithToken](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_BatchIsAuthorizedWithToken.html) operations.

Adapted (not in the official docs): the example in the `ipaddr` row keys the value by the member name `ipaddr` instead of `ip`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `boolean` | boolean | no | sensitive | A Cedar tag value of [Boolean](https://docs.cedarpolicy.com/policies/syntax-datatypes.html#datatype-bool) type.<br>Example: `{"boolean": false}` |
| `entityIdentifier` | [EntityIdentifier](shapes-1.md#entityidentifier) | no |  | A Cedar tag value of type [EntityIdentifier](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_EntityIdentifier.html).<br>Example: `{"entityIdentifier": { "entityId": "alice", "entityType": "User"} }` |
| `long` | long | no | sensitive | A Cedar tag value of [Long](https://docs.cedarpolicy.com/policies/syntax-datatypes.html#datatype-long) type.<br>Example: `{"long": 0}` |
| `string` | string | no | sensitive | A Cedar tag value of [String](https://docs.cedarpolicy.com/policies/syntax-datatypes.html#datatype-string) type.<br>Example: `{"string": "abc"}` |
| `set` | list<[CedarTagValue](shapes-1.md#cedartagvalue)> | no |  | A Cedar tag value of [Set](https://docs.cedarpolicy.com/policies/syntax-datatypes.html#datatype-set) type.<br>Example: `{"set": [ { "string": "abc" } ] }` |
| `record` | map<string, [CedarTagValue](shapes-1.md#cedartagvalue)> | no |  | A Cedar tag value of [Record](https://docs.cedarpolicy.com/policies/syntax-datatypes.html#datatype-record) type.<br>Example: `{"record": { "keyName": {} } }` |
| `ipaddr` | string | no | length 1..44; pattern `^[0-9a-fA-F\.:\/]*$`; sensitive | A Cedar tag value of [ipaddr](https://docs.cedarpolicy.com/policies/syntax-datatypes.html#datatype-ipaddr) type.<br>Example: `{"ipaddr": "10.50.0.0/24"}` |
| `decimal` | string | no | length 3..23; pattern `^-?\d{1,15}\.\d{1,4}$`; sensitive | A Cedar tag value of [decimal](https://docs.cedarpolicy.com/policies/syntax-datatypes.html#datatype-decimal) type.<br>Example: `{"decimal": "-2.0"}` |
| `datetime` | string | no | length 10..28; pattern `^\d{4}-\d{2}-\d{2}(T\d{2}:\d{2}:\d{2}(\.\d{3})?(Z\|[+-]\d{4}))?$`; sensitive | A Cedar tag value of [datetime](https://docs.cedarpolicy.com/policies/syntax-datatypes.html#datatype-datetime) type.<br>Example: `{"datetime": "2025-11-04T11:35:00.000+0100"}` |
| `duration` | string | no | length 2..100; pattern `^-?(\d+d)?(\d+h)?(\d+m)?(\d+s)?(\d+ms)?$`; sensitive | A Cedar tag value of [duration](https://docs.cedarpolicy.com/policies/syntax-datatypes.html#datatype-duration) type.<br>Example: `{"duration": "-1d12h"}` |

### CedarVersion

- Kind: enum

| Value | Description |
|---|---|
| `CEDAR_2` |  |
| `CEDAR_4` |  |

### CognitoGroupConfiguration

- Kind: structure
- The type of entity that a policy store maps to groups from an Amazon Cognito user pool identity source.<br>This data type is part of a [CognitoUserPoolConfiguration](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CognitoUserPoolConfiguration.html) structure and is a request parameter in [CreateIdentitySource](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreateIdentitySource.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupEntityType` | string | yes | length 1..200; pattern `^([_a-zA-Z][_a-zA-Z0-9]*::)*[_a-zA-Z][_a-zA-Z0-9]*$`; sensitive | The name of the schema entity type that's mapped to the user pool group. Defaults to `AWS::CognitoGroup`. |

### CognitoGroupConfigurationDetail

- Kind: structure
- The type of entity that a policy store maps to groups from an Amazon Cognito user pool identity source.<br>This data type is part of an [CognitoUserPoolConfigurationDetail](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CognitoUserPoolConfigurationItem.html) structure and is a response parameter to [GetIdentitySource](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_GetIdentitySource.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupEntityType` | string | no | length 1..200; pattern `^([_a-zA-Z][_a-zA-Z0-9]*::)*[_a-zA-Z][_a-zA-Z0-9]*$`; sensitive | The name of the schema entity type that's mapped to the user pool group. Defaults to `AWS::CognitoGroup`. |

### CognitoGroupConfigurationItem

- Kind: structure
- The type of entity that a policy store maps to groups from an Amazon Cognito user pool identity source.<br>This data type is part of an [CognitoUserPoolConfigurationItem](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CognitoUserPoolConfigurationDetail.html) structure and is a response parameter to [ListIdentitySources](http://forums.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListIdentitySources.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupEntityType` | string | no | length 1..200; pattern `^([_a-zA-Z][_a-zA-Z0-9]*::)*[_a-zA-Z][_a-zA-Z0-9]*$`; sensitive | The name of the schema entity type that's mapped to the user pool group. Defaults to `AWS::CognitoGroup`. |

### CognitoUserPoolConfiguration

- Kind: structure
- The configuration for an identity source that represents a connection to an Amazon Cognito user pool used as an identity provider for Verified Permissions.<br>This data type part of a [Configuration](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_Configuration.html) structure that is used as a parameter to [CreateIdentitySource](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreateIdentitySource.html).<br>Example:`"cognitoUserPoolConfiguration":{"userPoolArn":"arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5","clientIds": ["a1b2c3d4e5f6g7h8i9j0kalbmc"],"groupConfiguration": {"groupEntityType": "MyCorp::Group"}}`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userPoolArn` | string | yes | length 1..255; pattern `^arn:[a-zA-Z0-9-]+:cognito-idp:(([a-zA-Z0-9-]+:\d{12}:userpool/[\w-]+_[0-9a-zA-Z]+))$` | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the Amazon Cognito user pool that contains the identities to be authorized.<br>Example: `"userPoolArn": "arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5"` |
| `clientIds` | list<string> | no | length 0..1000 | The unique application client IDs that are associated with the specified Amazon Cognito user pool.<br>Example: `"clientIds": ["a1b2c3d4e5f6g7h8i9j0kalbmc"]` |
| `groupConfiguration` | [CognitoGroupConfiguration](shapes-1.md#cognitogroupconfiguration) | no |  | The type of entity that a policy store maps to groups from an Amazon Cognito user pool identity source. |

### CognitoUserPoolConfigurationDetail

- Kind: structure
- The configuration for an identity source that represents a connection to an Amazon Cognito user pool used as an identity provider for Verified Permissions.<br>This data type is used as a field that is part of an [ConfigurationDetail](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ConfigurationDetail.html) structure that is part of the response to [GetIdentitySource](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_GetIdentitySource.html).<br>Example:`"cognitoUserPoolConfiguration":{"userPoolArn":"arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5","clientIds": ["a1b2c3d4e5f6g7h8i9j0kalbmc"],"groupConfiguration": {"groupEntityType": "MyCorp::Group"}}`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userPoolArn` | string | yes | length 1..255; pattern `^arn:[a-zA-Z0-9-]+:cognito-idp:(([a-zA-Z0-9-]+:\d{12}:userpool/[\w-]+_[0-9a-zA-Z]+))$` | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the Amazon Cognito user pool that contains the identities to be authorized.<br>Example: `"userPoolArn": "arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5"` |
| `clientIds` | list<string> | yes | length 0..1000 | The unique application client IDs that are associated with the specified Amazon Cognito user pool.<br>Example: `"clientIds": ["a1b2c3d4e5f6g7h8i9j0kalbmc"]` |
| `issuer` | string | yes | length 1..2048; pattern `^https://.*$` | The OpenID Connect (OIDC) `issuer` ID of the Amazon Cognito user pool that contains the identities to be authorized.<br>Example: `"issuer": "https://cognito-idp.us-east-1.amazonaws.com/us-east-1_1a2b3c4d5"` |
| `groupConfiguration` | [CognitoGroupConfigurationDetail](shapes-1.md#cognitogroupconfigurationdetail) | no |  | The type of entity that a policy store maps to groups from an Amazon Cognito user pool identity source. |

### CognitoUserPoolConfigurationItem

- Kind: structure
- The configuration for an identity source that represents a connection to an Amazon Cognito user pool used as an identity provider for Verified Permissions.<br>This data type is used as a field that is part of the [ConfigurationItem](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ConfigurationItem.html) structure that is part of the response to [ListIdentitySources](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListIdentitySources.html).<br>Example:`"cognitoUserPoolConfiguration":{"userPoolArn":"arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5","clientIds": ["a1b2c3d4e5f6g7h8i9j0kalbmc"],"groupConfiguration": {"groupEntityType": "MyCorp::Group"}}`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userPoolArn` | string | yes | length 1..255; pattern `^arn:[a-zA-Z0-9-]+:cognito-idp:(([a-zA-Z0-9-]+:\d{12}:userpool/[\w-]+_[0-9a-zA-Z]+))$` | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the Amazon Cognito user pool that contains the identities to be authorized.<br>Example: `"userPoolArn": "arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5"` |
| `clientIds` | list<string> | yes | length 0..1000 | The unique application client IDs that are associated with the specified Amazon Cognito user pool.<br>Example: `"clientIds": ["a1b2c3d4e5f6g7h8i9j0kalbmc"]` |
| `issuer` | string | yes | length 1..2048; pattern `^https://.*$` | The OpenID Connect (OIDC) `issuer` ID of the Amazon Cognito user pool that contains the identities to be authorized.<br>Example: `"issuer": "https://cognito-idp.us-east-1.amazonaws.com/us-east-1_1a2b3c4d5"` |
| `groupConfiguration` | [CognitoGroupConfigurationItem](shapes-1.md#cognitogroupconfigurationitem) | no |  | The type of entity that a policy store maps to groups from an Amazon Cognito user pool identity source. |

### Configuration

- Kind: union
- Contains configuration information used when creating a new identity source.<br>This data type is used as a request parameter for the [CreateIdentitySource](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreateIdentitySource.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cognitoUserPoolConfiguration` | [CognitoUserPoolConfiguration](shapes-1.md#cognitouserpoolconfiguration) | no |  | Contains configuration details of a Amazon Cognito user pool that Verified Permissions can use as a source of authenticated identities as entities. It specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of a Amazon Cognito user pool and one or more application client IDs.<br>Example: `"configuration":{"cognitoUserPoolConfiguration":{"userPoolArn":"arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5","clientIds": ["a1b2c3d4e5f6g7h8i9j0kalbmc"],"groupConfiguration": {"groupEntityType": "MyCorp::Group"}}}` |
| `openIdConnectConfiguration` | [OpenIdConnectConfiguration](shapes-1.md#openidconnectconfiguration) | no |  | Contains configuration details of an OpenID Connect (OIDC) identity provider, or identity source, that Verified Permissions can use to generate entities from authenticated identities. It specifies the issuer URL, token type that you want to use, and policy store entity details.<br>Example:`"configuration":{"openIdConnectConfiguration":{"issuer":"https://auth.example.com","tokenSelection":{"accessTokenOnly":{"audiences":["https://myapp.example.com","https://myapp2.example.com"],"principalIdClaim":"sub"}},"entityIdPrefix":"MyOIDCProvider","groupConfiguration":{"groupClaim":"groups","groupEntityType":"MyCorp::UserGroup"}}}` |

### ConfigurationDetail

- Kind: union
- Contains configuration information about an identity source.<br>This data type is a response parameter to the [GetIdentitySource](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_GetIdentitySource.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cognitoUserPoolConfiguration` | [CognitoUserPoolConfigurationDetail](shapes-1.md#cognitouserpoolconfigurationdetail) | no |  | Contains configuration details of a Amazon Cognito user pool that Verified Permissions can use as a source of authenticated identities as entities. It specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of a Amazon Cognito user pool, the policy store entity that you want to assign to user groups, and one or more application client IDs.<br>Example: `"configuration":{"cognitoUserPoolConfiguration":{"userPoolArn":"arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5","clientIds": ["a1b2c3d4e5f6g7h8i9j0kalbmc"],"groupConfiguration": {"groupEntityType": "MyCorp::Group"}}}` |
| `openIdConnectConfiguration` | [OpenIdConnectConfigurationDetail](shapes-1.md#openidconnectconfigurationdetail) | no |  | Contains configuration details of an OpenID Connect (OIDC) identity provider, or identity source, that Verified Permissions can use to generate entities from authenticated identities. It specifies the issuer URL, token type that you want to use, and policy store entity details.<br>Example:`"configuration":{"openIdConnectConfiguration":{"issuer":"https://auth.example.com","tokenSelection":{"accessTokenOnly":{"audiences":["https://myapp.example.com","https://myapp2.example.com"],"principalIdClaim":"sub"}},"entityIdPrefix":"MyOIDCProvider","groupConfiguration":{"groupClaim":"groups","groupEntityType":"MyCorp::UserGroup"}}}` |

### ConfigurationItem

- Kind: union
- Contains configuration information about an identity source.<br>This data type is a response parameter to the [ListIdentitySources](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListIdentitySources.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cognitoUserPoolConfiguration` | [CognitoUserPoolConfigurationItem](shapes-1.md#cognitouserpoolconfigurationitem) | no |  | Contains configuration details of a Amazon Cognito user pool that Verified Permissions can use as a source of authenticated identities as entities. It specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of a Amazon Cognito user pool, the policy store entity that you want to assign to user groups, and one or more application client IDs.<br>Example: `"configuration":{"cognitoUserPoolConfiguration":{"userPoolArn":"arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5","clientIds": ["a1b2c3d4e5f6g7h8i9j0kalbmc"],"groupConfiguration": {"groupEntityType": "MyCorp::Group"}}}` |
| `openIdConnectConfiguration` | [OpenIdConnectConfigurationItem](shapes-1.md#openidconnectconfigurationitem) | no |  | Contains configuration details of an OpenID Connect (OIDC) identity provider, or identity source, that Verified Permissions can use to generate entities from authenticated identities. It specifies the issuer URL, token type that you want to use, and policy store entity details.<br>Example:`"configuration":{"openIdConnectConfiguration":{"issuer":"https://auth.example.com","tokenSelection":{"accessTokenOnly":{"audiences":["https://myapp.example.com","https://myapp2.example.com"],"principalIdClaim":"sub"}},"entityIdPrefix":"MyOIDCProvider","groupConfiguration":{"groupClaim":"groups","groupEntityType":"MyCorp::UserGroup"}}}` |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request failed because another request to modify a resource occurred at the same time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resources` | list<[ResourceConflict](shapes-1.md#resourceconflict)> | yes |  | The list of resources referenced with this failed request. |

### ContextDefinition

- Kind: union
- Contains additional details about the context of the request. Verified Permissions evaluates this information in an authorization request as part of the `when` and `unless` clauses in a policy.<br>This data type is used as a request parameter for the [IsAuthorized](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_IsAuthorized.html), [BatchIsAuthorized](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_BatchIsAuthorized.html), and [IsAuthorizedWithToken](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_IsAuthorizedWithToken.html) operations.<br>If you're passing context as part of the request, exactly one instance of `context` must be passed. If you don't want to pass context, omit the `context` parameter from your request rather than sending `context {}`.<br>Example: `"context":{"contextMap":{"<KeyName1>":{"boolean":true},"<KeyName2>":{"long":1234}}}`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contextMap` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no | sensitive | An list of attributes that are needed to successfully evaluate an authorization request. Each attribute in this array must include a map of a data type and its value.<br>Example: `"contextMap":{"<KeyName1>":{"boolean":true},"<KeyName2>":{"long":1234}}` |
| `cedarJson` | string | no | sensitive | A Cedar JSON string representation of the context needed to successfully evaluate an authorization request.<br>Example: `{"cedarJson":"{\"<KeyName1>\": true, \"<KeyName2>\": 1234}" }` |

### Decision

- Kind: enum

| Value | Description |
|---|---|
| `ALLOW` |  |
| `DENY` |  |

### DeletionMode

- Kind: enum
- The deletion mode for a resource. The valid values are:<br>- SoftDelete – The resource enters the `PendingDeletion` state. This is the default behavior.<br>- HardDelete – The resource is immediately deleted, bypassing the `PendingDeletion` state.

| Value | Description |
|---|---|
| `SoftDelete` |  |
| `HardDelete` |  |

### DeletionProtection

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### DeterminingPolicyItem

- Kind: structure
- Contains information about one of the policies that determined an authorization decision.<br>This data type is used as an element in a response parameter for the [IsAuthorized](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_IsAuthorized.html), [BatchIsAuthorized](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_BatchIsAuthorized.html), and [IsAuthorizedWithToken](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_IsAuthorizedWithToken.html) operations.<br>Example: `"determiningPolicies":[{"policyId":"SPEXAMPLEabcdefg111111"}]`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The Id of a policy that determined to an authorization decision.<br>Example: `"policyId":"SPEXAMPLEabcdefg111111"` |

### EncryptionSettings

- Kind: union
- A structure that contains the encryption configuration for the policy store and child resources.<br>This data type is used as a request parameter in the [CreatePolicyStore](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreatePolicyStore.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsEncryptionSettings` | [KmsEncryptionSettings](shapes-1.md#kmsencryptionsettings) | no |  | The KMS encryption settings for this policy store to encrypt data with. It will contain the customer-managed KMS key, and a user-defined encryption context. |
| `default` | unit | no |  | This is the default encryption setting. The policy store uses an Amazon Web Services owned key for encrypting data. |

### EncryptionState

- Kind: union
- A structure that contains the encryption configuration for the policy store and child resources.<br>This data type is used as a response parameter field for the [GetPolicyStore](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_GetPolicyStore.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsEncryptionState` | [KmsEncryptionState](shapes-1.md#kmsencryptionstate) | no |  | The KMS encryption settings currently configured for this policy store to encrypt data with. It contains the customer-managed KMS key, and a user-defined encryption context. |
| `default` | unit | no |  | This is the default encryption state. The policy store is encrypted using an Amazon Web Services owned key. |

### EntitiesDefinition

- Kind: union
- Contains the list of entities to be considered during an authorization request. This includes all principals, resources, and actions required to successfully evaluate the request.<br>This data type is used as a field in the response parameter for the [IsAuthorized](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_IsAuthorized.html) and [IsAuthorizedWithToken](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_IsAuthorizedWithToken.html) operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entityList` | list<[EntityItem](shapes-1.md#entityitem)> | no |  | An array of entities that are needed to successfully evaluate an authorization request. Each entity in this array must include an identifier for the entity, the attributes of the entity, and a list of any parent entities.<br>Note:<br>If you include multiple entities with the same `identifier`, only the last one is processed in the request. |
| `cedarJson` | string | no | sensitive | A Cedar JSON string representation of the entities needed to successfully evaluate an authorization request.<br>Example: `{"cedarJson": "[{\"uid\":{\"type\":\"Photo\",\"id\":\"VacationPhoto94.jpg\"},\"attrs\":{\"accessLevel\":\"public\"},\"parents\":[]}]"}` |

### EntityIdentifier

- Kind: structure
- Contains the identifier of an entity, including its ID and type.<br>This data type is used as a request parameter for [IsAuthorized](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_IsAuthorized.html) operation, and as a response parameter for the [CreatePolicy](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreatePolicy.html), [GetPolicy](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_GetPolicy.html), and [UpdatePolicy](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_UpdatePolicy.html) operations.<br>Example: `{"entityId":"string","entityType":"string"}`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entityType` | string | yes | length 1..200; pattern `^.*$`; sensitive | The type of an entity.<br>Example: `"entityType":"typeName"` |
| `entityId` | string | yes | length 1..612; pattern `^.*$`; sensitive | The identifier of an entity.<br>`"entityId":"identifier"` |

### EntityItem

- Kind: structure
- Contains information about an entity that can be referenced in a Cedar policy.<br>This data type is used as one of the fields in the [EntitiesDefinition](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_EntitiesDefinition.html) structure.<br>`{ "identifier": { "entityType": "Photo", "entityId": "VacationPhoto94.jpg" }, "attributes": {}, "parents": [ { "entityType": "Album", "entityId": "alice_folder" } ] }`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | [EntityIdentifier](shapes-1.md#entityidentifier) | yes |  | The identifier of the entity. |
| `attributes` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | A list of attributes for the entity. |
| `parents` | list<[EntityIdentifier](shapes-1.md#entityidentifier)> | no |  | The parent entities in the hierarchy that contains the entity. A principal or resource entity can be defined with at most 99 transitive parents per authorization request.<br>A transitive parent is an entity in the hierarchy of entities including all direct parents, and parents of parents. For example, a user can be a member of 91 groups if one of those groups is a member of eight groups, for a total of 100: one entity, 91 entity parents, and eight parents of parents. |
| `tags` | map<string, [CedarTagValue](shapes-1.md#cedartagvalue)> | no |  | A list of cedar tags for the entity. |

### EntityReference

- Kind: union
- Contains information about a principal or resource that can be referenced in a Cedar policy.<br>This data type is used as part of the [PolicyFilter](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_PolicyFilter.html) structure that is used as a request parameter for the [ListPolicies](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicies.html) operation..

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `unspecified` | boolean | no |  | Used to indicate that a principal or resource is not specified. This can be used to search for policies that are not associated with a specific principal or resource. |
| `identifier` | [EntityIdentifier](shapes-1.md#entityidentifier) | no |  | The identifier of the entity. It can consist of either an EntityType and EntityId, a principal, or a resource. |

### EvaluationErrorItem

- Kind: structure
- Contains a description of an evaluation error.<br>This data type is a response parameter of the [IsAuthorized](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_IsAuthorized.html), [BatchIsAuthorized](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_BatchIsAuthorized.html), and [IsAuthorizedWithToken](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_IsAuthorizedWithToken.html) operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorDescription` | string | yes |  | The error description. |

### IdentitySourceDetails

- Kind: structure
- Deprecated: This shape has been replaced by ConfigurationDetail
- A structure that contains configuration of the identity source.<br>This data type was a response parameter for the [GetIdentitySource](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_GetIdentitySource.html) operation. Replaced by [ConfigurationDetail](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ConfigurationDetail.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientIds` | list<string> | no | length 0..1000; deprecated: This attribute has been replaced by configuration.cognitoUserPoolConfiguration.clientIds | The application client IDs associated with the specified Amazon Cognito user pool that are enabled for this identity source. |
| `userPoolArn` | string | no | length 1..255; pattern `^arn:[a-zA-Z0-9-]+:cognito-idp:(([a-zA-Z0-9-]+:\d{12}:userpool/[\w-]+_[0-9a-zA-Z]+))$`; deprecated: This attribute has been replaced by configuration.cognitoUserPoolConfiguration.userPoolArn | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the Amazon Cognito user pool whose identities are accessible to this Verified Permissions policy store. |
| `discoveryUrl` | string | no | length 1..2048; pattern `^https://.*$`; deprecated: This attribute has been replaced by configuration.cognitoUserPoolConfiguration.issuer | The well-known URL that points to this user pool's OIDC discovery endpoint. This is a URL string in the following format. This URL replaces the placeholders for both the Amazon Web Services Region and the user pool identifier with those appropriate for this user pool.<br>`https://cognito-idp.<region>.amazonaws.com/<user-pool-id>/.well-known/openid-configuration` |
| `openIdIssuer` | [OpenIdIssuer](shapes-1.md#openidissuer) | no | deprecated: This attribute has been replaced by configuration | A string that identifies the type of OIDC service represented by this identity source.<br>At this time, the only valid value is `cognito`. |

### IdentitySourceFilter

- Kind: structure
- A structure that defines characteristics of an identity source that you can use to filter.<br>This data type is a request parameter for the [ListIdentityStores](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListIdentityStores.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principalEntityType` | string | no | length 1..200; pattern `^.*$`; sensitive | The Cedar entity type of the principals returned by the identity provider (IdP) associated with this identity source. |

### IdentitySourceItem

- Kind: structure
- A structure that defines an identity source.<br>This data type is a response parameter to the [ListIdentitySources](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListIdentitySources.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createdDate` | timestamp | yes |  | The date and time the identity source was originally created. |
| `details` | [IdentitySourceItemDetails](shapes-1.md#identitysourceitemdetails) | no | deprecated: This attribute has been replaced by configuration.cognitoUserPoolConfiguration | A structure that contains the details of the associated identity provider (IdP). |
| `identitySourceId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-]*$` | The unique identifier of the identity source. |
| `lastUpdatedDate` | timestamp | yes |  | The date and time the identity source was most recently updated. |
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The identifier of the policy store that contains the identity source. |
| `principalEntityType` | string | yes | length 1..200; pattern `^.*$`; sensitive | The Cedar entity type of the principals returned from the IdP associated with this identity source. |
| `configuration` | [ConfigurationItem](shapes-1.md#configurationitem) | no |  | Contains configuration information about an identity source. |

### IdentitySourceItemDetails

- Kind: structure
- Deprecated: This shape has been replaced by ConfigurationItem
- A structure that contains configuration of the identity source.<br>This data type was a response parameter for the [ListIdentitySources](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListIdentitySources.html) operation. Replaced by [ConfigurationItem](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ConfigurationItem.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientIds` | list<string> | no | length 0..1000; deprecated: This attribute has been replaced by configuration.cognitoUserPoolConfiguration.clientIds | The application client IDs associated with the specified Amazon Cognito user pool that are enabled for this identity source. |
| `userPoolArn` | string | no | length 1..255; pattern `^arn:[a-zA-Z0-9-]+:cognito-idp:(([a-zA-Z0-9-]+:\d{12}:userpool/[\w-]+_[0-9a-zA-Z]+))$`; deprecated: This attribute has been replaced by configuration.cognitoUserPoolConfiguration.userPoolArn | The Amazon Cognito user pool whose identities are accessible to this Verified Permissions policy store. |
| `discoveryUrl` | string | no | length 1..2048; pattern `^https://.*$`; deprecated: This attribute has been replaced by configuration.cognitoUserPoolConfiguration.issuer | The well-known URL that points to this user pool's OIDC discovery endpoint. This is a URL string in the following format. This URL replaces the placeholders for both the Amazon Web Services Region and the user pool identifier with those appropriate for this user pool.<br>`https://cognito-idp.<region>.amazonaws.com/<user-pool-id>/.well-known/openid-configuration` |
| `openIdIssuer` | [OpenIdIssuer](shapes-1.md#openidissuer) | no | deprecated: This attribute has been replaced by configuration | A string that identifies the type of OIDC service represented by this identity source.<br>At this time, the only valid value is `cognito`. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request failed because of an internal error. Try your request again later

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### InvalidStateException

- Kind: structure (error, client, HTTP 406)
- The policy store can't be deleted because deletion protection is enabled. To delete this policy store, disable deletion protection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### KmsEncryptionSettings

- Kind: structure
- A structure that contains the KMS encryption configuration for the policy store. The encryption settings determine what customer-managed KMS key will be used to encrypt all resources within the policy store, and any user-defined context key-value pairs to append during encryption processes.<br>This data type is used as a field that is part of the [EncryptionSettings](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_EncryptionSettings.html) type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | pattern `^[a-zA-Z0-9:/_-]+$` | The customer-managed KMS key [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html), alias or ID to be used for encryption processes.<br>Users can provide the full KMS key ARN, a KMS key alias, or a KMS key ID, but it will be mapped to the full KMS key ARN after policy store creation, and referenced when encrypting child resources. |
| `encryptionContext` | map<string, string> | no | length ..8192 | User-defined, additional context to be added to encryption processes. |

### KmsEncryptionState

- Kind: structure
- A structure that contains the KMS encryption configuration for the policy store. The encryption state shows what customer-managed KMS key is being used to encrypt all resources within the policy store, and any user-defined context key-value pairs added during encryption processes.<br>This data type is used as a field that is part of the [EncryptionState](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_EncryptionState.html) type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | pattern `^[a-zA-Z0-9:/_-]+$` | The customer-managed KMS key [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) being used for encryption processes. |
| `encryptionContext` | map<string, string> | yes | length ..8192 | User-defined, additional context added to encryption processes. |

### OpenIdConnectAccessTokenConfiguration

- Kind: structure
- The configuration of an OpenID Connect (OIDC) identity source for handling access token claims. Contains the claim that you want to identify as the principal in an authorization request, and the values of the `aud` claim, or audiences, that you want to accept.<br>This data type is part of a [OpenIdConnectTokenSelection](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_OpenIdConnectTokenSelection.html) structure, which is a parameter of [CreateIdentitySource](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreateIdentitySource.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principalIdClaim` | string | no | length 1..; model default `"sub"`; sensitive | The claim that determines the principal in OIDC access tokens. For example, `sub`. |
| `audiences` | list<string> | no | length 1..255 | The access token `aud` claim values that you want to accept in your policy store. For example, `https://myapp.example.com, https://myapp2.example.com`. |

### OpenIdConnectAccessTokenConfigurationDetail

- Kind: structure
- The configuration of an OpenID Connect (OIDC) identity source for handling access token claims. Contains the claim that you want to identify as the principal in an authorization request, and the values of the `aud` claim, or audiences, that you want to accept.<br>This data type is part of a [OpenIdConnectTokenSelectionDetail](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_OpenIdConnectTokenSelectionDetail.html) structure, which is a parameter of [GetIdentitySource](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_GetIdentitySource.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principalIdClaim` | string | no | length 1..; model default `"sub"`; sensitive | The claim that determines the principal in OIDC access tokens. For example, `sub`. |
| `audiences` | list<string> | no | length 1..255 | The access token `aud` claim values that you want to accept in your policy store. For example, `https://myapp.example.com, https://myapp2.example.com`. |

### OpenIdConnectAccessTokenConfigurationItem

- Kind: structure
- The configuration of an OpenID Connect (OIDC) identity source for handling access token claims. Contains the claim that you want to identify as the principal in an authorization request, and the values of the `aud` claim, or audiences, that you want to accept.<br>This data type is part of a [OpenIdConnectTokenSelectionItem](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_OpenIdConnectTokenSelectionItem.html) structure, which is a parameter of [ListIdentitySources](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListIdentitySources.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principalIdClaim` | string | no | length 1..; model default `"sub"`; sensitive | The claim that determines the principal in OIDC access tokens. For example, `sub`. |
| `audiences` | list<string> | no | length 1..255 | The access token `aud` claim values that you want to accept in your policy store. For example, `https://myapp.example.com, https://myapp2.example.com`. |

### OpenIdConnectConfiguration

- Kind: structure
- Contains configuration details of an OpenID Connect (OIDC) identity provider, or identity source, that Verified Permissions can use to generate entities from authenticated identities. It specifies the issuer URL, token type that you want to use, and policy store entity details.<br>This data type is part of a [Configuration](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_Configuration.html) structure, which is a parameter to [CreateIdentitySource](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreateIdentitySource.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `issuer` | string | yes | length 1..2048; pattern `^https://.*$` | The issuer URL of an OIDC identity provider. This URL must have an OIDC discovery endpoint at the path `.well-known/openid-configuration`. |
| `entityIdPrefix` | string | no | length 1..100; sensitive | A descriptive string that you want to prefix to user entities from your OIDC identity provider. For example, if you set an `entityIdPrefix` of `MyOIDCProvider`, you can reference principals in your policies in the format `MyCorp::User::MyOIDCProvider\|Carlos`. |
| `groupConfiguration` | [OpenIdConnectGroupConfiguration](shapes-1.md#openidconnectgroupconfiguration) | no |  | The claim in OIDC identity provider tokens that indicates a user's group membership, and the entity type that you want to map it to. For example, this object can map the contents of a `groups` claim to `MyCorp::UserGroup`. |
| `tokenSelection` | [OpenIdConnectTokenSelection](shapes-1.md#openidconnecttokenselection) | yes |  | The token type that you want to process from your OIDC identity provider. Your policy store can process either identity (ID) or access tokens from a given OIDC identity source. |

### OpenIdConnectConfigurationDetail

- Kind: structure
- Contains configuration details of an OpenID Connect (OIDC) identity provider, or identity source, that Verified Permissions can use to generate entities from authenticated identities. It specifies the issuer URL, token type that you want to use, and policy store entity details.<br>This data type is part of a [ConfigurationDetail](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ConfigurationDetail.html) structure, which is a parameter to [GetIdentitySource](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_GetIdentitySource.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `issuer` | string | yes | length 1..2048; pattern `^https://.*$` | The issuer URL of an OIDC identity provider. This URL must have an OIDC discovery endpoint at the path `.well-known/openid-configuration`. |
| `entityIdPrefix` | string | no | length 1..100; sensitive | A descriptive string that you want to prefix to user entities from your OIDC identity provider. For example, if you set an `entityIdPrefix` of `MyOIDCProvider`, you can reference principals in your policies in the format `MyCorp::User::MyOIDCProvider\|Carlos`. |
| `groupConfiguration` | [OpenIdConnectGroupConfigurationDetail](shapes-1.md#openidconnectgroupconfigurationdetail) | no |  | The claim in OIDC identity provider tokens that indicates a user's group membership, and the entity type that you want to map it to. For example, this object can map the contents of a `groups` claim to `MyCorp::UserGroup`. |
| `tokenSelection` | [OpenIdConnectTokenSelectionDetail](shapes-1.md#openidconnecttokenselectiondetail) | yes |  | The token type that you want to process from your OIDC identity provider. Your policy store can process either identity (ID) or access tokens from a given OIDC identity source. |

### OpenIdConnectConfigurationItem

- Kind: structure
- Contains configuration details of an OpenID Connect (OIDC) identity provider, or identity source, that Verified Permissions can use to generate entities from authenticated identities. It specifies the issuer URL, token type that you want to use, and policy store entity details.<br>This data type is part of a [ConfigurationItem](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ConfigurationDetail.html) structure, which is a parameter to [ListIdentitySources](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListIdentitySources.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `issuer` | string | yes | length 1..2048; pattern `^https://.*$` | The issuer URL of an OIDC identity provider. This URL must have an OIDC discovery endpoint at the path `.well-known/openid-configuration`. |
| `entityIdPrefix` | string | no | length 1..100; sensitive | A descriptive string that you want to prefix to user entities from your OIDC identity provider. For example, if you set an `entityIdPrefix` of `MyOIDCProvider`, you can reference principals in your policies in the format `MyCorp::User::MyOIDCProvider\|Carlos`. |
| `groupConfiguration` | [OpenIdConnectGroupConfigurationItem](shapes-1.md#openidconnectgroupconfigurationitem) | no |  | The claim in OIDC identity provider tokens that indicates a user's group membership, and the entity type that you want to map it to. For example, this object can map the contents of a `groups` claim to `MyCorp::UserGroup`. |
| `tokenSelection` | [OpenIdConnectTokenSelectionItem](shapes-1.md#openidconnecttokenselectionitem) | yes |  | The token type that you want to process from your OIDC identity provider. Your policy store can process either identity (ID) or access tokens from a given OIDC identity source. |

### OpenIdConnectGroupConfiguration

- Kind: structure
- The claim in OIDC identity provider tokens that indicates a user's group membership, and the entity type that you want to map it to. For example, this object can map the contents of a `groups` claim to `MyCorp::UserGroup`.<br>This data type is part of a [OpenIdConnectConfiguration](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_OpenIdConnectConfiguration.html) structure, which is a parameter of [CreateIdentitySource](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreateIdentitySource.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupClaim` | string | yes | length 1..; sensitive | The token claim that you want Verified Permissions to interpret as group membership. For example, `groups`. |
| `groupEntityType` | string | yes | length 1..200; pattern `^([_a-zA-Z][_a-zA-Z0-9]*::)*[_a-zA-Z][_a-zA-Z0-9]*$`; sensitive | The policy store entity type that you want to map your users' group claim to. For example, `MyCorp::UserGroup`. A group entity type is an entity that can have a user entity type as a member. |

### OpenIdConnectGroupConfigurationDetail

- Kind: structure
- The claim in OIDC identity provider tokens that indicates a user's group membership, and the entity type that you want to map it to. For example, this object can map the contents of a `groups` claim to `MyCorp::UserGroup`.<br>This data type is part of a [OpenIdConnectConfigurationDetail](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_OpenIdConnectConfigurationDetail.html) structure, which is a parameter of [GetIdentitySource](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_GetIdentitySource.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupClaim` | string | yes | length 1..; sensitive | The token claim that you want Verified Permissions to interpret as group membership. For example, `groups`. |
| `groupEntityType` | string | yes | length 1..200; pattern `^([_a-zA-Z][_a-zA-Z0-9]*::)*[_a-zA-Z][_a-zA-Z0-9]*$`; sensitive | The policy store entity type that you want to map your users' group claim to. For example, `MyCorp::UserGroup`. A group entity type is an entity that can have a user entity type as a member. |

### OpenIdConnectGroupConfigurationItem

- Kind: structure
- The claim in OIDC identity provider tokens that indicates a user's group membership, and the entity type that you want to map it to. For example, this object can map the contents of a `groups` claim to `MyCorp::UserGroup`.<br>This data type is part of a [OpenIdConnectConfigurationItem](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_OpenIdConnectConfigurationItem.html) structure, which is a parameter of [ListIdentitySourcea](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListIdentitySources.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupClaim` | string | yes | length 1..; sensitive | The token claim that you want Verified Permissions to interpret as group membership. For example, `groups`. |
| `groupEntityType` | string | yes | length 1..200; pattern `^([_a-zA-Z][_a-zA-Z0-9]*::)*[_a-zA-Z][_a-zA-Z0-9]*$`; sensitive | The policy store entity type that you want to map your users' group claim to. For example, `MyCorp::UserGroup`. A group entity type is an entity that can have a user entity type as a member. |

### OpenIdConnectIdentityTokenConfiguration

- Kind: structure
- The configuration of an OpenID Connect (OIDC) identity source for handling identity (ID) token claims. Contains the claim that you want to identify as the principal in an authorization request, and the values of the `aud` claim, or audiences, that you want to accept.<br>This data type is part of a [OpenIdConnectTokenSelection](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_OpenIdConnectTokenSelection.html) structure, which is a parameter of [CreateIdentitySource](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreateIdentitySource.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principalIdClaim` | string | no | length 1..; model default `"sub"`; sensitive | The claim that determines the principal in OIDC access tokens. For example, `sub`. |
| `clientIds` | list<string> | no | length 0..1000 | The ID token audience, or client ID, claim values that you want to accept in your policy store from an OIDC identity provider. For example, `1example23456789, 2example10111213`. |

### OpenIdConnectIdentityTokenConfigurationDetail

- Kind: structure
- The configuration of an OpenID Connect (OIDC) identity source for handling identity (ID) token claims. Contains the claim that you want to identify as the principal in an authorization request, and the values of the `aud` claim, or audiences, that you want to accept.<br>This data type is part of a [OpenIdConnectTokenSelectionDetail](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_OpenIdConnectTokenSelectionDetail.html) structure, which is a parameter of [GetIdentitySource](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_GetIdentitySource.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principalIdClaim` | string | no | length 1..; model default `"sub"`; sensitive | The claim that determines the principal in OIDC access tokens. For example, `sub`. |
| `clientIds` | list<string> | no | length 0..1000 | The ID token audience, or client ID, claim values that you want to accept in your policy store from an OIDC identity provider. For example, `1example23456789, 2example10111213`. |

### OpenIdConnectIdentityTokenConfigurationItem

- Kind: structure
- The configuration of an OpenID Connect (OIDC) identity source for handling identity (ID) token claims. Contains the claim that you want to identify as the principal in an authorization request, and the values of the `aud` claim, or audiences, that you want to accept.<br>This data type is part of a [OpenIdConnectTokenSelectionItem](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_OpenIdConnectTokenSelectionItem.html) structure, which is a parameter of [ListIdentitySources](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListIdentitySources.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principalIdClaim` | string | no | length 1..; model default `"sub"`; sensitive | The claim that determines the principal in OIDC access tokens. For example, `sub`. |
| `clientIds` | list<string> | no | length 0..1000 | The ID token audience, or client ID, claim values that you want to accept in your policy store from an OIDC identity provider. For example, `1example23456789, 2example10111213`. |

### OpenIdConnectTokenSelection

- Kind: union
- The token type that you want to process from your OIDC identity provider. Your policy store can process either identity (ID) or access tokens from a given OIDC identity source.<br>This data type is part of a [OpenIdConnectConfiguration](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_OpenIdConnectConfiguration.html) structure, which is a parameter of [CreateIdentitySource](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreateIdentitySource.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessTokenOnly` | [OpenIdConnectAccessTokenConfiguration](shapes-1.md#openidconnectaccesstokenconfiguration) | no |  | The OIDC configuration for processing access tokens. Contains allowed audience claims, for example `https://auth.example.com`, and the claim that you want to map to the principal, for example `sub`. |
| `identityTokenOnly` | [OpenIdConnectIdentityTokenConfiguration](shapes-1.md#openidconnectidentitytokenconfiguration) | no |  | The OIDC configuration for processing identity (ID) tokens. Contains allowed client ID claims, for example `1example23456789`, and the claim that you want to map to the principal, for example `sub`. |

### OpenIdConnectTokenSelectionDetail

- Kind: union
- The token type that you want to process from your OIDC identity provider. Your policy store can process either identity (ID) or access tokens from a given OIDC identity source.<br>This data type is part of a [OpenIdConnectConfigurationDetail](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_OpenIdConnectConfigurationDetail.html) structure, which is a parameter of [GetIdentitySource](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_GetIdentitySource.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessTokenOnly` | [OpenIdConnectAccessTokenConfigurationDetail](shapes-1.md#openidconnectaccesstokenconfigurationdetail) | no |  | The OIDC configuration for processing access tokens. Contains allowed audience claims, for example `https://auth.example.com`, and the claim that you want to map to the principal, for example `sub`. |
| `identityTokenOnly` | [OpenIdConnectIdentityTokenConfigurationDetail](shapes-1.md#openidconnectidentitytokenconfigurationdetail) | no |  | The OIDC configuration for processing identity (ID) tokens. Contains allowed client ID claims, for example `1example23456789`, and the claim that you want to map to the principal, for example `sub`. |

### OpenIdConnectTokenSelectionItem

- Kind: union
- The token type that you want to process from your OIDC identity provider. Your policy store can process either identity (ID) or access tokens from a given OIDC identity source.<br>This data type is part of a [OpenIdConnectConfigurationItem](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_OpenIdConnectConfigurationItem.html) structure, which is a parameter of [ListIdentitySources](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListIdentitySources.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessTokenOnly` | [OpenIdConnectAccessTokenConfigurationItem](shapes-1.md#openidconnectaccesstokenconfigurationitem) | no |  | The OIDC configuration for processing access tokens. Contains allowed audience claims, for example `https://auth.example.com`, and the claim that you want to map to the principal, for example `sub`. |
| `identityTokenOnly` | [OpenIdConnectIdentityTokenConfigurationItem](shapes-1.md#openidconnectidentitytokenconfigurationitem) | no |  | The OIDC configuration for processing identity (ID) tokens. Contains allowed client ID claims, for example `1example23456789`, and the claim that you want to map to the principal, for example `sub`. |

### OpenIdIssuer

- Kind: enum

| Value | Description |
|---|---|
| `COGNITO` |  |

### PolicyDefinition

- Kind: union
- A structure that contains the details for a Cedar policy definition. It includes the policy type, a description, and a policy body. This is a top level data type used to create a policy.<br>This data type is used as a request parameter for the [CreatePolicy](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreatePolicy.html) operation. This structure must always have either an `static` or a `templateLinked` element.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `static` | [StaticPolicyDefinition](shapes-1.md#staticpolicydefinition) | no |  | A structure that describes a static policy. An static policy doesn't use a template or allow placeholders for entities. |
| `templateLinked` | [TemplateLinkedPolicyDefinition](shapes-1.md#templatelinkedpolicydefinition) | no |  | A structure that describes a policy that was instantiated from a template. The template can specify placeholders for `principal` and `resource`. When you use [CreatePolicy](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreatePolicy.html) to create a policy from a template, you specify the exact principal and resource to use for the instantiated policy. |

### PolicyDefinitionDetail

- Kind: union
- A structure that describes a policy definition. It must always have either an `static` or a `templateLinked` element.<br>This data type is used as a response parameter for the [GetPolicy](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_GetPolicy.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `static` | [StaticPolicyDefinitionDetail](shapes-1.md#staticpolicydefinitiondetail) | no |  | Information about a static policy that wasn't created with a policy template. |
| `templateLinked` | [TemplateLinkedPolicyDefinitionDetail](shapes-1.md#templatelinkedpolicydefinitiondetail) | no |  | Information about a template-linked policy that was created by instantiating a policy template. |

### PolicyDefinitionItem

- Kind: union
- A structure that describes a [PolicyDefinintion](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_PolicyDefinintion.html). It will always have either an `StaticPolicy` or a `TemplateLinkedPolicy` element.<br>This data type is used as a response parameter for the [CreatePolicy](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreatePolicy.html) and [ListPolicies](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicies.html) operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `static` | [StaticPolicyDefinitionItem](shapes-1.md#staticpolicydefinitionitem) | no |  | Information about a static policy that wasn't created with a policy template. |
| `templateLinked` | [TemplateLinkedPolicyDefinitionItem](shapes-1.md#templatelinkedpolicydefinitionitem) | no |  | Information about a template-linked policy that was created by instantiating a policy template. |

### PolicyEffect

- Kind: enum

| Value | Description |
|---|---|
| `Permit` |  |
| `Forbid` |  |

### PolicyFilter

- Kind: structure
- Contains information about a filter to refine policies returned in a query.<br>This data type is used as a response parameter for the [ListPolicies](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicies.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principal` | [EntityReference](shapes-1.md#entityreference) | no |  | Filters the output to only policies that reference the specified principal. |
| `resource` | [EntityReference](shapes-1.md#entityreference) | no |  | Filters the output to only policies that reference the specified resource. |
| `policyType` | [PolicyType](shapes-1.md#policytype) | no |  | Filters the output to only policies of the specified type. |
| `policyTemplateId` | string | no | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Filters the output to only template-linked policies that were instantiated from the specified policy template. |

### PolicyItem

- Kind: structure
- Contains information about a policy.<br>This data type is used as a response parameter for the [ListPolicies](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicies.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The identifier of the policy store where the policy you want information about is stored. |
| `policyId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The identifier of the policy you want information about. |
| `policyType` | [PolicyType](shapes-1.md#policytype) | yes |  | The type of the policy. This is one of the following values:<br>- `STATIC`<br>- `TEMPLATE_LINKED` |
| `principal` | [EntityIdentifier](shapes-1.md#entityidentifier) | no |  | The principal associated with the policy. |
| `resource` | [EntityIdentifier](shapes-1.md#entityidentifier) | no |  | The resource associated with the policy. |
| `actions` | list<[ActionIdentifier](shapes-1.md#actionidentifier)> | no |  | The action that a policy permits or forbids. For example, `{"actions": [{"actionId": "ViewPhoto", "actionType": "PhotoFlash::Action"}, {"actionId": "SharePhoto", "actionType": "PhotoFlash::Action"}]}`. |
| `definition` | [PolicyDefinitionItem](shapes-1.md#policydefinitionitem) | yes |  | The policy definition of an item in the list of policies returned. |
| `createdDate` | timestamp | yes |  | The date and time the policy was created. |
| `lastUpdatedDate` | timestamp | yes |  | The date and time the policy was most recently updated. |
| `effect` | [PolicyEffect](shapes-1.md#policyeffect) | no |  | The effect of the decision that a policy returns to an authorization request. For example, `"effect": "Permit"`. |
| `name` | string | no | length 0..150; pattern `^[a-zA-Z0-9-/_]*$` | The name of the policy, if one was assigned when the policy was created or last updated. |

### PolicyStoreAliasFilter

- Kind: structure
- Contains filters for the `ListPolicyStoreAliases` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | no | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The ID of the policy store to filter by. Only policy store aliases associated with this policy store are returned. |

### PolicyStoreAliasItem

- Kind: structure
- Contains information about a policy store alias.<br>This data type is used as a response parameter for the [ListPolicyStoreAliases](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `aliasName` | string | yes | length 0..150; pattern `^[a-zA-Z0-9-/_]*$` | The name of the policy store alias. |
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The ID of the policy store associated with the alias. |
| `aliasArn` | string | yes | length 1..2500; pattern `^arn:[^:]*:[^:]*:[^:]*:[^:]*:.*$` | The Amazon Resource Name (ARN) of the policy store alias. |
| `createdAt` | timestamp | yes |  | The date and time the policy store alias was created. |
| `state` | [AliasState](shapes-1.md#aliasstate) | yes |  | The state of the policy store alias. Policy Store Aliases in the Active state can be used normally. When a policy store alias is deleted, it enters the PendingDeletion state. Policy Store Aliases in the PendingDeletion state cannot be used, and creating a policy store alias with the same alias name will fail. |

### PolicyStoreItem

- Kind: structure
- Contains information about a policy store.<br>This data type is used as a response parameter for the [ListPolicyStores](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStores.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The unique identifier of the policy store. |
| `arn` | string | yes | length 1..2500; pattern `^arn:[^:]*:[^:]*:[^:]*:[^:]*:.*$` | The Amazon Resource Name (ARN) of the policy store. |
| `createdDate` | timestamp | yes |  | The date and time the policy was created. |
| `lastUpdatedDate` | timestamp | no |  | The date and time the policy store was most recently updated. |
| `description` | string | no | length 0..150; sensitive | Descriptive text that you can provide to help with identification of the current policy store. |

### PolicyTemplateItem

- Kind: structure
- Contains details about a policy template<br>This data type is used as a response parameter for the [ListPolicyTemplates](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyTemplates.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The unique identifier of the policy store that contains the template. |
| `policyTemplateId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The unique identifier of the policy template. |
| `description` | string | no | length 0..150; sensitive | The description attached to the policy template. |
| `createdDate` | timestamp | yes |  | The date and time that the policy template was created. |
| `lastUpdatedDate` | timestamp | yes |  | The date and time that the policy template was most recently updated. |
| `name` | string | no | length 0..150; pattern `^[a-zA-Z0-9-/_]*$` | The name of the policy template, if one was assigned when the policy template was created or last updated. |

### PolicyType

- Kind: enum

| Value | Description |
|---|---|
| `STATIC` |  |
| `TEMPLATE_LINKED` |  |

### ResourceConflict

- Kind: structure
- Contains information about a resource conflict.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceId` | string | yes |  | The unique identifier of the resource involved in a conflict. |
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) | yes |  | The type of the resource involved in a conflict. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The request failed because it references a resource that doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The unique ID of the resource referenced in the failed request. |
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) | yes |  | The resource type of the resource referenced in the failed request. |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `IDENTITY_SOURCE` |  |
| `POLICY_STORE` |  |
| `POLICY` |  |
| `POLICY_TEMPLATE` |  |
| `SCHEMA` |  |
| `POLICY_STORE_ALIAS` |  |

### SchemaDefinition

- Kind: union
- Contains a list of principal types, resource types, and actions that can be specified in policies stored in the same policy store. If the validation mode for the policy store is set to `STRICT`, then policies that can't be validated by this schema are rejected by Verified Permissions and can't be stored in the policy store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cedarJson` | string | no | length 1..; sensitive | A JSON string representation of the schema supported by applications that use this policy store. To delete the schema, run [PutSchema](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_PutSchema.html) with `{}` for this parameter. For more information, see [Policy store schema](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/schema.html) in the Amazon Verified Permissions User Guide. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request failed because it would cause a service quota to be exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | no |  | The unique ID of the resource referenced in the failed request. |
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) | yes |  | The resource type of the resource referenced in the failed request. |
| `serviceCode` | string | no |  | The code for the Amazon Web Services service that owns the quota. |
| `quotaCode` | string | no |  | The quota code recognized by the Amazon Web Services Service Quotas service. |

### StaticPolicyDefinition

- Kind: structure
- Contains information about a static policy.<br>This data type is used as a field that is part of the [PolicyDefinitionDetail](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_PolicyDefinitionDetail.html) type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no | length 0..150; sensitive | The description of the static policy. |
| `statement` | string | yes | length 1..; sensitive | The policy content of the static policy, written in the Cedar policy language. |

### StaticPolicyDefinitionDetail

- Kind: structure
- A structure that contains details about a static policy. It includes the description and policy body.<br>This data type is used within a [PolicyDefinition](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_PolicyDefinition.html) structure as part of a request parameter for the [CreatePolicy](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreatePolicy.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no | length 0..150; sensitive | A description of the static policy. |
| `statement` | string | yes | length 1..; sensitive | The content of the static policy written in the Cedar policy language. |

### StaticPolicyDefinitionItem

- Kind: structure
- A structure that contains details about a static policy. It includes the description and policy statement.<br>This data type is used within a [PolicyDefinition](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_PolicyDefinition.html) structure as part of a request parameter for the [CreatePolicy](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreatePolicy.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no | length 0..150; sensitive | A description of the static policy. |

### TemplateLinkedPolicyDefinition

- Kind: structure
- Contains information about a policy created by instantiating a policy template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyTemplateId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The unique identifier of the policy template used to create this policy. |
| `principal` | [EntityIdentifier](shapes-1.md#entityidentifier) | no |  | The principal associated with this template-linked policy. Verified Permissions substitutes this principal for the `?principal` placeholder in the policy template when it evaluates an authorization request. |
| `resource` | [EntityIdentifier](shapes-1.md#entityidentifier) | no |  | The resource associated with this template-linked policy. Verified Permissions substitutes this resource for the `?resource` placeholder in the policy template when it evaluates an authorization request. |

### TemplateLinkedPolicyDefinitionDetail

- Kind: structure
- Contains information about a policy that was created by instantiating a policy template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyTemplateId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The unique identifier of the policy template used to create this policy. |
| `principal` | [EntityIdentifier](shapes-1.md#entityidentifier) | no |  | The principal associated with this template-linked policy. Verified Permissions substitutes this principal for the `?principal` placeholder in the policy template when it evaluates an authorization request. |
| `resource` | [EntityIdentifier](shapes-1.md#entityidentifier) | no |  | The resource associated with this template-linked policy. Verified Permissions substitutes this resource for the `?resource` placeholder in the policy template when it evaluates an authorization request. |

### TemplateLinkedPolicyDefinitionItem

- Kind: structure
- Contains information about a policy created by instantiating a policy template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyTemplateId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The unique identifier of the policy template used to create this policy. |
| `principal` | [EntityIdentifier](shapes-1.md#entityidentifier) | no |  | The principal associated with this template-linked policy. Verified Permissions substitutes this principal for the `?principal` placeholder in the policy template when it evaluates an authorization request. |
| `resource` | [EntityIdentifier](shapes-1.md#entityidentifier) | no |  | The resource associated with this template-linked policy. Verified Permissions substitutes this resource for the `?resource` placeholder in the policy template when it evaluates an authorization request. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request failed because it exceeded a throttling quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `serviceCode` | string | no |  | The code for the Amazon Web Services service that owns the quota. |
| `quotaCode` | string | no |  | The quota code recognized by the Amazon Web Services Service Quotas service. |

### TooManyTagsException

- Kind: structure (error, client, HTTP 400)
- No more tags be added because the limit (50) has been reached. To add new tags, use `UntagResource` to remove existing tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `resourceName` | string | no | length 1..2048 |  |

### UpdateCognitoGroupConfiguration

- Kind: structure
- The user group entities from an Amazon Cognito user pool identity source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupEntityType` | string | yes | length 1..200; pattern `^([_a-zA-Z][_a-zA-Z0-9]*::)*[_a-zA-Z][_a-zA-Z0-9]*$`; sensitive | The name of the schema entity type that's mapped to the user pool group. Defaults to `AWS::CognitoGroup`. |

### UpdateCognitoUserPoolConfiguration

- Kind: structure
- Contains configuration details of a Amazon Cognito user pool for use with an identity source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userPoolArn` | string | yes | length 1..255; pattern `^arn:[a-zA-Z0-9-]+:cognito-idp:(([a-zA-Z0-9-]+:\d{12}:userpool/[\w-]+_[0-9a-zA-Z]+))$` | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the Amazon Cognito user pool associated with this identity source. |
| `clientIds` | list<string> | no | length 0..1000 | The client ID of an app client that is configured for the specified Amazon Cognito user pool. |
| `groupConfiguration` | [UpdateCognitoGroupConfiguration](shapes-1.md#updatecognitogroupconfiguration) | no |  | The configuration of the user groups from an Amazon Cognito user pool identity source. |

### UpdateConfiguration

- Kind: union
- Contains an update to replace the configuration in an existing identity source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cognitoUserPoolConfiguration` | [UpdateCognitoUserPoolConfiguration](shapes-1.md#updatecognitouserpoolconfiguration) | no |  | Contains configuration details of a Amazon Cognito user pool. |
| `openIdConnectConfiguration` | [UpdateOpenIdConnectConfiguration](shapes-1.md#updateopenidconnectconfiguration) | no |  | Contains configuration details of an OpenID Connect (OIDC) identity provider, or identity source, that Verified Permissions can use to generate entities from authenticated identities. It specifies the issuer URL, token type that you want to use, and policy store entity details. |

### UpdateOpenIdConnectAccessTokenConfiguration

- Kind: structure
- The configuration of an OpenID Connect (OIDC) identity source for handling access token claims. Contains the claim that you want to identify as the principal in an authorization request, and the values of the `aud` claim, or audiences, that you want to accept.<br>This data type is part of a [UpdateOpenIdConnectTokenSelection](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_UpdateOpenIdConnectTokenSelection.html) structure, which is a parameter to [UpdateIdentitySource](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_UpdateIdentitySource.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principalIdClaim` | string | no | length 1..; model default `"sub"`; sensitive | The claim that determines the principal in OIDC access tokens. For example, `sub`. |
| `audiences` | list<string> | no | length 1..255 | The access token `aud` claim values that you want to accept in your policy store. For example, `https://myapp.example.com, https://myapp2.example.com`. |

### UpdateOpenIdConnectConfiguration

- Kind: structure
- Contains configuration details of an OpenID Connect (OIDC) identity provider, or identity source, that Verified Permissions can use to generate entities from authenticated identities. It specifies the issuer URL, token type that you want to use, and policy store entity details.<br>This data type is part of a [UpdateConfiguration](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_UpdateConfiguration.html) structure, which is a parameter to [UpdateIdentitySource](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_UpdateIdentitySource.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `issuer` | string | yes | length 1..2048; pattern `^https://.*$` | The issuer URL of an OIDC identity provider. This URL must have an OIDC discovery endpoint at the path `.well-known/openid-configuration`. |
| `entityIdPrefix` | string | no | length 1..100; sensitive | A descriptive string that you want to prefix to user entities from your OIDC identity provider. For example, if you set an `entityIdPrefix` of `MyOIDCProvider`, you can reference principals in your policies in the format `MyCorp::User::MyOIDCProvider\|Carlos`. |
| `groupConfiguration` | [UpdateOpenIdConnectGroupConfiguration](shapes-1.md#updateopenidconnectgroupconfiguration) | no |  | The claim in OIDC identity provider tokens that indicates a user's group membership, and the entity type that you want to map it to. For example, this object can map the contents of a `groups` claim to `MyCorp::UserGroup`. |
| `tokenSelection` | [UpdateOpenIdConnectTokenSelection](shapes-1.md#updateopenidconnecttokenselection) | yes |  | The token type that you want to process from your OIDC identity provider. Your policy store can process either identity (ID) or access tokens from a given OIDC identity source. |

### UpdateOpenIdConnectGroupConfiguration

- Kind: structure
- The claim in OIDC identity provider tokens that indicates a user's group membership, and the entity type that you want to map it to. For example, this object can map the contents of a `groups` claim to `MyCorp::UserGroup`.<br>This data type is part of a [UpdateOpenIdConnectConfiguration](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_UpdateOpenIdConnectConfiguration.html) structure, which is a parameter to [UpdateIdentitySource](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_UpdateIdentitySource.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupClaim` | string | yes | length 1..; sensitive | The token claim that you want Verified Permissions to interpret as group membership. For example, `groups`. |
| `groupEntityType` | string | yes | length 1..200; pattern `^([_a-zA-Z][_a-zA-Z0-9]*::)*[_a-zA-Z][_a-zA-Z0-9]*$`; sensitive | The policy store entity type that you want to map your users' group claim to. For example, `MyCorp::UserGroup`. A group entity type is an entity that can have a user entity type as a member. |

### UpdateOpenIdConnectIdentityTokenConfiguration

- Kind: structure
- The configuration of an OpenID Connect (OIDC) identity source for handling identity (ID) token claims. Contains the claim that you want to identify as the principal in an authorization request, and the values of the `aud` claim, or audiences, that you want to accept.<br>This data type is part of a [UpdateOpenIdConnectTokenSelection](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_UpdateOpenIdConnectTokenSelection.html) structure, which is a parameter to [UpdateIdentitySource](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_UpdateIdentitySource.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principalIdClaim` | string | no | length 1..; model default `"sub"`; sensitive | The claim that determines the principal in OIDC access tokens. For example, `sub`. |
| `clientIds` | list<string> | no | length 0..1000 | The ID token audience, or client ID, claim values that you want to accept in your policy store from an OIDC identity provider. For example, `1example23456789, 2example10111213`. |

### UpdateOpenIdConnectTokenSelection

- Kind: union
- The token type that you want to process from your OIDC identity provider. Your policy store can process either identity (ID) or access tokens from a given OIDC identity source.<br>This data type is part of a [UpdateOpenIdConnectConfiguration](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_UpdateOpenIdConnectConfiguration.html) structure, which is a parameter to [UpdateIdentitySource](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_UpdateIdentitySource.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessTokenOnly` | [UpdateOpenIdConnectAccessTokenConfiguration](shapes-1.md#updateopenidconnectaccesstokenconfiguration) | no |  | The OIDC configuration for processing access tokens. Contains allowed audience claims, for example `https://auth.example.com`, and the claim that you want to map to the principal, for example `sub`. |
| `identityTokenOnly` | [UpdateOpenIdConnectIdentityTokenConfiguration](shapes-1.md#updateopenidconnectidentitytokenconfiguration) | no |  | The OIDC configuration for processing identity (ID) tokens. Contains allowed client ID claims, for example `1example23456789`, and the claim that you want to map to the principal, for example `sub`. |

### UpdatePolicyDefinition

- Kind: union
- Contains information about updates to be applied to a policy.<br>This data type is used as a request parameter in the [UpdatePolicy](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_UpdatePolicy.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `static` | [UpdateStaticPolicyDefinition](shapes-1.md#updatestaticpolicydefinition) | no |  | Contains details about the updates to be applied to a static policy. |

### UpdateStaticPolicyDefinition

- Kind: structure
- Contains information about an update to a static policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no | length 0..150; sensitive | Specifies the description to be added to or replaced on the static policy. |
| `statement` | string | yes | length 1..; sensitive | Specifies the Cedar policy language text to be added to or replaced on the static policy.<br>Important:<br>You can change only the following elements from the original content:<br>- The `action` referenced by the policy.<br>- Any conditional clauses, such as `when` or `unless` clauses.<br>You can't change the following elements:<br>- Changing from `StaticPolicy` to `TemplateLinkedPolicy`.<br>- The effect (`permit` or `forbid`) of the policy.<br>- The `principal` referenced by the policy.<br>- The `resource` referenced by the policy. |

### ValidationException

- Kind: structure (error, client)
- The request failed because one or more input parameters don't satisfy their constraint requirements. The output is provided as a list of fields and a reason for each field that isn't valid.<br>The possible reasons include the following:<br>- UnrecognizedEntityType<br>The policy includes an entity type that isn't found in the schema.<br>- UnrecognizedActionId<br>The policy includes an action id that isn't found in the schema.<br>- InvalidActionApplication<br>The policy includes an action that, according to the schema, doesn't support the specified principal and resource.<br>- UnexpectedType<br>The policy included an operand that isn't a valid type for the specified operation.<br>- IncompatibleTypes<br>The types of elements included in a `set`, or the types of expressions used in an `if...then...else` clause aren't compatible in this context.<br>- MissingAttribute<br>The policy attempts to access a record or entity attribute that isn't specified in the schema. Test for the existence of the attribute first before attempting to access its value. For more information, see the [has (presence of attribute test) operator](https://docs.cedarpolicy.com/policies/syntax-operators.html#has-presence-of-attribute-test) in the Cedar Policy Language Guide.<br>- UnsafeOptionalAttributeAccess<br>The policy attempts to access a record or entity attribute that is optional and isn't guaranteed to be present. Test for the existence of the attribute first before attempting to access its value. For more information, see the [has (presence of attribute test) operator](https://docs.cedarpolicy.com/policies/syntax-operators.html#has-presence-of-attribute-test) in the Cedar Policy Language Guide.<br>- ImpossiblePolicy<br>Cedar has determined that a policy condition always evaluates to false. If the policy is always false, it can never apply to any query, and so it can never affect an authorization decision.<br>- WrongNumberArguments<br>The policy references an extension type with the wrong number of arguments.<br>- FunctionArgumentValidationError<br>Cedar couldn't parse the argument passed to an extension type. For example, a string that is to be parsed as an IPv4 address can contain only digits and the period character.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The list of fields that aren't valid. |

### ValidationExceptionField

- Kind: structure
- Details about a field that failed policy validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes |  | The path to the specific element that Verified Permissions found to be not valid. |
| `message` | string | yes |  | Describes the policy validation error. |

### ValidationMode

- Kind: enum

| Value | Description |
|---|---|
| `OFF` |  |
| `STRICT` |  |

### ValidationSettings

- Kind: structure
- A structure that contains Cedar policy validation settings for the policy store. The validation mode determines which validation failures that Cedar considers serious enough to block acceptance of a new or edited static policy or policy template.<br>This data type is used as a request parameter in the [CreatePolicyStore](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreatePolicyStore.html) and [UpdatePolicyStore](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_UpdatePolicyStore.html) operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mode` | [ValidationMode](shapes-1.md#validationmode) | yes |  | The validation mode currently configured for this policy store. The valid values are:<br>- OFF – Neither Verified Permissions nor Cedar perform any validation on policies. No validation errors are reported by either service.<br>- STRICT – Requires a schema to be present in the policy store. Cedar performs validation on all submitted new or updated static policies and policy templates. Any that fail validation are rejected and Cedar doesn't store them in the policy store.<br>Important:<br>If `Mode=STRICT` and the policy store doesn't contain a schema, Verified Permissions rejects all static policies and policy templates because there is no schema to validate against.<br>To submit a static policy or policy template without a schema, you must turn off validation. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/verifiedpermissions/service/2021-12-01/verifiedpermissions-2021-12-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: the data type `IdentitySourceDetails` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This shape has been replaced by ConfigurationDetail").
- Deprecated: the data type `IdentitySourceItemDetails` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This shape has been replaced by ConfigurationItem").
- Deprecated: members of the data type `IdentitySourceDetails`: `clientIds` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This attribute has been replaced by configuration.cognitoUserPoolConfiguration.clientIds"); `userPoolArn` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This attribute has been replaced by configuration.cognitoUserPoolConfiguration.userPoolArn"); `discoveryUrl` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This attribute has been replaced by configuration.cognitoUserPoolConfiguration.issuer"); `openIdIssuer` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This attribute has been replaced by configuration").
- Deprecated: members of the data type `IdentitySourceItem`: `details` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This attribute has been replaced by configuration.cognitoUserPoolConfiguration").
- Deprecated: members of the data type `IdentitySourceItemDetails`: `clientIds` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This attribute has been replaced by configuration.cognitoUserPoolConfiguration.clientIds"); `userPoolArn` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This attribute has been replaced by configuration.cognitoUserPoolConfiguration.userPoolArn"); `discoveryUrl` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This attribute has been replaced by configuration.cognitoUserPoolConfiguration.issuer"); `openIdIssuer` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This attribute has been replaced by configuration").
- Adapted from the official docs: the `AttributeValue.ipaddr` example `{"ip": "192.168.1.100"}` uses the key `ip`, but `AttributeValue` is a union whose member for this value is `ipaddr`, and the examples of every other member of `AttributeValue` in the same model key the value by the member name (for example `{"boolean": ...}`, `{"decimal": ...}`, `{"long": 0}`); the example is shown as `{"ipaddr": "192.168.1.100"}`. The AWS Verified Permissions API Reference page https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_AttributeValue.html (retrieved 2026-12-15) repeats the model text, and no official example with an `ipaddr` key was found (API Reference, and the 68 pages of the Verified Permissions User Guide retrieved 2026-12-15)
- Adapted from the official docs: the `CedarTagValue.ipaddr` example `{"ip": "10.50.0.0/24"}` uses the key `ip`, but `CedarTagValue` is a union whose member for this value is `ipaddr`, and the examples of every other member of `CedarTagValue` in the same model key the value by the member name (for example `{"boolean": ...}`, `{"decimal": ...}`, `{"long": 0}`); the example is shown as `{"ipaddr": "10.50.0.0/24"}`. The AWS Verified Permissions API Reference page https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CedarTagValue.html (retrieved 2026-12-15) repeats the model text, and no official example with an `ipaddr` key was found (API Reference, and the 68 pages of the Verified Permissions User Guide retrieved 2026-12-15)
- Corrected from the official docs: the model documentation of `CognitoUserPoolConfiguration` says `"CognitoUserPoolConfiguration":{"UserPoolArn":"arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5","ClientIds": ["a1b2c3d4e5f6g7h8i9j0kalbmc"],...`; the JSON keys of the example are capitalized (`CognitoUserPoolConfiguration`, `UserPoolArn`, `ClientIds`), while the members are `cognitoUserPoolConfiguration` (of the configuration structure), `userPoolArn` and `clientIds`, as the member table of this page shows; the API Reference page for this data type repeats the model text. The AWS Verified Permissions API Reference (CreateIdentitySource, Example request) (https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreateIdentitySource.html, retrieved 2026-12-15) states "cognitoUserPoolConfiguration": { "userPoolArn": "arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5", "clientIds": ["a1b2c3d4e5f6g7h8i9j0kalbmc"],". The page shows the corrected text "The configuration for an identity source that represents a connection to an Amazon Cognito user pool used as an identity provider for Verified Permissions.<br>This data type part of a [Configuration](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_Configuration.html) structure that is used as a parameter to [CreateIdentitySource](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreateIdentitySource.html).<br>Example:`"cognitoUserPoolConfiguration":{"userPoolArn":"arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5","clientIds": ["a1b2c3d4e5f6g7h8i9j0kalbmc"],"groupConfiguration": {"groupEntityType": "MyCorp::Group"}}`" instead of the model text.
- Corrected from the official docs: the model documentation of `CognitoUserPoolConfiguration.userPoolArn` says `"UserPoolArn": "arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5"`; the JSON key of the example is capitalized, while the member is `userPoolArn`, as the API Reference example request writes it. The AWS Verified Permissions API Reference (CreateIdentitySource, Example request) (https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreateIdentitySource.html, retrieved 2026-12-15) states "cognitoUserPoolConfiguration": { "userPoolArn": "arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5", "clientIds": ["a1b2c3d4e5f6g7h8i9j0kalbmc"],". The table shows the corrected text "The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the Amazon Cognito user pool that contains the identities to be authorized.<br>Example: `"userPoolArn": "arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5"`" instead of the model text.
- Corrected from the official docs: the model documentation of `CognitoUserPoolConfiguration.clientIds` says `"ClientIds": ["&ExampleCogClientId;"]`; the JSON key of the example is capitalized, while the member is `clientIds`, as the API Reference example request writes it; the value `&ExampleCogClientId;` is an unexpanded documentation entity, not a client ID, so the client ID of that example request is shown instead. The AWS Verified Permissions API Reference (CreateIdentitySource, Example request) (https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreateIdentitySource.html, retrieved 2026-12-15) states "cognitoUserPoolConfiguration": { "userPoolArn": "arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5", "clientIds": ["a1b2c3d4e5f6g7h8i9j0kalbmc"],". The table shows the corrected text "The unique application client IDs that are associated with the specified Amazon Cognito user pool.<br>Example: `"clientIds": ["a1b2c3d4e5f6g7h8i9j0kalbmc"]`" instead of the model text.
- Corrected from the official docs: the model documentation of `CognitoUserPoolConfigurationDetail` says `"CognitoUserPoolConfiguration":{"UserPoolArn":"arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5","ClientIds": ["a1b2c3d4e5f6g7h8i9j0kalbmc"],...`; the JSON keys of the example are capitalized (`CognitoUserPoolConfiguration`, `UserPoolArn`, `ClientIds`), while the members are `cognitoUserPoolConfiguration` (of the configuration structure), `userPoolArn` and `clientIds`, as the member table of this page shows; the API Reference page for this data type repeats the model text. The AWS Verified Permissions API Reference (GetIdentitySource, Example response) (https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_GetIdentitySource.html, retrieved 2026-12-15) states "cognitoUserPoolConfiguration": { "userPoolArn": "arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5", "clientIds": [],". The page shows the corrected text "The configuration for an identity source that represents a connection to an Amazon Cognito user pool used as an identity provider for Verified Permissions.<br>This data type is used as a field that is part of an [ConfigurationDetail](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ConfigurationDetail.html) structure that is part of the response to [GetIdentitySource](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_GetIdentitySource.html).<br>Example:`"cognitoUserPoolConfiguration":{"userPoolArn":"arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5","clientIds": ["a1b2c3d4e5f6g7h8i9j0kalbmc"],"groupConfiguration": {"groupEntityType": "MyCorp::Group"}}`" instead of the model text.
- Corrected from the official docs: the model documentation of `CognitoUserPoolConfigurationDetail.clientIds` says `"clientIds": ["&ExampleCogClientId;"]`; `&ExampleCogClientId;` is an unexpanded documentation entity, not a client ID; the API Reference example request shows a client ID there, so that value is shown instead. The AWS Verified Permissions API Reference (CreateIdentitySource, Example request) (https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreateIdentitySource.html, retrieved 2026-12-15) states "cognitoUserPoolConfiguration": { "userPoolArn": "arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5", "clientIds": ["a1b2c3d4e5f6g7h8i9j0kalbmc"],". The table shows the corrected text "The unique application client IDs that are associated with the specified Amazon Cognito user pool.<br>Example: `"clientIds": ["a1b2c3d4e5f6g7h8i9j0kalbmc"]`" instead of the model text.
- Corrected from the official docs: the model documentation of `CognitoUserPoolConfigurationItem` says `"CognitoUserPoolConfiguration":{"UserPoolArn":"arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5","ClientIds": ["a1b2c3d4e5f6g7h8i9j0kalbmc"],...`; the JSON keys of the example are capitalized (`CognitoUserPoolConfiguration`, `UserPoolArn`, `ClientIds`), while the members are `cognitoUserPoolConfiguration` (of the configuration structure), `userPoolArn` and `clientIds`, as the member table of this page shows; the API Reference page for this data type repeats the model text. The AWS Verified Permissions API Reference (ListIdentitySources, Example response) (https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListIdentitySources.html, retrieved 2026-12-15) states "cognitoUserPoolConfiguration": { "userPoolArn": "arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5", "clientIds": [],". The page shows the corrected text "The configuration for an identity source that represents a connection to an Amazon Cognito user pool used as an identity provider for Verified Permissions.<br>This data type is used as a field that is part of the [ConfigurationItem](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ConfigurationItem.html) structure that is part of the response to [ListIdentitySources](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListIdentitySources.html).<br>Example:`"cognitoUserPoolConfiguration":{"userPoolArn":"arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5","clientIds": ["a1b2c3d4e5f6g7h8i9j0kalbmc"],"groupConfiguration": {"groupEntityType": "MyCorp::Group"}}`" instead of the model text.
- Corrected from the official docs: the model documentation of `CognitoUserPoolConfigurationItem.clientIds` says `"clientIds": ["&ExampleCogClientId;"]`; `&ExampleCogClientId;` is an unexpanded documentation entity, not a client ID; the API Reference example request shows a client ID there, so that value is shown instead. The AWS Verified Permissions API Reference (CreateIdentitySource, Example request) (https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreateIdentitySource.html, retrieved 2026-12-15) states "cognitoUserPoolConfiguration": { "userPoolArn": "arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5", "clientIds": ["a1b2c3d4e5f6g7h8i9j0kalbmc"],". The table shows the corrected text "The unique application client IDs that are associated with the specified Amazon Cognito user pool.<br>Example: `"clientIds": ["a1b2c3d4e5f6g7h8i9j0kalbmc"]`" instead of the model text.
- Corrected from the official docs: the model documentation of `PolicyItem.actions` says `{"entityID": "SharePhoto", "entityType": "PhotoFlash::Action"}`; the second element uses the keys `entityID` and `entityType`, but `actions` is a list of `ActionIdentifier`, whose members are `actionId` and `actionType` (both required); the first element of the same example already uses them. The API Reference pages for `CreatePolicy`, `GetPolicy` and `UpdatePolicy` repeat the model text in the `actions` response element. The AWS Verified Permissions API Reference (CreatePolicy, Example response) (https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreatePolicy.html, retrieved 2026-12-15) states "{ "actionId": "SharePhoto", "actionType": "PhotoFlash::Action" }". The table shows the corrected text "The action that a policy permits or forbids. For example, `{"actions": [{"actionId": "ViewPhoto", "actionType": "PhotoFlash::Action"}, {"actionId": "SharePhoto", "actionType": "PhotoFlash::Action"}]}`." instead of the model text.

## Related

- [README](README.md)
