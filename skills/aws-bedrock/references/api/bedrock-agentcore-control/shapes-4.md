---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json
---

# Amazon Bedrock AgentCore Control data types (bedrock-agentcore-control) (part 4/5)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bedrock-agentcore-control`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json#L38559-L38569 (shape `SynchronizationType`, lines 38559-38569 of the model file, verbatim):

```json
    "com.amazonaws.bedrockagentcorecontrol#SynchronizationType": {
      "type": "enum",
      "members": {
        "URL": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "URL"
          }
        }
      }
    },
```

## Options / Props

### AgentSkillsDescriptor

- Kind: structure
- The agent skills descriptor for a registry record. Contains an optional skill markdown definition in human-readable format and an optional structured skill definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `skillMd` | [SkillMdDefinition](shapes-4.md#skillmddefinition) | no |  | The optional skill markdown definition describing the agent's skills in a human-readable format. |
| `skillDefinition` | [SkillDefinition](shapes-4.md#skilldefinition) | no |  | The structured skill definition with schema version and content. |

### AmazonPayConfigurationInput

- Kind: structure
- Amazon Pay configuration. The merchant grants AgentCore access to its Amazon Pay account in Seller Central, and then provides its merchant ID, store ID, and authorization token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `merchantId` | string | yes | length 1..64; pattern `^[A-Z0-9]+$` | The Amazon Pay merchant ID (Seller ID) of the merchant account. |
| `storeId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9._-]+$` | The Amazon Pay client store ID of the merchant's store. |
| `authorizationToken` | string | no | length ..8192; pattern `^[A-Za-z0-9+/=._\-]*$`; model default `""`; sensitive | The authorization token, provided inline: either the MWS authorization token from the Seller Central grant or a delegated authorization token. AgentCore stores it for you. Mutually exclusive with `authorizationTokenConfig`. |
| `authorizationTokenSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | no |  | Where the authorization token is stored. If you provide `authorizationToken` and omit this field, `MANAGED` is used.<br>- `MANAGED` - AgentCore stores the authorization token that you provide in `authorizationToken`.<br>- `EXTERNAL` - The authorization token is in your own Amazon Web Services Secrets Manager secret, referenced by `authorizationTokenConfig`. |
| `authorizationTokenConfig` | [SecretReference](shapes-4.md#secretreference) | no |  | Reference to your Secrets Manager secret that holds the authorization token (EXTERNAL). Mutually exclusive with authorizationToken. |
| `environment` | [AmazonPayEnvironmentType](shapes-1.md#amazonpayenvironmenttype) | yes |  | The Amazon Pay environment of the merchant account.<br>- `LIVE` - The Amazon Pay production environment.<br>- `SANDBOX` - The Amazon Pay sandbox environment, for testing. |
| `amazonPayRegion` | [AmazonPayRegionType](shapes-1.md#amazonpayregiontype) | yes |  | The Amazon Pay region that the merchant's authorization token belongs to. AgentCore uses it to select the Amazon Pay API endpoint.<br>- `NA` - North America.<br>- `EU` - Europe. |

### AmazonPayConfigurationOutput

- Kind: structure
- Amazon Pay configuration output, with the ARN of the secret that holds the authorization token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `merchantId` | string | yes | length 1..64; pattern `^[A-Z0-9]+$` | The Amazon Pay merchant ID (Seller ID) of the merchant account. |
| `storeId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9._-]+$` | The Amazon Pay client store ID of the merchant's store. |
| `authorizationTokenArn` | [Secret](shapes-3.md#secret) | yes |  | ARN of the secret that holds the authorization token. |
| `authorizationTokenJsonKey` | string | no | length 1..128 | The key in the secret's JSON value that holds the authorization token. Present only when the secret stores the authorization token under a named key. |
| `authorizationTokenSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | no |  | Where the authorization token is stored.<br>- `MANAGED` - AgentCore stores the authorization token.<br>- `EXTERNAL` - The authorization token is in your own Amazon Web Services Secrets Manager secret. |
| `environment` | [AmazonPayEnvironmentType](shapes-1.md#amazonpayenvironmenttype) | yes |  | The Amazon Pay environment of the merchant account.<br>- `LIVE` - The Amazon Pay production environment.<br>- `SANDBOX` - The Amazon Pay sandbox environment, for testing. |
| `amazonPayRegion` | [AmazonPayRegionType](shapes-1.md#amazonpayregiontype) | no |  | The Amazon Pay region that the merchant's authorization token belongs to.<br>- `NA` - North America.<br>- `EU` - Europe. |

### AtlassianOauth2ProviderConfigInput

- Kind: structure
- Configuration settings for connecting to Atlassian services using OAuth2 authentication. This includes the client credentials required to authenticate with Atlassian's OAuth2 authorization server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientId` | string | yes | length 1..256 | The client ID for the Atlassian OAuth2 provider. This identifier is assigned by Atlassian when you register your application. |
| `clientSecret` | string | no | length ..2048; model default `""`; sensitive | The client secret for the Atlassian OAuth2 provider. This secret is assigned by Atlassian and used along with the client ID to authenticate your application. |
| `clientSecretConfig` | [SecretReference](shapes-4.md#secretreference) | no |  | A reference to the Amazon Web Services Secrets Manager secret that stores the client secret. This includes the secret ID and the JSON key used to extract the client secret value from the secret. Required when `clientSecretSource` is set to `EXTERNAL`. |
| `clientSecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | no |  | The source type of the client secret for the Atlassian OAuth2 provider. Use `MANAGED` if the secret is managed by the service, or `EXTERNAL` if you manage the secret yourself in Amazon Web Services Secrets Manager. |

### AuthorizerConfiguration

- Kind: union
- Represents inbound authorization configuration options used to authenticate incoming requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customJWTAuthorizer` | [CustomJWTAuthorizerConfiguration](shapes-4.md#customjwtauthorizerconfiguration) | no |  | The inbound JWT-based authorization, specifying how incoming requests should be authenticated. |

### Certificate

- Kind: structure
- A certificate to install in the browser or code interpreter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `location` | [CertificateLocation](shapes-4.md#certificatelocation) | yes |  | The location of the certificate. |

### CertificateConfiguration

- Kind: union
- A reference to a private certificate authority (CA) certificate that AgentCore uses to verify TLS connections to an endpoint, such as a gateway target or an identity provider, that presents a certificate issued by a private CA that is not trusted by default. Specify exactly one certificate source. The configuration is a reference only and never contains the certificate content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [S3CertificateConfiguration](shapes-3.md#s3certificateconfiguration) | no |  | The Amazon S3 location of the PEM-encoded private CA certificate. |
| `secretsManager` | [SecretsManagerCertificateConfiguration](shapes-4.md#secretsmanagercertificateconfiguration) | no |  | The Amazon Web Services Secrets Manager location of the PEM-encoded private CA certificate. |

### CertificateLocation

- Kind: union
- The location from which to retrieve a certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretsManager` | [SecretsManagerLocation](shapes-4.md#secretsmanagerlocation) | no |  | The Amazon Web Services Secrets Manager location of the certificate. |

### CoinbaseCdpConfigurationInput

- Kind: structure
- Coinbase CDP configuration — credentials provided by Coinbase Developer Platform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiKeyId` | string | yes | length 1..512; pattern `^[a-zA-Z0-9\-_]+$` | The API key identifier provided by Coinbase Developer Platform. |
| `apiKeySecret` | string | no | length ..2048; pattern `^[a-zA-Z0-9+/=\-_\s]*$`; model default `""`; sensitive | The API key secret provided by Coinbase Developer Platform. |
| `apiKeySecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | no |  | The source type of the API key secret for the Coinbase Developer Platform. Use `MANAGED` if the secret is managed by the service, or `EXTERNAL` if you manage the secret yourself in Amazon Web Services Secrets Manager. |
| `apiKeySecretConfig` | [SecretReference](shapes-4.md#secretreference) | no |  | A reference to the Amazon Web Services Secrets Manager secret that stores the API key secret. This includes the secret ID and the JSON key used to extract the API key secret value from the secret. Required when `apiKeySecretSource` is set to `EXTERNAL`. |
| `walletSecret` | string | no | length ..2048; pattern `^[a-zA-Z0-9+/=\-_\s]*$`; model default `""`; sensitive | The wallet secret provided by Coinbase Developer Platform. |
| `walletSecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | no |  | The source type of the wallet secret for the Coinbase Developer Platform. Use `MANAGED` if the secret is managed by the service, or `EXTERNAL` if you manage the secret yourself in Amazon Web Services Secrets Manager. |
| `walletSecretConfig` | [SecretReference](shapes-4.md#secretreference) | no |  | A reference to the Amazon Web Services Secrets Manager secret that stores the wallet secret. This includes the secret ID and the JSON key used to extract the wallet secret value from the secret. Required when `walletSecretSource` is set to `EXTERNAL`. |

### CoinbaseCdpConfigurationOutput

- Kind: structure
- Coinbase CDP configuration output with secret ARNs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiKeyId` | string | yes | length 1..512; pattern `^[a-zA-Z0-9\-_]+$` | The API key identifier provided by Coinbase Developer Platform. |
| `apiKeySecretArn` | [Secret](shapes-3.md#secret) | yes |  |  |
| `apiKeySecretJsonKey` | string | no | length 1..128 | The JSON key used to extract the API key secret value from the Amazon Web Services Secrets Manager secret. |
| `apiKeySecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | no |  | The source type of the API key secret. Either `MANAGED` if the secret is managed by the service, or `EXTERNAL` if managed by the user in Amazon Web Services Secrets Manager. |
| `walletSecretArn` | [Secret](shapes-3.md#secret) | yes |  |  |
| `walletSecretJsonKey` | string | no | length 1..128 | The JSON key used to extract the wallet secret value from the Amazon Web Services Secrets Manager secret. |
| `walletSecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | no |  | The source type of the wallet secret. Either `MANAGED` if the secret is managed by the service, or `EXTERNAL` if managed by the user in Amazon Web Services Secrets Manager. |

### CustomJWTAuthorizerConfiguration

- Kind: structure
- Configuration for inbound JWT-based authorization, specifying how incoming requests should be authenticated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `discoveryUrl` | string | yes | pattern `^[^\s?#]+/\.well-known/(openid-configuration\|oauth-authorization-server)(/[^\s?#]+)?$` | This URL is used to fetch OpenID Connect configuration or authorization server metadata for validating incoming tokens. |
| `allowedAudience` | list<string> | no | length 1.. | Represents individual audience values that are validated in the incoming JWT token validation process. |
| `allowedClients` | list<string> | no | length 1.. | Represents individual client IDs that are validated in the incoming JWT token validation process. |
| `allowedScopes` | list<string> | no | length 1.. | An array of scopes that are allowed to access the token. |
| `advertisedScopeMapping` | map<string, string> | no | length 1..50 | A map that associates each scope in `allowedScopes` with a corresponding advertised scope value. The advertised scope appears in OAuth protected resource metadata and `WWW-Authenticate` response headers. Use this parameter when the scope that clients request from your identity provider differs from the scope in the validated token. Each key is a scope from `allowedScopes` that the service uses for token validation. Each value is the corresponding scope that the service advertises to clients. Scopes without a mapping entry appear unchanged to clients. |
| `customClaims` | list<[CustomClaimValidationType](shapes-2.md#customclaimvalidationtype)> | no | length 1.. | An array of objects that define a custom claim validation name, value, and operation |
| `privateEndpoint` | [PrivateEndpoint](shapes-4.md#privateendpoint) | no |  |  |
| `privateEndpointOverrides` | list<[PrivateEndpointOverride](shapes-4.md#privateendpointoverride)> | no | length ..5 | The private endpoint overrides for the custom JWT authorizer configuration. |
| `certificateConfigurations` | list<[CertificateConfiguration](shapes-4.md#certificateconfiguration)> | no | length 1..1 | The private certificate authority (CA) configurations for the identity provider. Use this to have AgentCore Identity trust a private CA when establishing TLS connections to identity provider endpoints. You can specify only one certificate authority configuration in this list. Provide the certificate by reference to an Amazon S3 object or an Amazon Web Services Secrets Manager secret. You can use this only together with `privateEndpoint`. |
| `allowedWorkloadConfiguration` | [AllowedWorkloadConfiguration](shapes-2.md#allowedworkloadconfiguration) | no |  | The configuration that restricts which workloads in the request's identity chain are allowed to invoke the target, identified by their hosting environments and workload identities. At launch, this is supported only for AgentCore Runtime targets, and the allowed workloads are AgentCore Gateways. |

### CustomOauth2ProviderConfigInput

- Kind: structure
- Input configuration for a custom OAuth2 provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthDiscovery` | [Oauth2Discovery](shapes-2.md#oauth2discovery) | yes |  | The OAuth2 discovery information for the custom provider. |
| `clientId` | string | no | length ..256; model default `""` | The client ID for the custom OAuth2 provider. |
| `clientSecret` | string | no | length ..2048; model default `""`; sensitive | The client secret for the custom OAuth2 provider. |
| `clientSecretConfig` | [SecretReference](shapes-4.md#secretreference) | no |  | A reference to the Amazon Web Services Secrets Manager secret that stores the client secret. This includes the secret ID and the JSON key used to extract the client secret value from the secret. Required when `clientSecretSource` is set to `EXTERNAL`. |
| `clientSecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | no |  | The source type of the client secret. Use `MANAGED` if the secret is managed by the service, or `EXTERNAL` if you manage the secret yourself in Amazon Web Services Secrets Manager. |
| `onBehalfOfTokenExchangeConfig` | [OnBehalfOfTokenExchangeConfigType](shapes-4.md#onbehalfoftokenexchangeconfigtype) | no |  | The configuration for on-behalf-of token exchange. This enables authentication flows that use RFC 8693 token exchange or RFC 7523 JWT authorization grants. |
| `tokenRefreshConfig` | [TokenRefreshConfigType](shapes-5.md#tokenrefreshconfigtype) | no |  | The configuration for access token refresh. This controls how long before an access token expires, AgentCore Identity attempts to obtain a new access token. |
| `clientAuthenticationMethod` | [ClientAuthenticationMethodType](shapes-1.md#clientauthenticationmethodtype) | no |  | The client authentication method to use when authenticating with the token endpoint. |
| `privateKeyJwtConfig` | [PrivateKeyJwtConfig](shapes-4.md#privatekeyjwtconfig) | no |  | The private_key_jwt client authentication configuration for this credential provider. When specified, the credential provider uses JWT client assertions to authenticate with the token endpoint. |
| `privateEndpoint` | [PrivateEndpoint](shapes-4.md#privateendpoint) | no |  | The default private endpoint for the custom OAuth2 provider, enabling secure connectivity through a VPC Lattice resource configuration. |
| `privateEndpointOverrides` | list<[PrivateEndpointOverride](shapes-4.md#privateendpointoverride)> | no | length ..5 | The private endpoint overrides for the custom OAuth2 provider configuration. |
| `certificateConfigurations` | list<[CertificateConfiguration](shapes-4.md#certificateconfiguration)> | no | length 1..1 | The private certificate authority (CA) configurations for the identity provider. Use this to have AgentCore Identity trust a private CA when establishing TLS connections to identity provider endpoints. You can specify only one certificate authority configuration in this list. Provide the certificate by reference to an Amazon S3 object or an Amazon Web Services Secrets Manager secret. You can use this only together with `privateEndpoint`. |

### CustomOauth2ProviderConfigOutput

- Kind: structure
- Output configuration for a custom OAuth2 provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthDiscovery` | [Oauth2Discovery](shapes-2.md#oauth2discovery) | yes |  | The OAuth2 discovery information for the custom provider. |
| `clientId` | string | no | length 1..256 | The client ID for the custom OAuth2 provider. |
| `onBehalfOfTokenExchangeConfig` | [OnBehalfOfTokenExchangeConfigType](shapes-4.md#onbehalfoftokenexchangeconfigtype) | no |  | The configuration for on-behalf-of token exchange. |
| `tokenRefreshConfig` | [TokenRefreshConfigType](shapes-5.md#tokenrefreshconfigtype) | no |  | The configuration for access token refresh. This controls how long before an access token expires, AgentCore Identity attempts to obtain a new access token. |
| `clientAuthenticationMethod` | [ClientAuthenticationMethodType](shapes-1.md#clientauthenticationmethodtype) | no |  | The client authentication method used when authenticating with the token endpoint. |
| `privateEndpoint` | [PrivateEndpoint](shapes-4.md#privateendpoint) | no |  | The default private endpoint for the custom OAuth2 provider, enabling secure connectivity through a VPC Lattice resource configuration. |
| `privateEndpointOverrides` | list<[PrivateEndpointOverride](shapes-4.md#privateendpointoverride)> | no | length ..5 | The private endpoint overrides for the custom OAuth2 provider configuration. |
| `certificateConfigurations` | list<[CertificateConfiguration](shapes-4.md#certificateconfiguration)> | no | length 1..1 | The private certificate authority (CA) configurations for the identity provider. Use this to have AgentCore Identity trust a private CA when establishing TLS connections to identity provider endpoints. You can specify only one certificate authority configuration in this list. Provide the certificate by reference to an Amazon S3 object or an Amazon Web Services Secrets Manager secret. You can use this only together with `privateEndpoint`. |
| `privateKeyJwtConfig` | [PrivateKeyJwtConfig](shapes-4.md#privatekeyjwtconfig) | no |  | The configuration for private_key_jwt client authentication used by this OAuth2 credential provider. |

### Descriptors

- Kind: structure
- Contains descriptor-type-specific configurations for a registry record. Only the descriptor matching the record's `descriptorType` should be populated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mcp` | [McpDescriptor](shapes-4.md#mcpdescriptor) | no |  | The Model Context Protocol (MCP) descriptor configuration. Use this when the `descriptorType` is `MCP`. |
| `a2a` | [A2aDescriptor](shapes-1.md#a2adescriptor) | no |  | The Agent-to-Agent (A2A) protocol descriptor configuration. Use this when the `descriptorType` is `A2A`. |
| `custom` | [CustomDescriptor](shapes-1.md#customdescriptor) | no |  | The custom descriptor configuration. Use this when the `descriptorType` is `CUSTOM`. |
| `agentSkills` | [AgentSkillsDescriptor](shapes-4.md#agentskillsdescriptor) | no |  | The agent skills descriptor configuration. Use this when the `descriptorType` is `AGENT_SKILLS`. |

### FilesystemConfiguration

- Kind: union
- Configuration for a filesystem that can be mounted into the AgentCore Runtime.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionStorage` | [SessionStorageConfiguration](shapes-4.md#sessionstorageconfiguration) | no |  | Configuration for session storage. Session storage provides persistent storage that is preserved across AgentCore Runtime session invocations. |
| `s3FilesAccessPoint` | [S3FilesAccessPointConfiguration](shapes-3.md#s3filesaccesspointconfiguration) | no |  | Configuration for an Amazon S3 Files access point to mount into the AgentCore Runtime. |
| `efsAccessPoint` | [EfsAccessPointConfiguration](shapes-1.md#efsaccesspointconfiguration) | no |  | Configuration for an Amazon EFS access point to mount into the AgentCore Runtime. |
| `capacityProviderVolume` | [CapacityProviderVolumeConfiguration](shapes-1.md#capacityprovidervolumeconfiguration) | no |  | Configuration for a capacity provider volume to mount into the AgentCore Runtime. This mounts a persistent volume that is defined on the capacity provider, referenced by its logical name. |
| `s3BucketMount` | [S3BucketMountConfiguration](shapes-3.md#s3bucketmountconfiguration) | no |  | Mounts an Amazon S3 bucket as a file system in the AgentCore Runtime. |

### GatewayProtocolConfiguration

- Kind: union
- The configuration for a gateway protocol. This structure defines how the gateway communicates with external services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mcp` | [MCPGatewayConfiguration](shapes-4.md#mcpgatewayconfiguration) | no |  | The configuration for the Model Context Protocol (MCP). This protocol enables communication between Amazon Bedrock Agent and external tools. |

### GatewayTarget

- Kind: structure
- The gateway target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gatewayArn` | string | yes | pattern `^arn:aws(\|-cn\|-us-gov):bedrock-agentcore:[a-z0-9-]{1,20}:[0-9]{12}:gateway/([0-9a-z][-]?){1,48}-[a-z0-9]{10}$` | The Amazon Resource Name (ARN) of the gateway target. |
| `targetId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The target ID. |
| `createdAt` | timestamp | yes |  | The date and time at which the target was created. |
| `updatedAt` | timestamp | yes |  | The date and time at which the target was updated. |
| `status` | [TargetStatus](shapes-4.md#targetstatus) | yes |  | The status of the gateway target. |
| `statusReasons` | list<string> | no | length ..100 | The status reasons for the target status. |
| `name` | string | yes | pattern `^([0-9a-zA-Z][-]?){1,100}$`; sensitive | The name of the gateway target. |
| `description` | string | no | length 1..200; sensitive | The description for the gateway target. |
| `targetConfiguration` | [TargetConfiguration](shapes-4.md#targetconfiguration) | yes |  |  |
| `credentialProviderConfigurations` | list<[CredentialProviderConfiguration](shapes-5.md#credentialproviderconfiguration)> | yes | length 1..1 | The provider configurations. |
| `lastSynchronizedAt` | timestamp | no |  | The last synchronization time. |
| `metadataConfiguration` | [MetadataConfiguration](shapes-2.md#metadataconfiguration) | no |  | The metadata configuration for HTTP header and query parameter propagation to and from this gateway target. |
| `privateEndpoint` | [PrivateEndpoint](shapes-4.md#privateendpoint) | no |  |  |
| `privateEndpointManagedResources` | list<[ManagedResourceDetails](shapes-2.md#managedresourcedetails)> | no |  | A list of managed resources created by the gateway for private endpoint connectivity. These resources are created in your account when you use a managed VPC Lattice resource configuration. |
| `authorizationData` | [AuthorizationData](shapes-2.md#authorizationdata) | no |  | OAuth2 authorization data for the gateway target. This data is returned when a target is configured with a credential provider with authorization code grant type and requires user federation. |
| `protocolType` | [TargetProtocolType](shapes-4.md#targetprotocoltype) | no |  | The protocol type of the gateway target. |
| `certificateConfigurations` | list<[CertificateConfiguration](shapes-4.md#certificateconfiguration)> | no | length 1..1 | The private certificate authority (CA) configurations for the gateway target. |

### GithubOauth2ProviderConfigInput

- Kind: structure
- Input configuration for a GitHub OAuth2 provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientId` | string | yes | length 1..256 | The client ID for the GitHub OAuth2 provider. |
| `clientSecret` | string | no | length ..2048; model default `""`; sensitive | The client secret for the GitHub OAuth2 provider. |
| `clientSecretConfig` | [SecretReference](shapes-4.md#secretreference) | no |  | A reference to the Amazon Web Services Secrets Manager secret that stores the client secret. This includes the secret ID and the JSON key used to extract the client secret value from the secret. Required when `clientSecretSource` is set to `EXTERNAL`. |
| `clientSecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | no |  | The source type of the client secret. Use `MANAGED` if the secret is managed by the service, or `EXTERNAL` if you manage the secret yourself in Amazon Web Services Secrets Manager. |

### GoogleOauth2ProviderConfigInput

- Kind: structure
- Input configuration for a Google OAuth2 provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientId` | string | yes | length 1..256 | The client ID for the Google OAuth2 provider. |
| `clientSecret` | string | no | length ..2048; model default `""`; sensitive | The client secret for the Google OAuth2 provider. |
| `clientSecretConfig` | [SecretReference](shapes-4.md#secretreference) | no |  | A reference to the Amazon Web Services Secrets Manager secret that stores the client secret. This includes the secret ID and the JSON key used to extract the client secret value from the secret. Required when `clientSecretSource` is set to `EXTERNAL`. |
| `clientSecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | no |  | The source type of the client secret. Use `MANAGED` if the secret is managed by the service, or `EXTERNAL` if you manage the secret yourself in Amazon Web Services Secrets Manager. |

### HttpTargetConfiguration

- Kind: union
- The HTTP target configuration for a gateway target. Contains the configuration for HTTP-based target endpoints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentcoreRuntime` | [RuntimeTargetConfiguration](shapes-3.md#runtimetargetconfiguration) | no |  | The AgentCore Runtime target configuration for HTTP-based communication with an agent runtime. |
| `passthrough` | [PassthroughTargetConfiguration](shapes-4.md#passthroughtargetconfiguration) | no |  | The passthrough configuration for the HTTP target. A passthrough target forwards requests directly to an external HTTP endpoint. |
| `connector` | [HttpConnectorTargetConfiguration](shapes-2.md#httpconnectortargetconfiguration) | no |  | The connector-based configuration for the HTTP target. Use this configuration when you want to route HTTP requests through a managed connector. |

### IncludedOauth2ProviderConfigInput

- Kind: structure
- Configuration settings for connecting to a supported OAuth2 provider. This includes client credentials and OAuth2 discovery information for providers that have built-in support.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientId` | string | yes | length 1..256 | The client ID for the supported OAuth2 provider. This identifier is assigned by the OAuth2 provider when you register your application. |
| `clientSecret` | string | no | length ..2048; model default `""`; sensitive | The client secret for the supported OAuth2 provider. This secret is assigned by the OAuth2 provider and used along with the client ID to authenticate your application. |
| `clientSecretConfig` | [SecretReference](shapes-4.md#secretreference) | no |  | A reference to the Amazon Web Services Secrets Manager secret that stores the client secret. This includes the secret ID and the JSON key used to extract the client secret value from the secret. Required when `clientSecretSource` is set to `EXTERNAL`. |
| `clientSecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | no |  | The source type of the client secret. Use `MANAGED` if the secret is managed by the service, or `EXTERNAL` if you manage the secret yourself in Amazon Web Services Secrets Manager. |
| `issuer` | string | no |  | Token issuer of your isolated OAuth2 application tenant. This URL identifies the authorization server that issues tokens for this provider. |
| `authorizationEndpoint` | string | no |  | OAuth2 authorization endpoint for your isolated OAuth2 application tenant. This is where users are redirected to authenticate and authorize access to their resources. |
| `tokenEndpoint` | string | no |  | OAuth2 token endpoint for your isolated OAuth2 application tenant. This is where authorization codes are exchanged for access tokens. |

### LinkedinOauth2ProviderConfigInput

- Kind: structure
- Configuration settings for connecting to LinkedIn services using OAuth2 authentication. This includes the client credentials required to authenticate with LinkedIn's OAuth2 authorization server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientId` | string | yes | length 1..256 | The client ID for the LinkedIn OAuth2 provider. This identifier is assigned by LinkedIn when you register your application. |
| `clientSecret` | string | no | length ..2048; model default `""`; sensitive | The client secret for the LinkedIn OAuth2 provider. This secret is assigned by LinkedIn and used along with the client ID to authenticate your application. |
| `clientSecretConfig` | [SecretReference](shapes-4.md#secretreference) | no |  | A reference to the Amazon Web Services Secrets Manager secret that stores the client secret. This includes the secret ID and the JSON key used to extract the client secret value from the secret. Required when `clientSecretSource` is set to `EXTERNAL`. |
| `clientSecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | no |  | The source type of the client secret. Use `MANAGED` if the secret is managed by the service, or `EXTERNAL` if you manage the secret yourself in Amazon Web Services Secrets Manager. |

### MCPGatewayConfiguration

- Kind: structure
- The configuration for a Model Context Protocol (MCP) gateway. This structure defines how the gateway implements the MCP protocol.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `supportedVersions` | list<string> | no |  | The supported versions of the Model Context Protocol. This field specifies which versions of the protocol the gateway can use. |
| `instructions` | string | no | length 1..2048; sensitive | The instructions for using the Model Context Protocol gateway. These instructions provide guidance on how to interact with the gateway. |
| `searchType` | [SearchType](shapes-3.md#searchtype) | no |  | The search type for the Model Context Protocol gateway. This field specifies how the gateway handles search operations. |
| `sessionConfiguration` | [SessionConfiguration](shapes-4.md#sessionconfiguration) | no |  | The session configuration for the MCP gateway. This configuration controls session behavior, including session timeout settings. |
| `streamingConfiguration` | [StreamingConfiguration](shapes-4.md#streamingconfiguration) | no |  | The streaming configuration for the MCP gateway. This configuration controls whether response streaming is enabled for the gateway. |
| `disableMcpListToolsPagination` | boolean | no |  | Specifies whether the gateway disables pagination for the Model Context Protocol (MCP) `tools/list` operation. When set to `true`, the gateway returns the complete list of tools in a single response without a pagination cursor. When set to `false` or omitted, the gateway returns tools in paginated responses. For information about changing this value on an existing gateway, see [UpdateGateway](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_UpdateGateway.html). |
| `listingFailureMode` | [ListingFailureMode](shapes-5.md#listingfailuremode) | no |  | Specifies what the gateway does when an MCP server target that lists its capabilities dynamically fails during a Model Context Protocol (MCP) list operation (`tools/list`, `prompts/list`, `resources/list`, or `resources/templates/list`). The setting applies to all such targets on the gateway. If you don't specify a value, the gateway uses `FAIL_FAST`. |

### McpDescriptor

- Kind: structure
- The Model Context Protocol (MCP) descriptor for a registry record. Contains the server definition and tools definition for an MCP-compatible server. The schema is validated against the MCP protocol specification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `server` | [ServerDefinition](shapes-4.md#serverdefinition) | no |  | The MCP server definition, containing the server configuration and schema as defined by the MCP protocol specification. |
| `tools` | [ToolsDefinition](shapes-4.md#toolsdefinition) | no |  | The MCP tools definition, containing the tools available on the MCP server as defined by the MCP protocol specification. |

### McpLambdaTargetConfiguration

- Kind: structure
- The Lambda configuration for a Model Context Protocol target. This structure defines how the gateway uses a Lambda function to communicate with the target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lambdaArn` | string | yes | length 1..170; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:([a-z]{2}(-gov)?-[a-z]+-\d{1}):(\d{12}):function:([a-zA-Z0-9-_.]+)(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of the Lambda function. This function is invoked by the gateway to communicate with the target. |
| `toolSchema` | [ToolSchema](shapes-4.md#toolschema) | yes |  | The tool schema for the Lambda function. This schema defines the structure of the tools that the Lambda function provides. |

### McpTargetConfiguration

- Kind: union
- The Model Context Protocol (MCP) configuration for a target. This structure defines how the gateway uses MCP to communicate with the target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `openApiSchema` | [ApiSchemaConfiguration](shapes-3.md#apischemaconfiguration) | no |  | The OpenAPI schema for the Model Context Protocol target. This schema defines the API structure of the target. |
| `smithyModel` | [ApiSchemaConfiguration](shapes-3.md#apischemaconfiguration) | no |  | The Smithy model for the Model Context Protocol target. This model defines the API structure of the target using the Smithy specification. |
| `lambda` | [McpLambdaTargetConfiguration](shapes-4.md#mcplambdatargetconfiguration) | no |  | The Lambda configuration for the Model Context Protocol target. This configuration defines how the gateway uses a Lambda function to communicate with the target. |
| `mcpServer` | [McpServerTargetConfiguration](shapes-3.md#mcpservertargetconfiguration) | no |  | The MCP server specified as the gateway target. |
| `apiGateway` | [ApiGatewayTargetConfiguration](shapes-3.md#apigatewaytargetconfiguration) | no |  | The configuration for an Amazon API Gateway target. |
| `connector` | [ConnectorTargetConfiguration](shapes-1.md#connectortargetconfiguration) | no |  | The connector integration configuration for the Model Context Protocol target. This configuration defines how the gateway uses a pre-built connector to communicate with the target. |

### MicrosoftOauth2ProviderConfigInput

- Kind: structure
- Input configuration for a Microsoft OAuth2 provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientId` | string | yes | length 1..256 | The client ID for the Microsoft OAuth2 provider. |
| `clientSecret` | string | no | length ..2048; model default `""`; sensitive | The client secret for the Microsoft OAuth2 provider. |
| `clientSecretConfig` | [SecretReference](shapes-4.md#secretreference) | no |  | A reference to the Amazon Web Services Secrets Manager secret that stores the client secret. This includes the secret ID and the JSON key used to extract the client secret value from the secret. Required when `clientSecretSource` is set to `EXTERNAL`. |
| `clientSecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | no |  | The source type of the client secret. Use `MANAGED` if the secret is managed by the service, or `EXTERNAL` if you manage the secret yourself in Amazon Web Services Secrets Manager. |
| `tenantId` | string | no | length 1..2048 | The Microsoft Entra ID (formerly Azure AD) tenant ID for your organization. This identifies the specific tenant within Microsoft's identity platform where your application is registered. |

### ModifySelfManagedConfiguration

- Kind: structure
- The configuration for updating the self-managed memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `triggerConditions` | list<[TriggerConditionInput](shapes-4.md#triggerconditioninput)> | no | length 1.. | The updated list of conditions that trigger memory processing. |
| `invocationConfiguration` | [ModifyInvocationConfigurationInput](shapes-2.md#modifyinvocationconfigurationinput) | no |  | The updated configuration to invoke self-managed memory processing pipeline. |
| `historicalContextWindowSize` | integer | no | range 0..50 | The updated number of historical messages to include in processing context. |

### Oauth2ProviderConfigInput

- Kind: union
- Contains the input configuration for an OAuth2 provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customOauth2ProviderConfig` | [CustomOauth2ProviderConfigInput](shapes-4.md#customoauth2providerconfiginput) | no |  | The configuration for a custom OAuth2 provider. |
| `googleOauth2ProviderConfig` | [GoogleOauth2ProviderConfigInput](shapes-4.md#googleoauth2providerconfiginput) | no |  | The configuration for a Google OAuth2 provider. |
| `githubOauth2ProviderConfig` | [GithubOauth2ProviderConfigInput](shapes-4.md#githuboauth2providerconfiginput) | no |  | The configuration for a GitHub OAuth2 provider. |
| `slackOauth2ProviderConfig` | [SlackOauth2ProviderConfigInput](shapes-4.md#slackoauth2providerconfiginput) | no |  | The configuration for a Slack OAuth2 provider. |
| `salesforceOauth2ProviderConfig` | [SalesforceOauth2ProviderConfigInput](shapes-4.md#salesforceoauth2providerconfiginput) | no |  | The configuration for a Salesforce OAuth2 provider. |
| `microsoftOauth2ProviderConfig` | [MicrosoftOauth2ProviderConfigInput](shapes-4.md#microsoftoauth2providerconfiginput) | no |  | The configuration for a Microsoft OAuth2 provider. |
| `atlassianOauth2ProviderConfig` | [AtlassianOauth2ProviderConfigInput](shapes-4.md#atlassianoauth2providerconfiginput) | no |  | Configuration settings for Atlassian OAuth2 provider integration. |
| `linkedinOauth2ProviderConfig` | [LinkedinOauth2ProviderConfigInput](shapes-4.md#linkedinoauth2providerconfiginput) | no |  | Configuration settings for LinkedIn OAuth2 provider integration. |
| `includedOauth2ProviderConfig` | [IncludedOauth2ProviderConfigInput](shapes-4.md#includedoauth2providerconfiginput) | no |  | The configuration for a non-custom OAuth2 provider. This includes settings for supported OAuth2 providers that have built-in integration support. |

### Oauth2ProviderConfigOutput

- Kind: union
- Contains the output configuration for an OAuth2 provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customOauth2ProviderConfig` | [CustomOauth2ProviderConfigOutput](shapes-4.md#customoauth2providerconfigoutput) | no |  | The output configuration for a custom OAuth2 provider. |
| `googleOauth2ProviderConfig` | [GoogleOauth2ProviderConfigOutput](shapes-2.md#googleoauth2providerconfigoutput) | no |  | The output configuration for a Google OAuth2 provider. |
| `githubOauth2ProviderConfig` | [GithubOauth2ProviderConfigOutput](shapes-2.md#githuboauth2providerconfigoutput) | no |  | The output configuration for a GitHub OAuth2 provider. |
| `slackOauth2ProviderConfig` | [SlackOauth2ProviderConfigOutput](shapes-4.md#slackoauth2providerconfigoutput) | no |  | The output configuration for a Slack OAuth2 provider. |
| `salesforceOauth2ProviderConfig` | [SalesforceOauth2ProviderConfigOutput](shapes-3.md#salesforceoauth2providerconfigoutput) | no |  | The output configuration for a Salesforce OAuth2 provider. |
| `microsoftOauth2ProviderConfig` | [MicrosoftOauth2ProviderConfigOutput](shapes-2.md#microsoftoauth2providerconfigoutput) | no |  | The output configuration for a Microsoft OAuth2 provider. |
| `atlassianOauth2ProviderConfig` | [AtlassianOauth2ProviderConfigOutput](shapes-2.md#atlassianoauth2providerconfigoutput) | no |  | The configuration details for the Atlassian OAuth2 provider. |
| `linkedinOauth2ProviderConfig` | [LinkedinOauth2ProviderConfigOutput](shapes-2.md#linkedinoauth2providerconfigoutput) | no |  | The configuration details for the LinkedIn OAuth2 provider. |
| `includedOauth2ProviderConfig` | [IncludedOauth2ProviderConfigOutput](shapes-2.md#includedoauth2providerconfigoutput) | no |  | The configuration for a non-custom OAuth2 provider. This includes the configuration details for supported OAuth2 providers that have built-in integration support. |

### OnBehalfOfTokenExchangeConfigType

- Kind: structure
- Configuration for on-behalf-of token exchange.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `grantType` | [OnBehalfOfTokenExchangeGrantTypeType](shapes-3.md#onbehalfoftokenexchangegranttypetype) | yes |  | The grant type for the on-behalf-of token exchange. |
| `tokenExchangeGrantTypeConfig` | [TokenExchangeGrantTypeConfigType](shapes-4.md#tokenexchangegranttypeconfigtype) | no |  | Configuration specific to the TOKEN_EXCHANGE grant type (RFC 8693). |
| `onBehalfOfAuthenticationConfig` | [OnBehalfOfAuthenticationConfig](shapes-3.md#onbehalfofauthenticationconfig) | no |  | Specify the client authentication configuration to use for the on-behalf-of token exchange. With this configuration, you override the provider level client authentication method for the on-behalf-of exchange with the identity provider. If you don't specify this configuration, we use the provider level client authentication method. |

### PassthroughTargetConfiguration

- Kind: structure
- The configuration for an HTTP passthrough target. A passthrough target forwards requests directly to an external HTTP endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpoint` | string | yes | length 1..2048; pattern `^https://[a-zA-Z0-9\-\.]+(:[0-9]{1,5})?(/.*)?$` | The HTTPS endpoint that the gateway forwards requests to for this passthrough target. |
| `protocolType` | [PassthroughProtocolType](shapes-3.md#passthroughprotocoltype) | yes |  | The application protocol that the passthrough target implements. This value is required for passthrough targets:<br>- `MCP` - The Model Context Protocol.<br>- `A2A` - The Agent-to-Agent protocol.<br>- `INFERENCE` - The protocol for routing requests to a large language model (LLM) provider.<br>- `CUSTOM` - A custom application protocol. |
| `schema` | [HttpApiSchemaConfiguration](shapes-3.md#httpapischemaconfiguration) | no |  | The API schema configuration that defines the structure of the passthrough target's API. |
| `stickinessConfiguration` | [StickinessConfiguration](shapes-4.md#stickinessconfiguration) | no |  | The session stickiness configuration for the passthrough target. This configuration routes requests within the same session to the same target. |
| `staticQueryParameters` | map<string, string> | no |  | A map of static query parameters that the gateway always appends to the outbound URL when forwarding requests to the target. The total outbound URL length, which includes the endpoint and the percent-encoded query parameters, is enforced by the service. |
| `staticQueryParameterConflictResolution` | [StaticQueryParameterConflictResolution](shapes-4.md#staticqueryparameterconflictresolution) | no |  | Controls precedence when a client request supplies a query parameter whose name matches a configured static query parameter. If not set, defaults to `CLIENT_OVERRIDE`:<br>- `CLIENT_OVERRIDE` - The client-supplied value overrides the configured static value for that parameter name.<br>- `STATIC_OVERRIDE` - The configured static value is retained, overriding the client-supplied value for that parameter name. |

### PayPalConfigurationInput

- Kind: structure
- PayPal configuration: the client ID and client secret of the merchant's own PayPal REST app, which you create in the PayPal Developer Dashboard. AgentCore uses them to get a short-lived OAuth 2.0 access token when you request a payment token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientId` | string | yes | length 1..128; pattern `^[A-Za-z0-9_-]+$` | PayPal REST app client ID. |
| `clientSecret` | string | no | length ..512; pattern `^[A-Za-z0-9+/=\-_]*$`; model default `""`; sensitive | Inline client secret. AgentCore stores it for you (clientSecretSource MANAGED). Mutually exclusive with clientSecretConfig. |
| `clientSecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | no |  | Where the client secret is stored. If you provide `clientSecret` and omit this field, `MANAGED` is used.<br>- `MANAGED` - AgentCore stores the client secret that you provide in `clientSecret`.<br>- `EXTERNAL` - The client secret is in your own Amazon Web Services Secrets Manager secret, referenced by `clientSecretConfig`. |
| `clientSecretConfig` | [SecretReference](shapes-4.md#secretreference) | no |  | Reference to your Secrets Manager secret that holds the client secret (EXTERNAL). Mutually exclusive with clientSecret. |
| `environment` | [PayPalEnvironmentType](shapes-3.md#paypalenvironmenttype) | yes |  | The PayPal environment that the REST app belongs to.<br>- `LIVE` - The PayPal production environment.<br>- `SANDBOX` - The PayPal sandbox environment, for testing. |

### PayPalConfigurationOutput

- Kind: structure
- PayPal configuration output, with the ARN of the secret that holds the client secret.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientId` | string | yes | length 1..128; pattern `^[A-Za-z0-9_-]+$` | PayPal REST app client ID. |
| `clientSecretArn` | [Secret](shapes-3.md#secret) | yes |  | ARN of the secret that holds the client secret. |
| `clientSecretJsonKey` | string | no | length 1..128 | The key in the secret's JSON value that holds the client secret. Present only when the secret stores the client secret under a named key. |
| `clientSecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | no |  | Where the client secret is stored.<br>- `MANAGED` - AgentCore stores the client secret.<br>- `EXTERNAL` - The client secret is in your own Amazon Web Services Secrets Manager secret. |
| `environment` | [PayPalEnvironmentType](shapes-3.md#paypalenvironmenttype) | yes |  | The PayPal environment that the REST app belongs to.<br>- `LIVE` - The PayPal production environment.<br>- `SANDBOX` - The PayPal sandbox environment, for testing. |

### PaymentProviderConfigurationInput

- Kind: union
- Provider configuration input — contains secrets for creation and update. Varies by vendor type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `coinbaseCdpConfiguration` | [CoinbaseCdpConfigurationInput](shapes-4.md#coinbasecdpconfigurationinput) | no |  | The Coinbase CDP configuration. |
| `stripePrivyConfiguration` | [StripePrivyConfigurationInput](shapes-4.md#stripeprivyconfigurationinput) | no |  | The Stripe Privy configuration. |
| `stripeConfiguration` | [StripeConfigurationInput](shapes-4.md#stripeconfigurationinput) | no |  | The Stripe configuration. |
| `payPalConfiguration` | [PayPalConfigurationInput](shapes-4.md#paypalconfigurationinput) | no |  | The PayPal configuration. |
| `amazonPayConfiguration` | [AmazonPayConfigurationInput](shapes-4.md#amazonpayconfigurationinput) | no |  | The Amazon Pay configuration. |

### PaymentProviderConfigurationOutput

- Kind: union
- Provider configuration output — no raw secrets, only ARNs. Varies by vendor type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `coinbaseCdpConfiguration` | [CoinbaseCdpConfigurationOutput](shapes-4.md#coinbasecdpconfigurationoutput) | no |  | The Coinbase CDP configuration. |
| `stripePrivyConfiguration` | [StripePrivyConfigurationOutput](shapes-4.md#stripeprivyconfigurationoutput) | no |  | The Stripe Privy configuration. |
| `stripeConfiguration` | [StripeConfigurationOutput](shapes-4.md#stripeconfigurationoutput) | no |  | The Stripe configuration. |
| `payPalConfiguration` | [PayPalConfigurationOutput](shapes-4.md#paypalconfigurationoutput) | no |  | The PayPal configuration. |
| `amazonPayConfiguration` | [AmazonPayConfigurationOutput](shapes-4.md#amazonpayconfigurationoutput) | no |  | The Amazon Pay configuration. |

### PrivateEndpoint

- Kind: union
- The private endpoint configuration for a gateway target. Defines how the gateway connects to private resources in your VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `selfManagedLatticeResource` | [SelfManagedLatticeResource](shapes-4.md#selfmanagedlatticeresource) | no |  | Configuration for connecting to a private resource using a self-managed VPC Lattice resource configuration. |
| `managedVpcResource` | [ManagedVpcResource](shapes-2.md#managedvpcresource) | no |  | Configuration for connecting to a private resource using a managed VPC Lattice resource. The gateway creates and manages the VPC Lattice resources on your behalf. |

### PrivateEndpointOverride

- Kind: structure
- A mapping of a specific domain to a private endpoint for secure connectivity through a VPC Lattice resource configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..253 | The domain to override with a private endpoint. |
| `privateEndpoint` | [PrivateEndpoint](shapes-4.md#privateendpoint) | yes |  | The private endpoint configuration for the specified domain. |

### PrivateKeyJwtConfig

- Kind: structure
- The private key configuration for private_key_jwt client authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `privateKeySource` | [PrivateKeySource](shapes-3.md#privatekeysource) | no |  | The private key source for the JWT client assertion. |
| `signingAlgorithm` | [SigningAlgorithm](shapes-4.md#signingalgorithm) | no |  | The algorithm used to sign the JWT client assertion. Valid values are `RS256`, `PS256`, and `ES256`. |
| `additionalHeaderClaims` | map<string, string> | no | length 1..10 | A map of additional claims to include in the JWT client assertion header. Standard header claims such as `alg` and `typ` cannot be added. |
| `additionalPayloadClaims` | map<string, string> | no | length 1..10 | A map of additional claims to include in the JWT client assertion payload. Payload claims generated by the service, such as `iss`, `sub`, `jti`, and `exp`, cannot be added. |

### ProtocolConfiguration

- Kind: structure
- The protocol configuration for an agent runtime. This structure defines how the agent runtime communicates with clients.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serverProtocol` | [ServerProtocol](shapes-4.md#serverprotocol) | yes |  | The server protocol for the agent runtime. This field specifies which protocol the agent runtime uses to communicate with clients. |
| `port` | integer | no | range 8000..12000 | The port on which the agent server listens. The port must be between `8000` and `12000`, excluding the reserved port `8443`. When this field is omitted, the default is `8080` for `HTTP` and `AGUI`, `8000` for `MCP`, and `9000` for `A2A`. |
| `path` | string | no | length 1..2048; pattern `^/[A-Za-z0-9\-._~/%]*$` | The path on which the agent server accepts requests. The path must begin with `/`. When this field is omitted, the default is `/invocations` for `HTTP` and `AGUI`, `/mcp` for `MCP`, and `/` for `A2A`. |

### Rule

- Kind: structure
- The evaluation rule that defines sampling configuration, filtering criteria, and session detection settings for online evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `samplingConfig` | [SamplingConfig](shapes-3.md#samplingconfig) | yes |  | The sampling configuration that determines what percentage of agent traces to evaluate. |
| `filters` | list<[Filter](shapes-1.md#filter)> | no | length ..5 | The list of filters that determine which agent traces should be included in the evaluation based on trace properties. |
| `sessionConfig` | [SessionConfig](shapes-4.md#sessionconfig) | no |  | The session configuration that defines timeout settings for detecting when agent sessions are complete and ready for evaluation. |

### SalesforceOauth2ProviderConfigInput

- Kind: structure
- Input configuration for a Salesforce OAuth2 provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientId` | string | yes | length 1..256 | The client ID for the Salesforce OAuth2 provider. |
| `clientSecret` | string | no | length ..2048; model default `""`; sensitive | The client secret for the Salesforce OAuth2 provider. |
| `clientSecretConfig` | [SecretReference](shapes-4.md#secretreference) | no |  | A reference to the Amazon Web Services Secrets Manager secret that stores the client secret. This includes the secret ID and the JSON key used to extract the client secret value from the secret. Required when `clientSecretSource` is set to `EXTERNAL`. |
| `clientSecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | no |  | The source type of the client secret. Use `MANAGED` if the secret is managed by the service, or `EXTERNAL` if you manage the secret yourself in Amazon Web Services Secrets Manager. |

### SecretReference

- Kind: structure
- Contains a reference to a secret stored in Amazon Web Services Secrets Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretId` | string | yes | length 1..2048 | The ID of the Amazon Web Services Secrets Manager secret that stores the secret value. |
| `jsonKey` | string | yes | length 1..128 | The JSON key used to extract the secret value from the Amazon Web Services Secrets Manager secret. |

### SecretSourceType

- Kind: enum

| Value | Description |
|---|---|
| `MANAGED` |  |
| `EXTERNAL` |  |

### SecretsManagerCertificateConfiguration

- Kind: structure
- A reference to a PEM-encoded private CA certificate stored in an Amazon Web Services Secrets Manager secret.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretArn` | string | yes | pattern `^arn:aws(-[^:]+)?:secretsmanager:[a-z0-9-]+:[0-9]{12}:secret:.+$` | The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that contains the PEM-encoded certificate. |

### SecretsManagerLocation

- Kind: structure
- The Amazon Web Services Secrets Manager location configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretArn` | string | yes | pattern `^arn:aws(-[a-z-]+)?:secretsmanager:[a-z0-9-]+:[0-9]{12}:secret:[a-zA-Z0-9/_+=.@-]+$` | The ARN of the Amazon Web Services Secrets Manager secret containing the certificate. |

### SelfManagedConfiguration

- Kind: structure
- A configuration for a self-managed memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `triggerConditions` | list<[TriggerCondition](shapes-4.md#triggercondition)> | yes | length 1.. | A list of conditions that trigger memory processing. |
| `invocationConfiguration` | [InvocationConfiguration](shapes-2.md#invocationconfiguration) | yes |  | The configuration to use when invoking memory processing. |
| `historicalContextWindowSize` | integer | yes |  | The number of historical messages to include in processing context. |

### SelfManagedConfigurationInput

- Kind: structure
- Input configuration for a self-managed memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `triggerConditions` | list<[TriggerConditionInput](shapes-4.md#triggerconditioninput)> | no | length 1.. | A list of conditions that trigger memory processing. |
| `invocationConfiguration` | [InvocationConfigurationInput](shapes-2.md#invocationconfigurationinput) | yes |  | Configuration to invoke a self-managed memory processing pipeline with. |
| `historicalContextWindowSize` | integer | no | range 0..50; model default `4` | Number of historical messages to include in processing context. |

### SelfManagedLatticeResource

- Kind: union
- Configuration for a self-managed VPC Lattice resource. You create and manage the VPC Lattice resource gateway and resource configuration, then provide the resource configuration identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceConfigurationIdentifier` | string | no | length 20..2048; pattern `^((rcfg-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}))$` | The ARN or ID of the VPC Lattice resource configuration. |

### SemanticConsolidationOverride

- Kind: structure
- Contains semantic consolidation override configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appendToPrompt` | string | yes | length 1..30000; sensitive | The text to append to the prompt for semantic consolidation. |
| `modelId` | string | yes |  | The model ID to use for semantic consolidation. |

### SemanticExtractionOverride

- Kind: structure
- Contains semantic extraction override configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appendToPrompt` | string | yes | length 1..30000; sensitive | The text to append to the prompt for semantic extraction. |
| `modelId` | string | yes |  | The model ID to use for semantic extraction. |

### SemanticOverrideConfigurationInput

- Kind: structure
- Input for semantic override configuration in a memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `extraction` | [SemanticOverrideExtractionConfigurationInput](shapes-4.md#semanticoverrideextractionconfigurationinput) | no |  | The extraction configuration for a semantic override. |
| `consolidation` | [SemanticOverrideConsolidationConfigurationInput](shapes-4.md#semanticoverrideconsolidationconfigurationinput) | no |  | The consolidation configuration for a semantic override. |

### SemanticOverrideConsolidationConfigurationInput

- Kind: structure
- Input for semantic override consolidation configuration in a memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appendToPrompt` | string | yes | length 1..30000; sensitive | The text to append to the prompt for semantic consolidation. |
| `modelId` | string | yes |  | The model ID to use for semantic consolidation. |

### SemanticOverrideExtractionConfigurationInput

- Kind: structure
- Input for semantic override extraction configuration in a memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appendToPrompt` | string | yes | length 1..30000; sensitive | The text to append to the prompt for semantic extraction. |
| `modelId` | string | yes |  | The model ID to use for semantic extraction. |

### ServerDefinition

- Kind: structure
- The server definition for an MCP descriptor. Contains the schema version and inline content for the MCP server configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schemaVersion` | string | no | length 1..255 | The schema version of the server definition based on the MCP protocol specification. If not specified, the version is auto-detected from the content. |
| `inlineContent` | string | no | length 1..102400 | The JSON content containing the MCP server definition, conforming to the MCP protocol specification. |

### ServerProtocol

- Kind: enum

| Value | Description |
|---|---|
| `MCP` |  |
| `HTTP` |  |
| `A2A` |  |
| `AGUI` |  |

### ServiceException

- Kind: structure (error, server, HTTP 500)
- An internal error occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- This exception is thrown when a request is made beyond the service quota

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### SessionConfig

- Kind: structure
- The configuration that defines how agent sessions are detected and when they are considered complete for evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionTimeoutMinutes` | integer | yes | range 1..1440 | The number of minutes of inactivity after which an agent session is considered complete and ready for evaluation. Default is 15 minutes. |

### SessionConfiguration

- Kind: structure
- The session configuration for an MCP gateway. This structure defines settings that control session behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionTimeoutInSeconds` | integer | no | range 900..28800 | The session timeout in seconds. After this timeout, the session expires and subsequent requests to this session will receive an error. The minimum value is 900 seconds (15 minutes), the maximum value is 28800 seconds (8 hours), and the default value is 3600 seconds (1 hour). |

### SessionStorageConfiguration

- Kind: structure
- Configuration for a session storage filesystem mounted into the AgentCore Runtime. Session storage provides persistent storage that is preserved across AgentCore Runtime session invocations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mountPath` | string | yes | length 6..200; pattern `^/mnt/[a-zA-Z0-9._-]+/?$` | The mount path for the session storage filesystem inside the AgentCore Runtime. The path must be under `/mnt` with exactly one subdirectory level (for example, `/mnt/data`). |

### SigningAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `RS256` |  |
| `PS256` |  |
| `ES256` |  |

### SkillDefinition

- Kind: structure
- The structured skill definition with schema version and content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schemaVersion` | string | no | length 1..255 | The version of the skill definition schema. |
| `inlineContent` | string | no | length 1..102400 | The JSON content containing the structured skill definition. |

### SkillMdDefinition

- Kind: structure
- The skill markdown definition for an agent skills descriptor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inlineContent` | string | no | length 1..102400 | The markdown content describing the agent's skills in a human-readable format. |

### SlackOauth2ProviderConfigInput

- Kind: structure
- Input configuration for a Slack OAuth2 provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientId` | string | yes | length 1..256 | The client ID for the Slack OAuth2 provider. |
| `clientSecret` | string | no | length ..2048; model default `""`; sensitive | The client secret for the Slack OAuth2 provider. |
| `clientSecretConfig` | [SecretReference](shapes-4.md#secretreference) | no |  | A reference to the Amazon Web Services Secrets Manager secret that stores the client secret. This includes the secret ID and the JSON key used to extract the client secret value from the secret. Required when `clientSecretSource` is set to `EXTERNAL`. |
| `clientSecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | no |  | The source type of the client secret. Use `MANAGED` if the secret is managed by the service, or `EXTERNAL` if you manage the secret yourself in Amazon Web Services Secrets Manager. |

### SlackOauth2ProviderConfigOutput

- Kind: structure
- Output configuration for a Slack OAuth2 provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthDiscovery` | [Oauth2Discovery](shapes-2.md#oauth2discovery) | yes |  | The OAuth2 discovery information for the Slack provider. |
| `clientId` | string | no | length 1..256 | The client ID for the Slack OAuth2 provider. |

### StaticOverride

- Kind: structure
- A static configuration bundle override.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bundleArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:configuration-bundle/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the configuration bundle to apply. |
| `bundleVersion` | string | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The version of the configuration bundle to apply. |

### StaticQueryParameterConflictResolution

- Kind: enum
- The precedence used when a client-supplied query parameter has the same name as a configured static query parameter:<br>- `CLIENT_OVERRIDE` - The client-supplied value overrides the configured static value for that parameter name. This is the default.<br>- `STATIC_OVERRIDE` - The configured static value is retained, overriding the client-supplied value for that parameter name.

| Value | Description |
|---|---|
| `CLIENT_OVERRIDE` |  |
| `STATIC_OVERRIDE` |  |

### StaticRoute

- Kind: structure
- A static route to a single gateway target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetName` | string | yes | pattern `^([0-9a-zA-Z][-]?){1,100}$`; sensitive | The name of the target to route requests to. |
| `model` | string | no | length 1..2048; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-._/@:]*$` | The model ID to send to the target. Supported only for inference targets. If you don't specify a model, the gateway sends the model from the original request. |
| `fallback` | [Fallback](shapes-1.md#fallback) | no |  | The fallback configuration for this route. Supported only for inference targets. |

### Status

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATE_FAILED` |  |
| `UPDATING` |  |
| `UPDATE_FAILED` |  |
| `READY` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |

### StickinessConfiguration

- Kind: structure
- The configuration for session-sticky routing to a target. Session stickiness routes requests that share a session identifier to the same target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 1..256 | The expression that identifies where to extract the session identifier from the request (for example, `$context.header.x-session-id`). |
| `timeout` | integer | no | range 1..86400 | The session stickiness timeout, in seconds. After this duration of inactivity, the session affinity expires. Valid values range from 1 to 86400. |
| `compositeIdentifier` | list<string> | no | length 1..5 | Additional headers to include in session affinity routing. When set, requests are only considered part of the same session if both the `identifier` and all composite identifier values match. |

### StreamDeliveryResource

- Kind: union
- Supported stream delivery resource types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kinesis` | [KinesisResource](shapes-2.md#kinesisresource) | no |  | Kinesis Data Stream configuration. |

### StreamDeliveryResources

- Kind: structure
- Configuration for streaming memory record data to external resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resources` | list<[StreamDeliveryResource](shapes-4.md#streamdeliveryresource)> | yes | length ..1 | List of stream delivery resource configurations. |

### StreamingConfiguration

- Kind: structure
- The streaming configuration for an MCP gateway. This structure defines settings that control response streaming behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enableResponseStreaming` | boolean | no |  | Indicates whether response streaming is enabled for the gateway. When set to `true`, the gateway streams responses from targets back to the client. |

### StringListValidation

- Kind: structure
- Validation for STRINGLIST fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowedValues` | list<string> | no | length 1..10 | Allowed values for items in this STRINGLIST field. |
| `maxItems` | integer | no | range 1..5 | Maximum number of items in the string list. |

### StringValidation

- Kind: structure
- Validation for STRING fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowedValues` | list<string> | yes | length 1..10 | Allowed values for this STRING field. |

### StripeConfigurationInput

- Kind: structure
- Stripe configuration: a restricted API key for the merchant's own Stripe account. You create the restricted key in the Stripe Dashboard. The key must be a restricted key (`rk_live_` or `rk_test_`); a secret key (`sk_`) or a publishable key (`pk_`) is rejected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `restrictedKey` | string | no | length ..512; pattern `^[a-zA-Z0-9_]*$`; model default `""`; sensitive | The restricted key value, supplied inline. Use this when AgentCore should own the secret (MANAGED): the service stores the value in a service-linked Secrets Manager secret. Mutually exclusive with restrictedKeyConfig. |
| `restrictedKeySource` | [SecretSourceType](shapes-4.md#secretsourcetype) | no |  | Where the restricted key is stored. If you provide `restrictedKey` and omit this field, `MANAGED` is used.<br>- `MANAGED` - AgentCore stores the restricted key that you provide in `restrictedKey`.<br>- `EXTERNAL` - The restricted key is in your own Amazon Web Services Secrets Manager secret, referenced by `restrictedKeyConfig`. |
| `restrictedKeyConfig` | [SecretReference](shapes-4.md#secretreference) | no |  | Secrets Manager reference to a restricted key the merchant owns (EXTERNAL). Preferred over restrictedKey: the value never travels through this API, so it stays out of the CloudTrail request body and out of shell history. Mutually exclusive with restrictedKey. |
| `publishableKey` | string | no | length 1..512; pattern `^pk_(live\|test)_[A-Za-z0-9]+$` | The Stripe publishable key, which begins with `pk_live_` or `pk_test_`. Optional. Its mode must match the restricted key's: use `pk_test_` with `rk_test_` and `pk_live_` with `rk_live_`. |

### StripeConfigurationOutput

- Kind: structure
- Stripe configuration output, with the ARN of the secret that holds the restricted key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `restrictedKeyArn` | [Secret](shapes-3.md#secret) | yes |  | Secrets Manager ARN of the restricted key. Always present: a MANUAL provider either points at the merchant's own secret (EXTERNAL) or at the service-linked secret AgentCore wrote (MANAGED). |
| `restrictedKeyJsonKey` | string | no | length 1..128 | The key in the secret's JSON value that holds the restricted key. Present only when the secret stores the restricted key under a named key. |
| `restrictedKeySource` | [SecretSourceType](shapes-4.md#secretsourcetype) | no |  | Where the restricted key is stored.<br>- `MANAGED` - AgentCore stores the restricted key.<br>- `EXTERNAL` - The restricted key is in your own Amazon Web Services Secrets Manager secret. |
| `connectedAccountId` | string | no | length 1..128; pattern `^acct_[a-zA-Z0-9]+$` | The Stripe account the restricted key belongs to. Reserved, and not populated yet: resolving it needs a Stripe GET /v1/account call the service does not make. Treat it as server-written and immutable — no request member sets it, and an update carries the stored value forward untouched. The check that a rotated key still belongs to the same Stripe account is NOT implemented, so do not rely on this field as a control. |
| `publishableKey` | string | no | length 1..512; pattern `^pk_(live\|test)_[A-Za-z0-9]+$` | The Stripe publishable key. Present only if you provided one. |

### StripePrivyConfigurationInput

- Kind: structure
- Stripe Privy configuration — credentials provided by Stripe and Privy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appId` | string | yes | length 1..512; pattern `^[a-zA-Z0-9\-_]+$` | The app ID provided by Privy. |
| `appSecret` | string | no | length ..2048; pattern `^[a-zA-Z0-9+/=\-_\s]*$`; model default `""`; sensitive | The app secret provided by Privy. |
| `appSecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | no |  | The source type of the app secret. Use `MANAGED` if the secret is managed by the service, or `EXTERNAL` if you manage the secret yourself in Amazon Web Services Secrets Manager. |
| `appSecretConfig` | [SecretReference](shapes-4.md#secretreference) | no |  | A reference to the Amazon Web Services Secrets Manager secret that stores the app secret. This includes the secret ID and the JSON key used to extract the app secret value from the secret. Required when `appSecretSource` is set to `EXTERNAL`. |
| `authorizationPrivateKey` | string | no | length ..2048; pattern `^(wallet-auth:)?[a-zA-Z0-9+/=\-_\s]*$`; model default `""`; sensitive | The authorization private key for the Stripe Privy integration. |
| `authorizationPrivateKeySource` | [SecretSourceType](shapes-4.md#secretsourcetype) | no |  | The source type of the authorization private key. Use `MANAGED` if the secret is managed by the service, or `EXTERNAL` if you manage the secret yourself in Amazon Web Services Secrets Manager. |
| `authorizationPrivateKeyConfig` | [SecretReference](shapes-4.md#secretreference) | no |  | A reference to the Amazon Web Services Secrets Manager secret that stores the authorization private key. This includes the secret ID and the JSON key used to extract the authorization private key value from the secret. Required when `authorizationPrivateKeySource` is set to `EXTERNAL`. |
| `authorizationId` | string | yes | length 1..512; pattern `^[a-zA-Z0-9\-_]+$` | The authorization ID for the Stripe Privy integration. |

### StripePrivyConfigurationOutput

- Kind: structure
- Stripe Privy configuration output with secret ARNs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appId` | string | yes | length 1..512; pattern `^[a-zA-Z0-9\-_]+$` | The app ID provided by Privy. |
| `appSecretArn` | [Secret](shapes-3.md#secret) | yes |  |  |
| `appSecretJsonKey` | string | no | length 1..128 | The JSON key used to extract the app secret value from the Amazon Web Services Secrets Manager secret. |
| `appSecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | no |  | The source type of the app secret. Either `MANAGED` if the secret is managed by the service, or `EXTERNAL` if managed by the user in Amazon Web Services Secrets Manager. |
| `authorizationPrivateKeyArn` | [Secret](shapes-3.md#secret) | yes |  |  |
| `authorizationPrivateKeyJsonKey` | string | no | length 1..128 | The JSON key used to extract the authorization private key value from the Amazon Web Services Secrets Manager secret. |
| `authorizationPrivateKeySource` | [SecretSourceType](shapes-4.md#secretsourcetype) | no |  | The source type of the authorization private key. Either `MANAGED` if the secret is managed by the service, or `EXTERNAL` if managed by the user in Amazon Web Services Secrets Manager. |
| `authorizationId` | string | yes | length 1..512; pattern `^[a-zA-Z0-9\-_]+$` | The authorization ID for the Stripe Privy integration. |

### SubscriptionRequiredException

- Kind: structure (error, client, HTTP 403)
- The request failed because it requires an active Amazon Web Services Marketplace subscription that is not present. Subscribe to the required product in Amazon Web Services Marketplace and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `subscriptionUrl` | string | no |  | URL to the Marketplace listing for subscription |
| `productName` | string | no |  | The product requiring subscription |

### SummaryConsolidationOverride

- Kind: structure
- Contains summary consolidation override configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appendToPrompt` | string | yes | length 1..30000; sensitive | The text to append to the prompt for summary consolidation. |
| `modelId` | string | yes |  | The model ID to use for summary consolidation. |

### SummaryOverrideConfigurationInput

- Kind: structure
- Input for summary override configuration in a memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `consolidation` | [SummaryOverrideConsolidationConfigurationInput](shapes-4.md#summaryoverrideconsolidationconfigurationinput) | no |  | The consolidation configuration for a summary override. |

### SummaryOverrideConsolidationConfigurationInput

- Kind: structure
- Input for summary override consolidation configuration in a memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appendToPrompt` | string | yes | length 1..30000; sensitive | The text to append to the prompt for summary consolidation. |
| `modelId` | string | yes |  | The model ID to use for summary consolidation. |

### SynchronizationConfiguration

- Kind: structure
- Configuration for synchronizing registry record metadata from an external source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fromUrl` | [FromUrlSynchronizationConfiguration](shapes-3.md#fromurlsynchronizationconfiguration) | no |  | Configuration for synchronizing from a URL-based source. |

### SynchronizationType

- Kind: enum

| Value | Description |
|---|---|
| `URL` |  |

### SystemManagedBlock

- Kind: structure
- System-managed metadata for rules created by automated processes such as A/B tests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `managedBy` | string | yes |  | The identifier of the system or process that manages this rule. |

### TargetConfiguration

- Kind: union
- The configuration for a gateway target. This structure defines how the gateway connects to and interacts with the target endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mcp` | [McpTargetConfiguration](shapes-4.md#mcptargetconfiguration) | no |  | The Model Context Protocol (MCP) configuration for the target. This configuration defines how the gateway uses MCP to communicate with the target. |
| `http` | [HttpTargetConfiguration](shapes-4.md#httptargetconfiguration) | no |  | The HTTP target configuration. Use this to route gateway requests to an HTTP-based endpoint such as an AgentCore Runtime. |
| `inference` | [InferenceTargetConfiguration](shapes-3.md#inferencetargetconfiguration) | no |  | The inference configuration for the target. This configuration routes requests to a large language model (LLM) provider. |

### TargetProtocolType

- Kind: enum

| Value | Description |
|---|---|
| `MCP` |  |
| `HTTP` |  |

### TargetStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `UPDATING` |  |
| `UPDATE_UNSUCCESSFUL` |  |
| `DELETING` |  |
| `READY` |  |
| `FAILED` |  |
| `SYNCHRONIZING` |  |
| `SYNCHRONIZE_UNSUCCESSFUL` |  |
| `CREATE_PENDING_AUTH` |  |
| `UPDATE_PENDING_AUTH` |  |
| `SYNCHRONIZE_PENDING_AUTH` |  |

### TargetSummary

- Kind: structure
- Contains summary information about a gateway target. A target represents an endpoint that the gateway can connect to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the target. |
| `name` | string | yes | pattern `^([0-9a-zA-Z][-]?){1,100}$`; sensitive | The name of the target. |
| `status` | [TargetStatus](shapes-4.md#targetstatus) | yes |  | The current status of the target. |
| `description` | string | no | length 1..200; sensitive | The description of the target. |
| `createdAt` | timestamp | yes |  | The timestamp when the target was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the target was last updated. |
| `resourcePriority` | integer | no | range 0..1000 | Priority for resolving resource URI conflicts across targets. Lower values take precedence. Defaults to 1000 when not set. |
| `lastSynchronizedAt` | timestamp | no |  | The timestamp when the target was last synchronized. |
| `authorizationData` | [AuthorizationData](shapes-2.md#authorizationdata) | no |  |  |
| `targetType` | [TargetType](shapes-4.md#targettype) | no |  | The type of the target. |
| `listingMode` | [ListingMode](shapes-2.md#listingmode) | no |  | The listing mode for the target. MCP resources for `DEFAULT` targets are cached at the control plane for faster access. MCP resources for `DYNAMIC` targets are retrieved dynamically when listing tools. |

### TargetTrafficSplitEntry

- Kind: structure
- An entry in a target traffic split configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetName` | string | yes | pattern `^([0-9a-zA-Z][-]?){1,100}$`; sensitive | The name of the target to route traffic to. |
| `model` | string | no | length 1..2048; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-._/@:]*$` | The model ID to send to the target for this variant. Supported only for inference targets. If you don't specify a model, the gateway sends the model from the original request. |
| `fallback` | [Fallback](shapes-1.md#fallback) | no |  | The fallback configuration for this variant. Supported only for inference targets. |
| `name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9]([a-zA-Z0-9-]{0,62}[a-zA-Z0-9])?$` | The name of this traffic split variant. |
| `weight` | integer | yes | range 1..99 | The percentage of traffic to route to this variant. |
| `description` | string | no | length 1..200 | The description of this traffic split variant. |
| `metadata` | map<string, string> | no | length ..25 | Key-value metadata associated with this traffic split variant. |

### TargetType

- Kind: enum

| Value | Description |
|---|---|
| `OPEN_API_SCHEMA` |  |
| `SMITHY_MODEL` |  |
| `MCP_SERVER` |  |
| `LAMBDA` |  |
| `API_GATEWAY` |  |
| `CONNECTOR` |  |
| `AGENTCORE_RUNTIME` |  |
| `PASSTHROUGH` |  |
| `PROVIDER` |  |
| `HTTP_CONNECTOR` |  |

### ThrottledException

- Kind: structure (error, client, HTTP 429)
- API rate limit has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- This exception is thrown when the number of requests exceeds the limit

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### TimeBasedTrigger

- Kind: structure
- Trigger configuration based on time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idleSessionTimeout` | integer | no |  | Idle session timeout (seconds) that triggers memory processing. |

### TimeBasedTriggerInput

- Kind: structure
- Trigger configuration based on time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idleSessionTimeout` | integer | no | range 10..3000; model default `20` | Idle session timeout (seconds) that triggers memory processing. |

### TokenBasedTrigger

- Kind: structure
- Trigger configuration based on tokens.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tokenCount` | integer | no |  | Number of tokens that trigger memory processing. |

### TokenBasedTriggerInput

- Kind: structure
- Trigger configuration based on tokens.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tokenCount` | integer | no | range 100..500000; model default `5000` | Number of tokens that trigger memory processing. |

### TokenExchangeGrantTypeConfigType

- Kind: structure
- Configuration for RFC 8693 token exchange.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actorTokenContent` | [ActorTokenContentType](shapes-1.md#actortokencontenttype) | yes |  | The content type for the actor token in the token exchange. |
| `actorTokenScopes` | list<string> | no |  | The scopes for the actor token. Only valid when actorTokenContent is M2M. |

### ToolDefinition

- Kind: structure
- A tool definition for a gateway target. This structure defines a tool that the target exposes through the Model Context Protocol.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the tool. This name identifies the tool in the Model Context Protocol. |
| `description` | string | yes |  | The description of the tool. This description provides information about the purpose and usage of the tool. |
| `inputSchema` | [SchemaDefinition](shapes-3.md#schemadefinition) | yes |  | The input schema for the tool. This schema defines the structure of the input that the tool accepts. |
| `outputSchema` | [SchemaDefinition](shapes-3.md#schemadefinition) | no |  | The output schema for the tool. This schema defines the structure of the output that the tool produces. |

### ToolSchema

- Kind: union
- A tool schema for a gateway target. This structure defines the schema for a tool that the target exposes through the Model Context Protocol.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [S3Configuration](shapes-3.md#s3configuration) | no |  | The Amazon S3 location of the tool schema. This location contains the schema definition file. |
| `inlinePayload` | list<[ToolDefinition](shapes-4.md#tooldefinition)> | no |  | The inline payload of the tool schema. This payload contains the schema definition directly in the request. |

### ToolsDefinition

- Kind: structure
- The tools definition for an MCP descriptor. Contains the protocol version and inline content describing the available tools.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `protocolVersion` | string | no | length 1..255 | The protocol version of the tools definition based on the MCP protocol specification. If not specified, the version is auto-detected from the content. |
| `inlineContent` | string | no | length 1..102400 | The JSON content containing the MCP tools definition, conforming to the MCP protocol specification. |

### ToolsFileSystemConfiguration

- Kind: union
- Specifies a file system to mount into the session by providing exactly one of the following:<br>- `s3FilesConfiguration` - Mounts an Amazon Simple Storage Service (Amazon S3) Files access point.<br>- `efsConfiguration` - Mounts an Amazon Elastic File System (Amazon EFS) access point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3FilesConfiguration` | [S3FilesConfiguration](shapes-3.md#s3filesconfiguration) | no |  | The configuration for mounting your own Amazon Simple Storage Service (Amazon S3) Files access point into the session. |
| `efsConfiguration` | [EfsConfiguration](shapes-1.md#efsconfiguration) | no |  | The configuration for mounting your own Amazon Elastic File System (Amazon EFS) access point into the session. |

### TrafficSplitEntry

- Kind: structure
- An entry in a traffic split configuration, defining a named variant with a weight and configuration bundle reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9]([a-zA-Z0-9-]{0,62}[a-zA-Z0-9])?$` | The name of this traffic split variant. |
| `weight` | integer | yes | range 1..99 | The percentage of traffic to route to this variant. Weights across all entries must sum to 100. |
| `configurationBundle` | [ConfigurationBundleReference](shapes-1.md#configurationbundlereference) | yes |  | The configuration bundle reference for this variant. |
| `description` | string | no | length 1..200 | The description of this traffic split variant. |
| `metadata` | map<string, string> | no | length ..25 | Key-value metadata associated with this traffic split variant. |

### TriggerCondition

- Kind: union
- Condition that triggers memory processing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `messageBasedTrigger` | [MessageBasedTrigger](shapes-2.md#messagebasedtrigger) | no |  | Message based trigger configuration. |
| `tokenBasedTrigger` | [TokenBasedTrigger](shapes-4.md#tokenbasedtrigger) | no |  | Token based trigger configuration. |
| `timeBasedTrigger` | [TimeBasedTrigger](shapes-4.md#timebasedtrigger) | no |  | Time based trigger configuration. |

### TriggerConditionInput

- Kind: union
- Condition that triggers memory processing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `messageBasedTrigger` | [MessageBasedTriggerInput](shapes-2.md#messagebasedtriggerinput) | no |  | Message based trigger configuration. |
| `tokenBasedTrigger` | [TokenBasedTriggerInput](shapes-4.md#tokenbasedtriggerinput) | no |  | Token based trigger configuration. |
| `timeBasedTrigger` | [TimeBasedTriggerInput](shapes-4.md#timebasedtriggerinput) | no |  | Time based trigger configuration. |

### UnauthorizedException

- Kind: structure (error, client, HTTP 401)
- This exception is thrown when the JWT bearer token is invalid or not found for OAuth bearer token based access

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### UpdatedA2aDescriptor

- Kind: structure
- Wrapper for updating an A2A descriptor with PATCH semantics. When present, the A2A descriptor is replaced with the provided value. When absent, the A2A descriptor is left unchanged. To unset, include the wrapper with the value set to null.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [A2aDescriptor](shapes-1.md#a2adescriptor) | no |  | The updated A2A descriptor value. |

### UpdatedAgentSkillsDescriptor

- Kind: structure
- Wrapper for updating an agent skills descriptor with PATCH semantics. When present with a value, individual fields can be updated independently. When present with a null value, the entire agent skills descriptor is unset. When absent, the agent skills descriptor is left unchanged.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [UpdatedAgentSkillsDescriptorFields](shapes-4.md#updatedagentskillsdescriptorfields) | no |  | The updated agent skills descriptor fields. |

### UpdatedAgentSkillsDescriptorFields

- Kind: structure
- Individual agent skills descriptor fields that can be updated independently.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `skillMd` | [UpdatedSkillMdDefinition](shapes-4.md#updatedskillmddefinition) | no |  | The updated skill markdown definition. |
| `skillDefinition` | [UpdatedSkillDefinition](shapes-4.md#updatedskilldefinition) | no |  | The updated skill definition. |

### UpdatedApprovalConfiguration

- Kind: structure
- Wrapper for updating an optional approval configuration field with PATCH semantics. When present in an update request, the approval configuration is replaced with the provided value. When absent, the approval configuration is left unchanged.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [ApprovalConfiguration](shapes-1.md#approvalconfiguration) | no |  | The updated approval configuration value. Set to `null` to unset the approval configuration. |

### UpdatedAuthorizerConfiguration

- Kind: structure
- Wrapper for updating an optional AuthorizerConfiguration field with PATCH semantics. When present in an update request, the authorizer configuration is replaced with optionalValue. When absent, the authorizer configuration is left unchanged. To unset, include the wrapper with optionalValue not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [AuthorizerConfiguration](shapes-4.md#authorizerconfiguration) | no |  | The updated authorizer configuration value. If not specified, it will clear the current authorizer configuration of the resource. |

### UpdatedCustomDescriptor

- Kind: structure
- Wrapper for updating a custom descriptor with PATCH semantics. When present, the custom descriptor is replaced with the provided value. When absent, the custom descriptor is left unchanged. To unset, include the wrapper with the value set to null.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [CustomDescriptor](shapes-1.md#customdescriptor) | no |  | The updated custom descriptor value. |

### UpdatedDescription

- Kind: structure
- Wrapper for updating an optional Description field with PATCH semantics. When present in an update request, the description is replaced with optionalValue. When absent, the description is left unchanged. To unset the description, include the wrapper with optionalValue not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | string | no | length 1..4096; sensitive | Represents an optional value that is used to update the human-readable description of the resource. If not specified, it will clear the current description of the resource. |

### UpdatedDescriptors

- Kind: structure
- Wrapper for updating an optional descriptors field with PATCH semantics. When present with a value, individual descriptors can be updated. When present with a null value, all descriptors are unset. When absent, descriptors are left unchanged.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [UpdatedDescriptorsUnion](shapes-4.md#updateddescriptorsunion) | no |  | The updated descriptors value. Contains per-descriptor-type wrappers that are each independently updatable. |

### UpdatedDescriptorsUnion

- Kind: structure
- Contains per-descriptor-type wrappers for updating descriptors. Each descriptor type can be updated independently.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mcp` | [UpdatedMcpDescriptor](shapes-4.md#updatedmcpdescriptor) | no |  | The updated MCP descriptor. |
| `a2a` | [UpdatedA2aDescriptor](shapes-4.md#updateda2adescriptor) | no |  | The updated A2A descriptor. |
| `custom` | [UpdatedCustomDescriptor](shapes-4.md#updatedcustomdescriptor) | no |  | The updated custom descriptor. |
| `agentSkills` | [UpdatedAgentSkillsDescriptor](shapes-4.md#updatedagentskillsdescriptor) | no |  | The updated agent skills descriptor. |

### UpdatedHarnessEnvironmentArtifact

- Kind: structure
- Wrapper for updating the environment artifact configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [HarnessEnvironmentArtifact](shapes-2.md#harnessenvironmentartifact) | no |  | The updated environment artifact value, or null to clear the existing configuration. |

### UpdatedHarnessMemoryConfiguration

- Kind: structure
- Wrapper for updating the memory configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [HarnessMemoryConfiguration](shapes-2.md#harnessmemoryconfiguration) | no |  | The updated memory configuration value, or null to clear the existing configuration. |

### UpdatedMcpDescriptor

- Kind: structure
- Wrapper for updating an MCP descriptor with PATCH semantics. When present with a value, individual MCP fields can be updated independently. When present with a null value, the entire MCP descriptor is unset. When absent, the MCP descriptor is left unchanged.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [UpdatedMcpDescriptorFields](shapes-4.md#updatedmcpdescriptorfields) | no |  | The updated MCP descriptor fields. |

### UpdatedMcpDescriptorFields

- Kind: structure
- Individual MCP descriptor fields that can be updated independently.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `server` | [UpdatedServerDefinition](shapes-4.md#updatedserverdefinition) | no |  | The updated server definition for the MCP descriptor. |
| `tools` | [UpdatedToolsDefinition](shapes-4.md#updatedtoolsdefinition) | no |  | The updated tools definition for the MCP descriptor. |

### UpdatedServerDefinition

- Kind: structure
- Wrapper for updating a server definition with PATCH semantics. When present, the server definition is replaced with the provided value. When absent, the server definition is left unchanged. To unset, include the wrapper with the value set to null.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [ServerDefinition](shapes-4.md#serverdefinition) | no |  | The updated server definition value. |

### UpdatedSkillDefinition

- Kind: structure
- Wrapper for updating a skill definition with PATCH semantics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [SkillDefinition](shapes-4.md#skilldefinition) | no |  | The updated skill definition value. |

### UpdatedSkillMdDefinition

- Kind: structure
- Wrapper for updating a skill markdown definition with PATCH semantics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [SkillMdDefinition](shapes-4.md#skillmddefinition) | no |  | The updated skill markdown definition value. |

### UpdatedSynchronizationConfiguration

- Kind: structure
- Wrapper for updating the synchronization configuration with PATCH semantics. Must be matched with `UpdatedSynchronizationType`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [SynchronizationConfiguration](shapes-4.md#synchronizationconfiguration) | no |  | The updated synchronization configuration value. |

### UpdatedSynchronizationType

- Kind: structure
- Wrapper for updating the synchronization type with PATCH semantics. Must be matched with `UpdatedSynchronizationConfiguration`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [SynchronizationType](shapes-4.md#synchronizationtype) | no |  | The updated synchronization type value. |

### UpdatedToolsDefinition

- Kind: structure
- Wrapper for updating a tools definition with PATCH semantics. When present, the tools definition is replaced with the provided value. When absent, the tools definition is left unchanged. To unset, include the wrapper with the value set to null.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [ToolsDefinition](shapes-4.md#toolsdefinition) | no |  | The updated tools definition value. |

### UserPreferenceConsolidationOverride

- Kind: structure
- Contains user preference consolidation override configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appendToPrompt` | string | yes | length 1..30000; sensitive | The text to append to the prompt for user preference consolidation. |
| `modelId` | string | yes |  | The model ID to use for user preference consolidation. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
