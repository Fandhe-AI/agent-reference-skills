---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/agent-registry-control/service/2025-12-01/agent-registry-control-2025-12-01.json
---

# Agent Registry Control data types (agent-registry-control) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `agent-registry-control`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/agent-registry-control/service/2025-12-01/agent-registry-control-2025-12-01.json#L43-L53 (shape `AgUiDescriptor`, lines 43-53 of the model file, verbatim):

```json
    "com.amazonaws.agentregistrycontrol#AgUiDescriptor": {
      "type": "structure",
      "members": {
        "source": {
          "target": "com.amazonaws.agentregistrycontrol#DescriptorSource"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>A registry record descriptor for the AG-UI (Agent-User Interaction) protocol.</p>"
      }
    },
```

## Options / Props

### A2aAgentCardDescriptor

- Kind: structure
- Descriptor that defines the content of an A2A (Agent-to-Agent) agent card registry record. The content is validated against the A2A protocol schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | string | no | length 1..102400; sensitive | The A2A agent card content, serialized as descriptor payload data. |
| `dataSchemaVersion` | string | no | length 1..255 | The schema version of the descriptor payload. |
| `source` | [DescriptorSource](shapes-1.md#descriptorsource) | no |  | The optional source configuration used to synchronize the A2A agent card descriptor content. |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The caller is not authorized to perform the requested action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..2048; pattern `^[\s\S]+$` |  |

### AgUiDescriptor

- Kind: structure
- A registry record descriptor for the AG-UI (Agent-User Interaction) protocol.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [DescriptorSource](shapes-1.md#descriptorsource) | no |  |  |

### AgentCoreGatewayProtocolType

- Kind: enum

| Value | Description |
|---|---|
| `MCP` |  |

### AgentCoreGatewaySourceDetails

- Kind: structure
- The source details for a registry record that was auto-detected from an Amazon Bedrock AgentCore Gateway resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `protocolType` | [AgentCoreGatewayProtocolType](shapes-1.md#agentcoregatewayprotocoltype) | no |  | The protocol type of the AgentCore Gateway resource that the registry record was detected from, for example `MCP`. |
| `authorizerType` | string | no |  | The type of authorizer configured on the AgentCore Gateway resource that the registry record was detected from. |
| `authorizerConfiguration` | [AuthorizerConfiguration](shapes-1.md#authorizerconfiguration) | no |  |  |
| `workloadIdentityDetails` | [WorkloadIdentityDetails](shapes-1.md#workloadidentitydetails) | no |  | The workload identity details for the AgentCore Gateway resource. Present when the gateway has a workload identity configured. |
| `workloadIdentityTemplateArn` | string | no | length 1..1011 | The Amazon Resource Name (ARN) of the IAM workload identity template associated with the AgentCore Gateway resource. Present when the gateway has a workload identity template configured. Otherwise, this field is absent. |

### AgentCoreRuntimeProtocolConfiguration

- Kind: structure
- The protocol configuration of an AgentCore Runtime resource that a registry record was auto-detected from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serverProtocol` | [AgentCoreRuntimeServerProtocol](shapes-1.md#agentcoreruntimeserverprotocol) | no |  | The server protocol used by the AgentCore Runtime, such as `MCP`, `HTTP`, `A2A`, or `AGUI`. |

### AgentCoreRuntimeServerProtocol

- Kind: enum

| Value | Description |
|---|---|
| `HTTP` |  |
| `A2A` |  |
| `MCP` |  |
| `AGUI` |  |

### AgentCoreRuntimeSourceDetails

- Kind: structure
- The source details for a registry record that was auto-detected from an Amazon Bedrock AgentCore Runtime resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `protocolConfiguration` | [AgentCoreRuntimeProtocolConfiguration](shapes-1.md#agentcoreruntimeprotocolconfiguration) | no |  | The protocol configuration of the AgentCore Runtime resource that the registry record was detected from. |
| `authorizerConfiguration` | [AuthorizerConfiguration](shapes-1.md#authorizerconfiguration) | no |  |  |
| `workloadIdentityDetails` | [WorkloadIdentityDetails](shapes-1.md#workloadidentitydetails) | no |  | The workload identity details for the AgentCore Runtime resource. Present when the runtime has a workload identity configured. |
| `workloadIdentityTemplateArn` | string | no | length 1..1011 | The Amazon Resource Name (ARN) of the IAM workload identity template associated with the AgentCore Runtime resource. Present when the runtime has a workload identity template configured. Otherwise, this field is absent. |

### AgentSkillsAdditionalData

- Kind: structure
- Additional data associated with an agent skills definition descriptor: the skill's SKILL.md and the source that the registry synchronizes the skill from. A record synchronizes from one source at most, either `skillMd.source` for SKILL.md only or `skillPackage.source` for the full skill package. When the record has a skill package or a synchronized source, the registry sets `skillMd.data` from the SKILL.md in that package or source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `skillMd` | [AgentSkillsMdDescriptor](shapes-1.md#agentskillsmddescriptor) | no |  | The markdown skill content associated with an agent skills definition. |
| `skillPackage` | [AgentSkillsPackageDescriptor](shapes-1.md#agentskillspackagedescriptor) | no |  | The source that the registry synchronizes the full skill package from. The registry validates and stores the package, sets `skillMd.data` from its SKILL.md, and returns the package in the `artifact` member of `GetRegistryRecord`. You can't set both this source and `skillMd.source`. |
| `repositoryProvider` | [AgentSkillsRepositoryProvider](shapes-1.md#agentskillsrepositoryprovider) | no |  | The repository provider of the record's skill source. Set it to `GITHUB` when `skillMd.source` or `skillPackage.source` is a GitHub folder URL. The registry treats an `https://` source as a GitHub source only when this member is set. Don't set it for an Amazon S3 source. |
| `sourceConfiguration` | [AgentSkillsSourceConfiguration](shapes-1.md#agentskillssourceconfiguration) | no |  | The provider-specific settings of the record's skill source. For an Amazon S3 source, `s3.bucketOwnerAccountId` specifies the account that owns the source bucket. |

### AgentSkillsDefinitionDescriptor

- Kind: structure
- Descriptor that defines an agent skills registry record and its associated content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | string | no | length 1..102400; sensitive | The agent skills definition content, serialized as descriptor payload data. |
| `dataSchemaVersion` | string | no | length 1..255 | The schema version of the descriptor payload. |
| `additionalData` | [AgentSkillsAdditionalData](shapes-1.md#agentskillsadditionaldata) | no |  | Additional data associated with the agent skills definition descriptor. |

### AgentSkillsMdDescriptor

- Kind: structure
- Markdown-format descriptor containing an agent skills document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | string | no | length 1..102400; sensitive | The agent skills markdown content, serialized as descriptor payload data. |
| `dataSchemaVersion` | string | no | length 1..255 | The schema version of the descriptor payload. |
| `source` | [DescriptorSource](shapes-1.md#descriptorsource) | no |  | The optional source of the skill's SKILL.md only. The registry synchronizes the SKILL.md from this source into `data`. Specify an `s3://` URL of a SKILL.md object, or a GitHub folder URL together with `repositoryProvider` set to `GITHUB`. The registry rejects a new `https://` URL without `repositoryProvider`, and you can't set both this source and `skillPackage.source`. |

### AgentSkillsPackageDescriptor

- Kind: structure
- Descriptor that names the source that the registry synchronizes a full skill package from. It holds only the source. The record's `artifact` member returns the package that the registry reads from this source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [DescriptorSource](shapes-1.md#descriptorsource) | no |  | The source of the skill package. Specify an `s3://` URL of a ZIP object, or a GitHub folder URL together with `repositoryProvider` set to `GITHUB`. For a GitHub folder, the registry builds the package from every file in the folder. |

### AgentSkillsRepositoryProvider

- Kind: enum
- The repository provider of a skill source. `GITHUB` covers GitHub.com, GitHub Enterprise Cloud with data residency (`*.ghe.com`), and GitHub Enterprise Server hosts that are reachable from the internet.

| Value | Description |
|---|---|
| `GITHUB` |  |

### AgentSkillsSourceConfiguration

- Kind: union
- The provider-specific settings of a skill source. Specify the member that matches the source's provider, such as `s3` for an Amazon S3 source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [S3SourceConfiguration](shapes-1.md#s3sourceconfiguration) | no |  | The settings of an Amazon S3 source. |

### ApprovalConfiguration

- Kind: structure
- Configuration for the registry's record approval workflow. Controls whether records submitted for approval require manual review before they become approved and discoverable, or are auto-approved. When no auto-approval rules are configured, submitted records require manual review.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autoApprovalRules` | list<[AutoApprovalRule](shapes-1.md#autoapprovalrule)> | no | length ..10 | The rules that determine which registry records are automatically approved on submission. When omitted or empty, submitted records require manual review. |

### AssociationApprovalStatus

- Kind: enum
- A curator's decision on a publisher association: `APPROVED` or `REJECTED`.

| Value | Description |
|---|---|
| `APPROVED` |  |
| `REJECTED` |  |

### AssociationStatus

- Kind: enum
- The status of an association between a registry record and a publisher:<br>- `PENDING_APPROVAL` - The association is waiting for a curator to approve or reject it.<br>- `APPROVED` - A curator approved the association.<br>- `REJECTED` - A curator rejected the association.<br>- `SUSPENDED` - The association was approved but is suspended, for example because the publisher's domain could no longer be verified. `statusReason`, when present, describes why.

| Value | Description |
|---|---|
| `PENDING_APPROVAL` |  |
| `APPROVED` |  |
| `REJECTED` |  |
| `SUSPENDED` |  |

### AuthorizationData

- Kind: union
- The authorization that a user must complete before a registry record can synchronize from its source. Only `CreateRegistryRecord` and `UpdateRegistryRecord` return it. `GetRegistryRecord` and `ListRegistryRecords` never do.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauth2` | [OAuth2AuthorizationData](shapes-1.md#oauth2authorizationdata) | no |  | The OAuth 2.0 authorization that a GitHub user must approve. |

### AuthorizerConfiguration

- Kind: union
- The authorizer configuration for a registry. Exactly one member is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customJWTAuthorizer` | [CustomJWTAuthorizerConfiguration](shapes-1.md#customjwtauthorizerconfiguration) | no |  | Configuration for a custom JWT authorizer. |

### AuthorizingClaimMatchValueType

- Kind: structure
- The value and match operator used to authorize a claim during JWT validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `claimMatchValue` | [ClaimMatchValueType](shapes-1.md#claimmatchvaluetype) | yes |  | The expected value or values that the claim is compared against. |
| `claimMatchOperator` | [ClaimMatchOperatorType](shapes-1.md#claimmatchoperatortype) | yes |  | The operator used to compare the claim value against the expected value. |

### AutoApprovalRule

- Kind: enum

| Value | Description |
|---|---|
| `APPROVE_ALL` |  |

### AutoDetection

- Kind: structure
- The auto-detection properties for a registry, including the requested configuration and the current detection status. When auto-detection is enabled and the scope preconditions are met, the registry is automatically populated with discovered resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [AutoDetectionConfiguration](shapes-1.md#autodetectionconfiguration) | yes |  | The auto-detection settings that control how resources are discovered for the registry. |
| `status` | [AutoDetectionStatus](shapes-1.md#autodetectionstatus) | yes |  | The current auto-detection status. `ACTIVE` indicates that the registry is actively being populated with detected resources. `INACTIVE` indicates that the preconditions required at the configured scope are not currently met. |
| `statusReason` | string | no |  | A human-readable explanation of the current auto-detection status. Typically populated when the status requires additional context. |

### AutoDetectionConfiguration

- Kind: structure
- The customer-defined auto-detection settings for a registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scope` | [AutoDetectionScope](shapes-1.md#autodetectionscope) | yes |  | The registry detects resources from this source. Valid values are:<br>- `ORGANIZATION` – Sources resources from the management account and all member accounts of an Amazon Web Services organization.<br>- `ACCOUNT` – Sources resources from only the Amazon Web Services account that owns the registry, and doesn't require an organization. |
| `enabled` | boolean | yes |  | Specifies whether auto-detection is requested for the registry. Setting this to `true` is necessary but not sufficient for auto-detection to become active; the preconditions of the configured scope must also be met. |

### AutoDetectionScope

- Kind: enum

| Value | Description |
|---|---|
| `ORGANIZATION` |  |
| `ACCOUNT` |  |

### AutoDetectionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |

### BotCategory

- Kind: enum
- The category that describes a web bot's purpose. The categories follow AWS WAF Bot Control bot categories. Valid values:<br>- `advertising` - Bots used for advertising, such as third-party ad services that access a website programmatically.<br>- `archiver` - Bots that crawl the web and capture content to create archives.<br>- `content_fetcher` - Bots that visit a website on behalf of a user to fetch content, such as RSS feeds, or to verify content.<br>- `email_client` - Bots that check links in emails, such as those run by email providers to flag suspicious emails.<br>- `http_library` - Requests generated by the HTTP libraries of programming languages, such as API clients.<br>- `link_checker` - Bots that check for broken links.<br>- `miscellaneous` - Bots that don't match another category.<br>- `monitoring` - Bots that periodically access a website to monitor performance and uptime.<br>- `page_preview` - Bots that generate page and link previews when content is shared on messaging, social media, or collaboration tools.<br>- `scraping_framework` - Bots from web scraping frameworks that automate crawling and extracting website content.<br>- `search_engine` - Bots that crawl websites to index content for search engine results.<br>- `security` - Bots that scan web applications for vulnerabilities or perform security audits.<br>- `seo` - Bots that crawl a website to help improve its search engine rankings.<br>- `social_media` - Bots that social media platforms use to provide content summaries when users share content.<br>- `ai_training` - AI bots that collect content to train AI models.<br>- `ai_search` - AI bots that retrieve content to answer AI search queries.<br>- `ai_assistant` - AI bots that access content on behalf of a user's AI assistant or agent.<br>- `ai_content_optimization` - AI bots that analyze content to optimize it for AI-generated results.

| Value | Description |
|---|---|
| `advertising` |  |
| `archiver` |  |
| `content_fetcher` |  |
| `email_client` |  |
| `http_library` |  |
| `link_checker` |  |
| `miscellaneous` |  |
| `monitoring` |  |
| `page_preview` |  |
| `scraping_framework` |  |
| `search_engine` |  |
| `security` |  |
| `seo` |  |
| `social_media` |  |
| `ai_training` |  |
| `ai_search` |  |
| `ai_assistant` |  |
| `ai_content_optimization` |  |

### ClaimMatchOperatorType

- Kind: enum
- The operator used to compare a claim value against the expected value during JWT validation.

| Value | Description |
|---|---|
| `EQUALS` |  |
| `CONTAINS` |  |
| `CONTAINS_ANY` |  |

### ClaimMatchValueType

- Kind: union
- The expected value used to match a claim. Exactly one member is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `matchValueString` | string | no | length 1..255; pattern `^[A-Za-z0-9_.:/-]+$` | A single string value to match the claim against. |
| `matchValueStringList` | list<string> | no | length 1.. | A list of string values to match the claim against. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with the current state of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..2048; pattern `^[\s\S]+$` |  |

### CustomClaimValidationType

- Kind: structure
- A validation rule applied to a single claim of an inbound JWT.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inboundTokenClaimName` | string | yes | length 1..255; pattern `^[A-Za-z0-9_.-:]+$` | The name of the claim in the inbound token to validate. |
| `inboundTokenClaimValueType` | [InboundTokenClaimValueType](shapes-1.md#inboundtokenclaimvaluetype) | yes |  | The value type of the claim in the inbound token, either a string or an array of strings. |
| `authorizingClaimMatchValue` | [AuthorizingClaimMatchValueType](shapes-1.md#authorizingclaimmatchvaluetype) | yes |  | The value and match operator used to authorize the claim. |

### CustomDescriptor

- Kind: structure
- Custom descriptor for user-defined content

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | string | no | length 1..102400; sensitive | The custom descriptor content, serialized as descriptor payload data. |

### CustomJWTAuthorizerConfiguration

- Kind: structure
- Configuration for a custom JWT authorizer that validates inbound bearer tokens against an OpenID Connect identity provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `discoveryUrl` | string | yes | length 1..2048; pattern `^[^\s?#]+/\.well-known/(openid-configuration\|oauth-authorization-server)(/[^\s?#]+)?$` | The OpenID Connect discovery or OAuth 2.0 authorization server metadata URL used to retrieve the identity provider's metadata and signing keys. |
| `allowedAudience` | list<string> | no | length 1.. | The audience values accepted during JWT validation. A token is rejected if none of its audience claims match. |
| `allowedClients` | list<string> | no | length 1.. | The client identifiers accepted during JWT validation. A token is rejected if it was not issued to one of these clients. |
| `allowedScopes` | list<string> | no | length 1.. | The scopes accepted during JWT validation. A token is rejected if it does not carry one of these scopes. |
| `customClaims` | list<[CustomClaimValidationType](shapes-1.md#customclaimvalidationtype)> | no | length 1.. | Additional custom claim validations applied to the inbound JWT. |
| `privateEndpoint` | [PrivateEndpoint](shapes-1.md#privateendpoint) | no |  | The private endpoint used to reach the identity provider's discovery URL over a private network path. |
| `privateEndpointOverrides` | list<[PrivateEndpointOverride](shapes-1.md#privateendpointoverride)> | no | length ..5 | Per-domain private endpoint overrides that route specific identity provider domains through distinct private endpoints. |

### CustomMetadataSchemaComplianceStatus

- Kind: enum
- Indicates whether a registry record's custom metadata conforms to the registry's current schema. `COMPLIANT` means all required fields are present and all values match their declared types. `NON_COMPLIANT` means the metadata does not satisfy the current schema, for example because the schema was updated after the record was last modified.

| Value | Description |
|---|---|
| `COMPLIANT` |  |
| `NON_COMPLIANT` |  |

### CustomMetadataSchemaConfiguration

- Kind: structure
- The custom metadata fields that records in the registry can carry. `defaultSchema` defines the common attributes for every record type, and `recordTypeSchemaOverrides` adds fields for individual record types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `defaultSchema` | string | no | length 1..16384; sensitive | A JSON Schema with the common attributes: fields that records of every record type can carry. |
| `recordTypeSchemaOverrides` | list<[RecordTypeSchemaOverride](shapes-1.md#recordtypeschemaoverride)> | no | length ..10 | The fields for individual record types. Records of a record type can carry the common attributes defined in `defaultSchema` plus that record type's fields. |

### DependencyException

- Kind: structure (error, server, HTTP 503)
- A service that the request depends on returned an error or was unavailable. Retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DescriptorSource

- Kind: structure
- The source configuration that defines where descriptor content is retrieved from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fromUrl` | [DescriptorSourceFromUrl](shapes-1.md#descriptorsourcefromurl) | no |  | URL-based descriptor source, populated when descriptor content is synchronized from a URL. |

### DescriptorSourceFromUrl

- Kind: structure
- URL-based descriptor source configuration, with credential provider configurations for authenticated URL retrieval.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | yes | length 1..2048; pattern `^(https\|s3)://.*$` | The URL from which the descriptor content is retrieved. For an agent skill source, specify an `s3://` URL of an object in a bucket in the same Amazon Web Services Region as the registry. For a GitHub skill source, specify a GitHub folder URL in the form `https://host/owner/repo/tree/branch-or-tag/path`. Other descriptor sources use `https://` URLs. |
| `credentialProviderConfigurations` | list<[RegistryRecordCredentialProviderConfiguration](shapes-1.md#registryrecordcredentialproviderconfiguration)> | no | length ..1 | The credential providers used to authenticate when fetching descriptor content from the source URL. |

### Descriptors

- Kind: structure
- The typed set of descriptors for a registry record. Exactly one descriptor field is populated based on the record type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mcpServer` | [McpServerDescriptor](shapes-1.md#mcpserverdescriptor) | no |  | The MCP server descriptor, populated when the record type is MCP. |
| `a2aAgentCard` | [A2aAgentCardDescriptor](shapes-1.md#a2aagentcarddescriptor) | no |  | The A2A agent card descriptor, populated when the record type is AGENT. |
| `agentSkillsDefinition` | [AgentSkillsDefinitionDescriptor](shapes-1.md#agentskillsdefinitiondescriptor) | no |  | The agent skills definition descriptor, populated when the record type is SKILL. |
| `custom` | [CustomDescriptor](shapes-1.md#customdescriptor) | no |  | The custom descriptor, populated when the record type is CUSTOM. |
| `http` | [HttpDescriptor](shapes-1.md#httpdescriptor) | no |  | The HTTP descriptor, populated for records detected from an HTTP protocol source. |
| `agui` | [AgUiDescriptor](shapes-1.md#aguidescriptor) | no |  | The AG-UI descriptor, populated for records detected from an AG-UI protocol source. |
| `signatureAgentCard` | [SignatureAgentCardDescriptor](shapes-1.md#signatureagentcarddescriptor) | no |  | The signature agent card descriptor, populated when the record type is WEB_BOT. |

### DiscoveryConfiguration

- Kind: structure
- Discovery configuration for the registry. Controls how consumers are authorized to search the registry and invoke its MCP endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authorizerConfiguration` | [AuthorizerConfiguration](shapes-1.md#authorizerconfiguration) | no |  | The authorizer configuration for the registry. Required when authorizerType is CUSTOM_JWT. |
| `authorizerType` | [RegistryAuthorizerType](shapes-1.md#registryauthorizertype) | no |  | The type of authorizer that controls how consumers access the registry's search and MCP invoke operations. |

### DomainChallenge

- Kind: structure
- The Domain Name System (DNS) TXT record that you create to prove that you control a publisher's domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recordName` | string | yes | length 1..512 | The name of the DNS TXT record to create, such as `_acme-challenge.example.com`. |
| `recordValue` | string | yes | length 1..1024 | The value to publish in the DNS TXT record. A new value is issued each time verification restarts, and earlier values no longer verify the domain. |

### EncryptionConfiguration

- Kind: structure
- The server-side encryption configuration for a registry. Specifies a customer-managed Amazon Web Services KMS key used to encrypt the registry's content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKeyArn` | string | yes | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the customer-managed Amazon Web Services KMS key used to encrypt the registry's content. The key must be a symmetric encryption key in the same Amazon Web Services account and Region as the registry. |

### EndpointIpAddressType

- Kind: enum
- The IP address type used by a private endpoint.

| Value | Description |
|---|---|
| `IPV4` |  |
| `IPV6` |  |

### GitHubSynchronizedSource

- Kind: structure
- A GitHub source that a skill record's content was synchronized from, and the commit that the registry read.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | yes | length 1..2048; sensitive | The source URL that the registry read. |
| `synchronizedAt` | timestamp | yes |  | The timestamp when the registry read the source. |
| `commitId` | string | yes | length 40..64; pattern `^([0-9a-f]{40}\|[0-9a-f]{64})$` | The commit that the source's branch or tag pointed to when the registry read it. |

### HttpDescriptor

- Kind: structure
- A registry record descriptor for the HTTP protocol. This descriptor is source-only: its content is synchronized from the configured source URL rather than supplied inline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [DescriptorSource](shapes-1.md#descriptorsource) | no |  |  |

### Identifier

- Kind: union
- Identifies a publisher by one of the supported identifier types. A domain name is the only supported type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | no | length 1..253; pattern `^(?=.{1,253}$)([a-zA-Z0-9]([a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,63}$` | The fully qualified domain name of the publisher, such as `example.com`. The name must have at least two labels and can be up to 253 characters long. Domain names aren't case sensitive. |

### IdentifierType

- Kind: enum
- The type of a publisher's identifier. `DOMAIN` is the only supported value.

| Value | Description |
|---|---|
| `DOMAIN` |  |

### InboundTokenClaimValueType

- Kind: enum
- The value type of a claim in an inbound JWT.

| Value | Description |
|---|---|
| `STRING` |  |
| `STRING_ARRAY` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request failed due to an unexpected internal error; the caller may retry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..2048; pattern `^[\s\S]+$` |  |

### ManagedVpcResource

- Kind: structure
- A service-managed private endpoint provisioned within a customer VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vpcIdentifier` | string | yes | length 10..48; pattern `^vpc-(([0-9a-z]{8})\|([0-9a-z]{17}))$` | The identifier of the VPC in which the private endpoint is provisioned. |
| `subnetIds` | list<string> | yes |  | The identifiers of the subnets in which the private endpoint network interfaces are placed. |
| `endpointIpAddressType` | [EndpointIpAddressType](shapes-1.md#endpointipaddresstype) | yes |  | The IP address type used by the private endpoint, either IPV4 or IPV6. |
| `securityGroupIds` | list<string> | no | length 0..5 | The identifiers of the security groups associated with the private endpoint network interfaces. |
| `tags` | map<string, string> | no | length 1..50 | The tags applied to the service-managed VPC resource. |
| `routingDomain` | string | no | length 3..255 | The routing domain used to resolve traffic through the private endpoint. |

### McpServerAdditionalData

- Kind: structure
- Additional data for an MCP server descriptor

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tools` | [McpToolsDescriptor](shapes-1.md#mcptoolsdescriptor) | no |  | The MCP tools descriptor that defines the tools exposed by the MCP server. |

### McpServerDescriptor

- Kind: structure
- Descriptor that defines the content of an MCP (Model Context Protocol) server registry record, including the server definition and its tool definitions. The content is validated against the MCP protocol schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | string | no | length 1..102400; sensitive | The MCP server descriptor content, serialized as descriptor payload data. |
| `dataSchemaVersion` | string | no | length 1..255 | The schema version of the descriptor payload. |
| `additionalData` | [McpServerAdditionalData](shapes-1.md#mcpserveradditionaldata) | no |  | Additional data associated with the MCP server descriptor, such as tool definitions. |
| `source` | [DescriptorSource](shapes-1.md#descriptorsource) | no |  | The optional source configuration used to synchronize the MCP server descriptor content. |

### McpToolsDescriptor

- Kind: structure
- MCP tools descriptor containing tool definitions

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | string | no | length 1..102400; sensitive | The MCP tools descriptor content, serialized as descriptor payload data. |
| `dataSchemaVersion` | string | no | length 1..255 | The schema version of the descriptor payload. |

### OAuth2AuthorizationData

- Kind: structure
- An OAuth 2.0 authorization that waits for a user's approval. The user opens `authorizationUrl` and approves access on GitHub. Amazon Bedrock AgentCore Identity then redirects the browser to the source's `returnUrl`. There, your application completes the authorization by calling the AgentCore Identity `CompleteResourceTokenAuth` operation with `userId`. If the source has no `returnUrl`, the user returns to the Amazon Web Services Agent Registry console, which completes the authorization. After the authorization completes, the registry synchronizes the record without another request. If the user doesn't approve access before `expiresAt`, the record moves to `CREATE_FAILED` or `UPDATE_FAILED`. To start again, call `UpdateRegistryRecord` with `triggerSynchronization`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authorizationUrl` | string | yes | sensitive | The URL that the user opens to approve access. The link is valid for up to 10 minutes. Treat it as sensitive and give it only to the user who approves access. |
| `userId` | string | no | length 1..128; sensitive | The AgentCore Identity user ID that the authorization is for. Store it with your signed-in user and pass it as `userIdentifier.userId` when your application calls `CompleteResourceTokenAuth`. |
| `authorizationAttemptId` | string | no | length 1..64; pattern `^[A-Za-z0-9_-]+$` | The identifier of this authorization attempt. |
| `expiresAt` | timestamp | no |  | The timestamp when the authorization link expires, 10 minutes after the authorization started. A request that joins an authorization in progress gets less time, and the link might stop working shortly before this time. |

### PrivateEndpoint

- Kind: union
- A private network endpoint used to reach a resource over a private path. Exactly one member is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `selfManagedLatticeResource` | [SelfManagedLatticeResource](shapes-1.md#selfmanagedlatticeresource) | no |  | A private endpoint backed by a self-managed VPC Lattice resource configuration. |
| `managedVpcResource` | [ManagedVpcResource](shapes-1.md#managedvpcresource) | no |  | A private endpoint backed by a service-managed VPC resource. |

### PrivateEndpointOverride

- Kind: structure
- A mapping of a domain to the private endpoint used to reach it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..253 | The domain name to which this private endpoint override applies. |
| `privateEndpoint` | [PrivateEndpoint](shapes-1.md#privateendpoint) | yes |  | The private endpoint used to reach the specified domain. |

### Provenance

- Kind: structure
- A provenance entry that describes the lineage of a registry record. Records that were auto-detected by Amazon Web Services Agent Registry carry a provenance entry that links the record back to its upstream source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `relation` | [ProvenanceRelation](shapes-1.md#provenancerelation) | yes |  | The relationship between the registry record and its upstream source. `DETECTED_FROM` indicates that the record was auto-detected from the source resource. |
| `sourceId` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:[a-zA-Z0-9-]+:[a-z0-9-]*:[0-9]{12}:.+$` | The identifier of the upstream source that the registry record was detected from. |
| `sourceType` | [SourceType](shapes-1.md#sourcetype) | no |  | The type of the upstream source that the registry record was detected from. |
| `sourceDetails` | [SourceDetails](shapes-1.md#sourcedetails) | no |  | Additional details about the upstream source that the registry record was detected from, such as the AgentCore Gateway or Runtime configuration. The populated member corresponds to the source type. |

### ProvenanceRelation

- Kind: enum

| Value | Description |
|---|---|
| `DETECTED_FROM` |  |

### ProvenanceSummary

- Kind: structure
- A condensed provenance entry surfaced in list results. Contains the source identity of a lineage entry without the source details returned by `GetRegistryRecord`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `relation` | [ProvenanceRelation](shapes-1.md#provenancerelation) | yes |  | The relationship between the registry record and its upstream source. `DETECTED_FROM` indicates that the record was auto-detected from the source resource. |
| `sourceId` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:[a-zA-Z0-9-]+:[a-z0-9-]*:[0-9]{12}:.+$` | The identifier of the upstream source that the registry record was detected from. |
| `sourceType` | [SourceType](shapes-1.md#sourcetype) | no |  | The type of the upstream source that the registry record was detected from. |

### PublisherAssociation

- Kind: structure
- An association between a registry record and a publisher, including the public identifier assigned to the registry record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recordArn` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/[a-zA-Z0-9]{12}$` | The Amazon Resource Name (ARN) of the associated registry record. |
| `publicIdentifier` | string | yes | length 1..512; pattern `^[uU][rR][nN]:[aA][iI][rR]:([a-zA-Z0-9]([a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,63}:([a-zA-Z0-9._~!$&'()*+,;=:@/-]\|%[0-9a-fA-F]{2})+(\?\+([a-zA-Z0-9._~!$&'()*+,;=:@-]\|%[0-9a-fA-F]{2})([a-zA-Z0-9._~!$&'()*+,;=:@/?-]\|%[0-9a-fA-F]{2})*)?(\?=([a-zA-Z0-9._~!$&'()*+,;=:@-]\|%[0-9a-fA-F]{2})([a-zA-Z0-9._~!$&'()*+,;=:@/?-]\|%[0-9a-fA-F]{2})*)?(#([a-zA-Z0-9._~!$&'()*+,;=:@/?-]\|%[0-9a-fA-F]{2})*)?$` | The public identifier assigned to the registry record. It has the form `urn:air:authority:[category/...]name[:kind]`:<br>- `authority` - The publisher's domain, prefixed by the subdomain if you specified one, in lowercase.<br>- `category` - The categories that you specified, in order, each followed by `/`. Absent if you specified none.<br>- `name` - The registry record's name.<br>- `kind` - A suffix derived from the record type: `mcp` for `MCP`, `agent` for `AGENT` and `CUSTOM`, `skill` for `SKILL`, and `webbot` for `WEB_BOT`. Gateway records have no suffix.<br>For example, `urn:air:example.com:finance-agent`, `urn:air:agents.example.com:financial/money/finance-agent`, and `urn:air:example.com:weather:mcp`. |
| `publisher` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-z0-9-]+::[0-9]{12}:[a-zA-Z0-9._/-]+$` | The Amazon Resource Name (ARN) of the publisher that the registry record is associated with. |
| `status` | [AssociationStatus](shapes-1.md#associationstatus) | yes |  | The status of the association is one of the following:<br>- `PENDING_APPROVAL` - The association is waiting for a curator to approve or reject it.<br>- `APPROVED` - A curator approved the association.<br>- `REJECTED` - A curator rejected the association.<br>- `SUSPENDED` - The association was approved but is suspended, for example because the publisher's domain could no longer be verified. `statusReason`, when present, describes why. |
| `statusReason` | string | no | length 0..255; pattern `^[\P{C}\t\r\n]*$`; sensitive | The reason for the association's current status, such as why it is suspended. Present only when a reason is available. |

### PublisherSummary

- Kind: structure
- Summary information about a publisher.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | [Identifier](shapes-1.md#identifier) | yes |  | The domain that the publisher represents. |
| `identifierType` | [IdentifierType](shapes-1.md#identifiertype) | no | model default `"DOMAIN"` | The type of the publisher's identifier. `DOMAIN` is the only supported value. |
| `status` | [VerificationStatus](shapes-1.md#verificationstatus) | yes |  | The domain verification status of the publisher. Only an `ACTIVE` publisher accepts new registry record associations. The status is one of the following:<br>- `ACTION_REQUIRED` - The registry is waiting to find the Domain Name System (DNS) TXT record described by the publisher's `domainChallenge`, which `GetPublisher` returns.<br>- `ACTIVE` - The domain is verified. You can associate registry records with the publisher.<br>- `SUSPENDED` - The domain was verified, but a later check found the TXT record missing or changed. The publisher returns to `ACTIVE` when the record is found again, and becomes `FAILED` if the record stays missing. If you can't restore the record, call `ValidatePublisher` to restart verification with a new challenge.<br>- `FAILED` - Verification didn't succeed, for example because the TXT record wasn't found in time or another account verified the domain first. Call `ValidatePublisher` to try again.<br>- `DELETING` - A delete is in progress. You can't associate registry records with the publisher. |
| `createdAt` | timestamp | yes |  | The date and time that the publisher was created. |
| `publisherArn` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-z0-9-]+::[0-9]{12}:[a-zA-Z0-9._/-]+$` | The Amazon Resource Name (ARN) of the publisher. |
| `associationCount` | integer | no | range 0.. | The number of registry records associated with the publisher, in any association status. Absent when the count isn't available. |
| `pendingAssociationApprovalCount` | integer | no | range 0.. | The number of the publisher's associations that are `PENDING_APPROVAL`. Absent when the count isn't available. |

### RecordType

- Kind: enum
- Record type enum for registry record classification

| Value | Description |
|---|---|
| `MCP` |  |
| `AGENT` |  |
| `CUSTOM` |  |
| `SKILL` |  |
| `GATEWAY` |  |
| `WEB_BOT` |  |

### RecordTypeSchemaOverride

- Kind: structure
- The custom metadata fields for one record type, in addition to the common attributes defined in `defaultSchema`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recordType` | [RecordType](shapes-1.md#recordtype) | yes |  | The record type these fields apply to. |
| `schema` | string | yes | length 1..16384; sensitive | A JSON Schema with the fields for this record type. |

### RegistryAuthorizerType

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOM_JWT` |  |
| `AWS_IAM` |  |

### RegistryFilter

- Kind: structure
- A single filter applied to a ListRegistries request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [RegistryFilterName](shapes-1.md#registryfiltername) | yes |  | The attribute to filter on |
| `values` | list<string> | yes | length 1..1 | The values to match for the attribute |

### RegistryFilterName

- Kind: enum

| Value | Description |
|---|---|
| `status` |  |
| `discoveryConfiguration.authorizerType` |  |

### RegistryRecordArtifactDownload

- Kind: structure
- The skill package of a registry record, as a short-lived download URL and the package's SHA-256 checksum. Responses never include the package bytes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sha256` | string | no | length 64..64; pattern `^[0-9a-f]{64}$` | The SHA-256 checksum of the package, as 64 lowercase hexadecimal characters. The download response carries no signature that you can check, so compare the checksum of the file that you download with this value before you use the package. |
| `downloadUrl` | string | no | length 1..4096; sensitive | A presigned Amazon S3 URL that downloads the package. The URL is valid for up to 5 minutes, and the response doesn't include its expiry time. To get a new URL, call the operation again. Anyone who has the URL can download the package until it expires, so don't log, store, or share it. |

### RegistryRecordArtifactUpload

- Kind: structure
- A skill package to upload with a registry record: a ZIP archive of a skill that follows the Agent Skills specification. The registry validates the package asynchronously, stores it, and sets `skillMd.data` from the package's SKILL.md.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `content` | blob | yes | sensitive | The ZIP archive of the skill package, up to 5 MiB (5,242,880 bytes). In a JSON request, the content is base64-encoded. The Amazon Web Services SDKs encode it for you. |
| `sha256` | string | no | length 64..64; pattern `^[0-9a-f]{64}$` | The optional SHA-256 checksum of the ZIP archive, as 64 lowercase hexadecimal characters, computed over the archive's bytes rather than its base64 text. If it doesn't match the content, the request fails with a `ValidationException`. |

### RegistryRecordCredentialProviderConfiguration

- Kind: structure
- A credential provider configuration that specifies how to authenticate when fetching descriptor content from a registry record's source URL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `credentialProviderType` | [RegistryRecordCredentialProviderType](shapes-1.md#registryrecordcredentialprovidertype) | yes |  | The type of credential provider. |
| `credentialProvider` | [RegistryRecordCredentialProviderUnion](shapes-1.md#registryrecordcredentialproviderunion) | yes |  | The credential provider details corresponding to the specified credential provider type. |

### RegistryRecordCredentialProviderType

- Kind: enum

| Value | Description |
|---|---|
| `OAUTH` |  |
| `IAM` |  |

### RegistryRecordCredentialProviderUnion

- Kind: union
- The credential provider details for a registry record. Exactly one member is populated, matching the configured credential provider type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthCredentialProvider` | [RegistryRecordOAuthCredentialProvider](shapes-1.md#registryrecordoauthcredentialprovider) | no |  | The OAuth 2.0 credential provider details. |
| `iamCredentialProvider` | [RegistryRecordIamCredentialProvider](shapes-1.md#registryrecordiamcredentialprovider) | no |  | The IAM role credential provider details. |

### RegistryRecordFilter

- Kind: structure
- A single filter applied to a ListRegistryRecords request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [RegistryRecordFilterName](shapes-1.md#registryrecordfiltername) | yes |  | The attribute to filter on |
| `values` | list<string> | yes | length 1..1 | The values to match for the attribute |

### RegistryRecordFilterName

- Kind: enum

| Value | Description |
|---|---|
| `name` |  |
| `status` |  |
| `recordType` |  |

### RegistryRecordIamCredentialProvider

- Kind: structure
- The configuration for an IAM role credential provider that signs requests to a registry record's source with Amazon Web Services Signature Version 4 (SigV4). For an Amazon S3 skill source (an `s3://` URL), Amazon Web Services Agent Registry assumes the role to read the object. The role must be in your Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role to assume for request signing. |
| `service` | string | no | length 1..128; pattern `^[a-zA-Z0-9_-]+$` | The service name to use for request signing, such as execute-api. For an Amazon S3 skill source, omit it or set it to `s3`. |
| `region` | string | no | length 1..64; pattern `^[a-z0-9-]+$` | The Amazon Web Services Region to use for request signing. If not specified, the Region is derived from the source URL hostname, falling back to the Region of the registry. For an Amazon S3 skill source, omit it or set it to the Region of the registry. |

### RegistryRecordOAuthCredentialProvider

- Kind: structure
- The configuration for an OAuth 2.0 credential provider that authenticates requests to a registry record's source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `providerArn` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:.*$` | The Amazon Resource Name (ARN) of the OAuth 2.0 credential provider resource in Amazon Bedrock AgentCore Identity. |
| `grantType` | [RegistryRecordOAuthGrantType](shapes-1.md#registryrecordoauthgranttype) | no |  | The OAuth 2.0 grant type used to obtain access tokens. A GitHub skill source requires `AUTHORIZATION_CODE`. Other sources, such as MCP server and A2A agent card sources, use `CLIENT_CREDENTIALS`. A GitHub source takes exactly one OAuth credential provider, in the registry's Amazon Web Services account and Region. Only an IAM role or IAM user in the account that owns the registry can set, synchronize, or reauthorize it, and the caller needs `bedrock-agentcore:GetWorkloadAccessTokenForUserId` and `bedrock-agentcore:GetResourceOauth2Token` on the registry's workload identity, `registry-` followed by the registry ID. |
| `scopes` | list<string> | no |  | The OAuth 2.0 scopes to request when obtaining access tokens. |
| `customParameters` | map<string, string> | no | sensitive | Additional parameters to include in the OAuth 2.0 token request. |
| `returnUrl` | string | no | length 1..2048; pattern `^\w+:(\/?\/?)[^\s]+$` | The URL that the user's browser returns to after the user approves access on GitHub, for the `AUTHORIZATION_CODE` grant. There, your application completes the authorization by calling the Amazon Bedrock AgentCore Identity `CompleteResourceTokenAuth` operation with the `userId` from `authorizationData`. If you omit it, the user returns to the Amazon Web Services Agent Registry console, which completes the authorization when the user is signed in as the IAM principal that made the request. A request that joins an authorization already in progress uses the return URL of the request that started it. |

### RegistryRecordOAuthGrantType

- Kind: enum
- The OAuth 2.0 grant type that a credential provider uses to obtain access tokens. `CLIENT_CREDENTIALS` obtains tokens for the client application itself and is the grant for sources such as MCP server and A2A agent card sources. `AUTHORIZATION_CODE` obtains tokens with a user's approval and is required for GitHub skill sources. A GitHub user approves access once. Later requests from the same IAM principal for the same registry, host, credential provider, scopes, and custom parameters reuse that approval.

| Value | Description |
|---|---|
| `CLIENT_CREDENTIALS` |  |
| `AUTHORIZATION_CODE` |  |

### RegistryRecordStatus

- Kind: enum
- The lifecycle status of a registry record. A record is `DRAFT` before it is submitted, `PENDING_APPROVAL` while it awaits curator review, and `APPROVED` after it is approved and discoverable. Rejecting a newer revision keeps the last approved revision discoverable. A `DEPRECATED` record isn't discoverable. `CREATING`, `UPDATING`, `CREATE_FAILED`, and `UPDATE_FAILED` reflect an asynchronous change that is in progress or has failed. `CREATE_PENDING_AUTH` and `UPDATE_PENDING_AUTH` mean that the record waits for a GitHub user to authorize access before it synchronizes from its GitHub source.

| Value | Description |
|---|---|
| `DRAFT` |  |
| `PENDING_APPROVAL` |  |
| `APPROVED` |  |
| `REJECTED` |  |
| `DEPRECATED` |  |
| `CREATING` |  |
| `UPDATING` |  |
| `CREATE_FAILED` |  |
| `UPDATE_FAILED` |  |
| `CREATE_PENDING_AUTH` |  |
| `UPDATE_PENDING_AUTH` |  |

### RegistryRecordSummary

- Kind: structure
- A summary of a registry record returned by list operations. Contains identifying and lifecycle fields but omits descriptor content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryArn` | string | yes | length 46..2048; pattern `^arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}$` | The Amazon Resource Name (ARN) of the parent registry that owns the record. |
| `recordArn` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/[a-zA-Z0-9]{12}$` | The Amazon Resource Name (ARN) of the registry record. |
| `recordId` | string | yes | length 12..12; pattern `^[a-zA-Z0-9]{12}$` | The unique identifier of the registry record. |
| `name` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*$` | The name of the registry record. Names are unique within a registry. |
| `displayName` | string | no | length 1..255 | The human-readable display name of the registry record. |
| `description` | string | no | length 1..4096; sensitive | A description of the registry record. |
| `recordType` | [RecordType](shapes-1.md#recordtype) | yes |  | The type of the registry record, such as MCP, AGENT, SKILL, or CUSTOM. |
| `recordVersion` | string | yes | length 1..255; pattern `^[a-zA-Z0-9.-]+$` | The version identifier of the registry record. |
| `status` | [RegistryRecordStatus](shapes-1.md#registryrecordstatus) | yes |  | The lifecycle status of the registry record. |
| `createdAt` | timestamp | yes |  | The timestamp when the registry record was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the registry record was last updated. |
| `createdByAutoDetection` | boolean | no |  | Specifies whether the registry record was created by auto-detection. `true` indicates the record was automatically created by the service based on the registry's auto-detection configuration; `false` indicates the record was created through a control-plane API call. |
| `createdBy` | string | no | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that created the registry record. |
| `provenanceSummaryList` | list<[ProvenanceSummary](shapes-1.md#provenancesummary)> | no | length ..1 | The condensed provenance lineage for the registry record. Each entry contains the source relation, source identifier, and source type of an auto-detection lineage entry. Populated for records created by auto-detection. |
| `publisherAssociation` | [RegistryRecordPublisherAssociation](shapes-2.md#registryrecordpublisherassociation) | no |  | The association between the registry record and a publisher. Present only when the registry record is associated with a publisher. |
| `customMetadataSchemaComplianceStatus` | [CustomMetadataSchemaComplianceStatus](shapes-1.md#custommetadataschemacompliancestatus) | no |  | Indicates whether this record's custom metadata conforms to the registry's current schema. |
| `quarantineStatus` | [QuarantineStatus](shapes-2.md#quarantinestatus) | no |  | The quarantine status of the workload that the record describes. Absent when the workload is not quarantined. |

### RegistryRecordSynchronizedSource

- Kind: union
- The source that a skill record's content was last synchronized from. Exactly one member is set, for the source's provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [S3SynchronizedSource](shapes-1.md#s3synchronizedsource) | no |  | The Amazon S3 source that the registry read. |
| `gitHub` | [GitHubSynchronizedSource](shapes-1.md#githubsynchronizedsource) | no |  | The GitHub source that the registry read. |

### RegistryStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `READY` |  |
| `UPDATING` |  |
| `CREATE_FAILED` |  |
| `UPDATE_FAILED` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |

### RegistrySummary

- Kind: structure
- Registry summary for list operations

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*$` | Registry name |
| `description` | string | no | length 1..4096; sensitive | Registry description |
| `registryId` | string | yes | length 12..16; pattern `^[a-zA-Z0-9]{12,16}$` | Unique registry identifier |
| `registryArn` | string | yes | length 46..2048; pattern `^arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}$` | Registry Amazon Resource Name |
| `discoveryConfiguration` | [DiscoveryConfiguration](shapes-1.md#discoveryconfiguration) | no |  | Discovery configuration for the registry |
| `status` | [RegistryStatus](shapes-1.md#registrystatus) | yes |  | Current status of the registry |
| `statusReason` | string | no |  | The reason for the current status. Typically populated when the status indicates a failure state. |
| `autoDetection` | [AutoDetection](shapes-1.md#autodetection) | no |  | The registry's auto-detection properties, including the requested configuration and the current detection status. Present only when auto-detection was configured for the registry. |
| `createdAt` | timestamp | yes |  | The timestamp when the registry was created |
| `updatedAt` | timestamp | yes |  | The timestamp when the registry was last updated |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested resource was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..2048; pattern `^[\s\S]+$` |  |

### S3SourceConfiguration

- Kind: structure
- The settings of a source that the registry reads from Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketOwnerAccountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that owns the source bucket. The registry checks that the bucket belongs to this account each time it reads the source. If you omit it for a source that uses an IAM role, the registry expects the bucket to be in the role's account. If you omit it for a source that has no credential provider, which the registry reads as a public object, the request fails with a `ValidationException`. |

### S3SynchronizedSource

- Kind: structure
- An Amazon S3 source that a skill record's content was synchronized from, and the object version that the registry read. At most one of `versionId` and `eTag` is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | yes | length 1..2048; sensitive | The source URL that the registry read. |
| `synchronizedAt` | timestamp | yes |  | The timestamp when the registry read the source. |
| `versionId` | string | no | length 1..1024 | The version ID of the object that the registry read. Absent when the bucket isn't versioned. |
| `eTag` | string | no | length 1..1024 | The entity tag (ETag) of the object that the registry read, without quotes, when the object has no version ID. Not recorded for a SKILL.md source on a registry that is encrypted with a customer managed key. |

### SelfManagedLatticeResource

- Kind: union
- A self-managed private endpoint backed by a VPC Lattice resource configuration. Exactly one member is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceConfigurationIdentifier` | string | no | length 20..2048; pattern `^((rcfg-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}))$` | The identifier of the VPC Lattice resource configuration, specified as a resource configuration ID or ARN. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would exceed a service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..2048; pattern `^[\s\S]+$` |  |

### SignatureAgentCardAdditionalData

- Kind: structure
- The additional data for a signature agent card descriptor, such as the bot category of the web bot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `category` | [BotCategory](shapes-1.md#botcategory) | no |  | The bot category that describes the purpose of the web bot identified by the signature agent card descriptor. |

### SignatureAgentCardDescriptor

- Kind: structure
- Descriptor that defines the content of a signature agent card, which identifies a web bot and references the JSON Web Key Set used to verify its HTTP message signatures.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | string | no | length 1..102400; sensitive | The signature agent card content, serialized as descriptor payload data. |
| `dataSchemaVersion` | string | no | length 1..255 | The schema version of the descriptor payload. |
| `source` | [DescriptorSource](shapes-1.md#descriptorsource) | no |  | The optional source configuration used to synchronize the signature agent card descriptor content. |
| `additionalData` | [SignatureAgentCardAdditionalData](shapes-1.md#signatureagentcardadditionaldata) | no |  | Additional data associated with the signature agent card descriptor, such as the bot category. |

### SourceDetails

- Kind: union
- The details about the upstream source from which a registry record was detected. Exactly one member is populated, corresponding to the source type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentcoreRuntime` | [AgentCoreRuntimeSourceDetails](shapes-1.md#agentcoreruntimesourcedetails) | no |  | The source details for a registry record that was auto-detected from an Amazon Bedrock AgentCore Runtime resource. Populated when the source type is `AWS::BedrockAgentCore::Runtime`. |
| `agentcoreGateway` | [AgentCoreGatewaySourceDetails](shapes-1.md#agentcoregatewaysourcedetails) | no |  | The source details for a registry record that was auto-detected from an Amazon Bedrock AgentCore Gateway resource. Populated when the source type is `AWS::BedrockAgentCore::Gateway`. |
| `quickAgent` | [QuickAgentSourceDetails](shapes-2.md#quickagentsourcedetails) | no |  | The source details for a registry record that was auto-detected from an Amazon Quick agent. Populated when the source type is `AWS::QuickSight::Agent`. |
| `devopsAgentAgentSpace` | [DevOpsAgentAgentSpaceSourceDetails](shapes-2.md#devopsagentagentspacesourcedetails) | no |  | The source details for a registry record that was auto-detected from an Amazon Web Services DevOps Agent agent space. Populated when the source type is `AWS::DevOpsAgent::AgentSpace`. |
| `eksDeployment` | [EksDeploymentSourceDetails](shapes-2.md#eksdeploymentsourcedetails) | no |  | The source details for a registry record that was auto-detected from an Amazon Elastic Kubernetes Service (Amazon EKS) Deployment. Populated when the source type is `AWS::EKS::Deployment`. |

### SourceType

- Kind: enum

| Value | Description |
|---|---|
| `AWS::BedrockAgentCore::Runtime` |  |
| `AWS::BedrockAgentCore::Gateway` |  |
| `AWS::QuickSight::Agent` |  |
| `AWS::DevOpsAgent::AgentSpace` |  |
| `AWS::EKS::Deployment` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling; the caller may retry after a delay.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..2048; pattern `^[\s\S]+$` |  |

### UpdatedA2aAgentCardDescriptor

- Kind: structure
- The A2A agent card descriptor patch wrapper. Omit to leave the descriptor unchanged; supply an empty object to remove it; supply optionalValue to patch its fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [UpdatedA2aAgentCardDescriptorFields](shapes-1.md#updateda2aagentcarddescriptorfields) | no |  | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedA2aAgentCardDescriptorFields

- Kind: structure
- The set of A2A agent card descriptor fields that can be individually updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | [UpdatedDescriptorData](shapes-1.md#updateddescriptordata) | no |  | The patch for the descriptor's data field. |
| `dataSchemaVersion` | [UpdatedDataSchemaVersion](shapes-1.md#updateddataschemaversion) | no |  | The patch for the descriptor's data schema version field. |
| `source` | [UpdatedDescriptorSource](shapes-1.md#updateddescriptorsource) | no |  | The patch for the descriptor's source field. |

### UpdatedAgUiDescriptor

- Kind: structure
- The AG-UI descriptor patch wrapper. Omit to leave the descriptor unchanged; supply an empty object to remove it; supply optionalValue to patch its fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [UpdatedAgUiDescriptorFields](shapes-1.md#updatedaguidescriptorfields) | no |  | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedAgUiDescriptorFields

- Kind: structure
- The set of AG-UI descriptor fields that can be individually updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [UpdatedDescriptorSource](shapes-1.md#updateddescriptorsource) | no |  | The patch for the descriptor's source field. |

### UpdatedAgentSkillsAdditionalData

- Kind: structure
- The agent skills additional-data patch wrapper. Omit to leave the additional data unchanged; supply an empty object to remove it; supply optionalValue to patch its fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [UpdatedAgentSkillsAdditionalDataFields](shapes-1.md#updatedagentskillsadditionaldatafields) | no |  | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedAgentSkillsAdditionalDataFields

- Kind: structure
- The set of agent skills additional-data fields that can be individually updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `skillMd` | [UpdatedAgentSkillsMdDescriptor](shapes-1.md#updatedagentskillsmddescriptor) | no |  | The patch for the agent skills markdown descriptor field. |
| `skillPackage` | [UpdatedAgentSkillsPackageDescriptor](shapes-1.md#updatedagentskillspackagedescriptor) | no |  | The patch for the skill package source field. |
| `repositoryProvider` | [UpdatedAgentSkillsRepositoryProvider](shapes-1.md#updatedagentskillsrepositoryprovider) | no |  | The patch for the repository provider field. |
| `sourceConfiguration` | [UpdatedAgentSkillsSourceConfiguration](shapes-1.md#updatedagentskillssourceconfiguration) | no |  | The patch for the source configuration field. |

### UpdatedAgentSkillsDefinitionDescriptor

- Kind: structure
- The agent skills definition descriptor patch wrapper. Omit to leave the descriptor unchanged; supply an empty object to remove it; supply optionalValue to patch its fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [UpdatedAgentSkillsDefinitionDescriptorFields](shapes-1.md#updatedagentskillsdefinitiondescriptorfields) | no |  | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedAgentSkillsDefinitionDescriptorFields

- Kind: structure
- The set of agent skills definition descriptor fields that can be individually updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | [UpdatedDescriptorData](shapes-1.md#updateddescriptordata) | no |  | The patch for the descriptor's data field. |
| `dataSchemaVersion` | [UpdatedDataSchemaVersion](shapes-1.md#updateddataschemaversion) | no |  | The patch for the descriptor's data schema version field. |
| `additionalData` | [UpdatedAgentSkillsAdditionalData](shapes-1.md#updatedagentskillsadditionaldata) | no |  | The patch for the descriptor's additional data field. |

### UpdatedAgentSkillsMdDescriptor

- Kind: structure
- The agent skills markdown descriptor patch wrapper. Omit to leave the descriptor unchanged; supply an empty object to remove it; supply optionalValue to patch its fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [UpdatedAgentSkillsMdDescriptorFields](shapes-1.md#updatedagentskillsmddescriptorfields) | no |  | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedAgentSkillsMdDescriptorFields

- Kind: structure
- The set of agent skills markdown descriptor fields that can be individually updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | [UpdatedDescriptorData](shapes-1.md#updateddescriptordata) | no |  | The patch for the descriptor's data field. |
| `dataSchemaVersion` | [UpdatedDataSchemaVersion](shapes-1.md#updateddataschemaversion) | no |  | The patch for the descriptor's data schema version field. |
| `source` | [UpdatedDescriptorSource](shapes-1.md#updateddescriptorsource) | no |  | The patch for the descriptor's source field. |

### UpdatedAgentSkillsPackageDescriptor

- Kind: structure
- The skill package source patch wrapper. Omit to leave the source unchanged; supply an empty object to remove it and stop synchronizing the package; supply optionalValue to replace it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [AgentSkillsPackageDescriptor](shapes-1.md#agentskillspackagedescriptor) | no |  | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedAgentSkillsRepositoryProvider

- Kind: structure
- The repository provider patch wrapper. Omit to leave the repository provider unchanged; supply an empty object to remove it; supply optionalValue to set it. When you remove it, also remove or replace the GitHub source in the same request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [AgentSkillsRepositoryProvider](shapes-1.md#agentskillsrepositoryprovider) | no |  | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedAgentSkillsSourceConfiguration

- Kind: structure
- The source configuration patch wrapper. Omit to leave the configuration unchanged; supply an empty object to remove it; supply optionalValue to replace it. When you move an Amazon S3 source to another bucket, the record keeps its configuration. In the same request, specify the new bucket's owner, or specify an empty object so that the registry expects the bucket in the role's account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [AgentSkillsSourceConfiguration](shapes-1.md#agentskillssourceconfiguration) | no |  | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedApprovalConfiguration

- Kind: structure
- A wrapper for updating the approval configuration of a registry. Include this wrapper to replace the approval configuration with the specified value; omit it to leave the approval configuration unchanged.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [ApprovalConfiguration](shapes-1.md#approvalconfiguration) | no |  | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedAuthorizerConfiguration

- Kind: structure
- Wrapper for updating an optional authorizer configuration with PATCH semantics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [AuthorizerConfiguration](shapes-1.md#authorizerconfiguration) | no |  | The new authorizer configuration to set. Omit to leave the existing configuration unchanged. |

### UpdatedAutoDetectionConfiguration

- Kind: structure
- A wrapper for updating the auto-detection configuration of a registry with PATCH semantics. Include this wrapper to replace the auto-detection configuration with the specified value. Omit it to leave the auto-detection configuration unchanged. To clear the configuration, include the wrapper with a null `optionalValue`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [AutoDetectionConfiguration](shapes-1.md#autodetectionconfiguration) | no |  | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedBotCategory

- Kind: structure
- Leaf patch wrapper for a bot category. Omit to leave unchanged; supply an empty object to unset; supply optionalValue to set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [BotCategory](shapes-1.md#botcategory) | no |  | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedCustomDescriptor

- Kind: structure
- The custom descriptor patch wrapper. Omit to leave the descriptor unchanged; supply an empty object to remove it; supply optionalValue to patch its fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [UpdatedCustomDescriptorFields](shapes-1.md#updatedcustomdescriptorfields) | no |  | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedCustomDescriptorFields

- Kind: structure
- The set of custom descriptor fields that can be individually updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | [UpdatedDescriptorData](shapes-1.md#updateddescriptordata) | no |  | The patch for the descriptor's data field. |

### UpdatedCustomMetadataMap

- Kind: structure
- The custom metadata patch wrapper. Omit to leave the existing metadata unchanged; supply with a null value to clear all metadata; supply with key-value pairs to replace the existing metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | document | no | sensitive | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedCustomMetadataSchemaConfiguration

- Kind: structure
- The custom metadata schema configuration patch wrapper. Omit to leave the existing schema unchanged.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [CustomMetadataSchemaConfiguration](shapes-1.md#custommetadataschemaconfiguration) | no | sensitive | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedDataSchemaVersion

- Kind: structure
- Leaf patch wrapper for a descriptor's data schema version. Omit to leave unchanged; supply an empty object to unset; supply optionalValue to set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | string | no | length 1..255 | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedDescription

- Kind: structure
- Wrapper for updating an optional Description field with PATCH semantics

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | string | no | length 1..4096; sensitive | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedDescriptorData

- Kind: structure
- Leaf patch wrapper for descriptor data. Omit to leave unchanged; supply an empty object to unset; supply optionalValue to set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | string | no | length 1..102400; sensitive | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedDescriptorSource

- Kind: structure
- Leaf patch wrapper for a descriptor's source configuration. Omit to leave unchanged; supply an empty object to unset; supply optionalValue to set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [DescriptorSource](shapes-1.md#descriptorsource) | no |  | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedDescriptors

- Kind: structure
- The top-level descriptors patch wrapper used in UpdateRegistryRecord. Omit to leave the current descriptors unchanged; supply an empty object to clear them; supply optionalValue to apply a per-field patch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [UpdatedDescriptorsFields](shapes-1.md#updateddescriptorsfields) | no |  | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedDescriptorsFields

- Kind: structure
- The patchable descriptor fields applied during an UpdateRegistryRecord call. Each field is independently patchable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mcpServer` | [UpdatedMcpServerDescriptor](shapes-1.md#updatedmcpserverdescriptor) | no |  | The patch for the MCP server descriptor. |
| `a2aAgentCard` | [UpdatedA2aAgentCardDescriptor](shapes-1.md#updateda2aagentcarddescriptor) | no |  | The patch for the A2A agent card descriptor. |
| `agentSkillsDefinition` | [UpdatedAgentSkillsDefinitionDescriptor](shapes-1.md#updatedagentskillsdefinitiondescriptor) | no |  | The patch for the agent skills definition descriptor. |
| `custom` | [UpdatedCustomDescriptor](shapes-1.md#updatedcustomdescriptor) | no |  | The patch for the custom descriptor. |
| `http` | [UpdatedHttpDescriptor](shapes-1.md#updatedhttpdescriptor) | no |  | The patch for the HTTP descriptor. |
| `agui` | [UpdatedAgUiDescriptor](shapes-1.md#updatedaguidescriptor) | no |  | The patch for the AG-UI descriptor. |
| `signatureAgentCard` | [UpdatedSignatureAgentCardDescriptor](shapes-1.md#updatedsignatureagentcarddescriptor) | no |  | The patch for the signature agent card descriptor. |

### UpdatedDiscoveryConfiguration

- Kind: structure
- The discovery configuration fields to update on a registry. Omit this structure to leave the discovery configuration unchanged.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authorizerConfiguration` | [UpdatedAuthorizerConfiguration](shapes-1.md#updatedauthorizerconfiguration) | no |  | Authorization configuration for the registry, with PATCH semantics |

### UpdatedDisplayName

- Kind: structure
- Leaf patch wrapper for a registry record's display name. Omit to leave unchanged; supply an empty object to unset; supply optionalValue to set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | string | no | length 1..255 | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedHttpDescriptor

- Kind: structure
- The HTTP descriptor patch wrapper. Omit to leave the descriptor unchanged; supply an empty object to remove it; supply optionalValue to patch its fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [UpdatedHttpDescriptorFields](shapes-1.md#updatedhttpdescriptorfields) | no |  | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedHttpDescriptorFields

- Kind: structure
- The set of HTTP descriptor fields that can be individually updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [UpdatedDescriptorSource](shapes-1.md#updateddescriptorsource) | no |  | The patch for the descriptor's source field. |

### UpdatedMcpServerAdditionalData

- Kind: structure
- The MCP server additional-data patch wrapper. Omit to leave the additional data unchanged; supply an empty object to remove it; supply optionalValue to patch its fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [UpdatedMcpServerAdditionalDataFields](shapes-1.md#updatedmcpserveradditionaldatafields) | no |  | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedMcpServerAdditionalDataFields

- Kind: structure
- The set of MCP server additional-data fields that can be individually updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tools` | [UpdatedMcpToolsDescriptor](shapes-1.md#updatedmcptoolsdescriptor) | no |  | The patch for the MCP tools descriptor field. |

### UpdatedMcpServerDescriptor

- Kind: structure
- The MCP server descriptor patch wrapper. Omit to leave the descriptor unchanged; supply an empty object to remove it; supply optionalValue to patch its fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [UpdatedMcpServerDescriptorFields](shapes-1.md#updatedmcpserverdescriptorfields) | no |  | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedMcpServerDescriptorFields

- Kind: structure
- The set of MCP server descriptor fields that can be individually updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | [UpdatedDescriptorData](shapes-1.md#updateddescriptordata) | no |  | The patch for the descriptor's data field. |
| `dataSchemaVersion` | [UpdatedDataSchemaVersion](shapes-1.md#updateddataschemaversion) | no |  | The patch for the descriptor's data schema version field. |
| `source` | [UpdatedDescriptorSource](shapes-1.md#updateddescriptorsource) | no |  | The patch for the descriptor's source field. |
| `additionalData` | [UpdatedMcpServerAdditionalData](shapes-1.md#updatedmcpserveradditionaldata) | no |  | The patch for the descriptor's additional data field. |

### UpdatedMcpToolsDescriptor

- Kind: structure
- The MCP tools descriptor patch wrapper. Omit to leave the tools descriptor unchanged; supply an empty object to remove it; supply optionalValue to patch its fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [UpdatedMcpToolsDescriptorFields](shapes-1.md#updatedmcptoolsdescriptorfields) | no |  | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedMcpToolsDescriptorFields

- Kind: structure
- The set of MCP tools descriptor fields that can be individually updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | [UpdatedDescriptorData](shapes-1.md#updateddescriptordata) | no |  | The patch for the descriptor's data field. |
| `dataSchemaVersion` | [UpdatedDataSchemaVersion](shapes-1.md#updateddataschemaversion) | no |  | The patch for the descriptor's data schema version field. |

### UpdatedRegistryRecordArtifact

- Kind: structure
- The skill package patch wrapper. Omit to leave the package unchanged; supply an empty object to remove an uploaded package; supply optionalValue to upload a new package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [RegistryRecordArtifactUpload](shapes-1.md#registryrecordartifactupload) | no |  | The skill package to upload. It replaces the record's current package or its synchronized content. |

### UpdatedSignatureAgentCardAdditionalData

- Kind: structure
- The signature agent card additional-data patch wrapper. Omit to leave the additional data unchanged; supply an empty object to remove it; supply optionalValue to patch its fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [UpdatedSignatureAgentCardAdditionalDataFields](shapes-1.md#updatedsignatureagentcardadditionaldatafields) | no |  | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedSignatureAgentCardAdditionalDataFields

- Kind: structure
- The set of signature agent card additional-data fields that can be individually updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `category` | [UpdatedBotCategory](shapes-1.md#updatedbotcategory) | no |  | The patch for the bot category field. |

### UpdatedSignatureAgentCardDescriptor

- Kind: structure
- The signature agent card descriptor patch wrapper. Omit to leave the descriptor unchanged; supply an empty object to remove it; supply optionalValue to patch its fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | [UpdatedSignatureAgentCardDescriptorFields](shapes-1.md#updatedsignatureagentcarddescriptorfields) | no |  | The value to set for this field. Omit the wrapper to leave the field unchanged. |

### UpdatedSignatureAgentCardDescriptorFields

- Kind: structure
- The set of signature agent card descriptor fields that can be individually updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | [UpdatedDescriptorData](shapes-1.md#updateddescriptordata) | no |  | The patch for the descriptor's data field. |
| `dataSchemaVersion` | [UpdatedDataSchemaVersion](shapes-1.md#updateddataschemaversion) | no |  | The patch for the descriptor's data schema version field. |
| `source` | [UpdatedDescriptorSource](shapes-1.md#updateddescriptorsource) | no |  | The patch for the descriptor's source field. |
| `additionalData` | [UpdatedSignatureAgentCardAdditionalData](shapes-1.md#updatedsignatureagentcardadditionaldata) | no |  | The patch for the descriptor's additional data field. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request failed validation of one or more input fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | yes | model default `"FieldValidationFailed"` | The reason the request failed validation. |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The list of input fields that failed validation. |

### ValidationExceptionField

- Kind: structure
- Describes a single input field that failed validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the field that failed validation. |
| `message` | string | yes |  | A description of why the field failed validation. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `CannotParse` |  |
| `FieldValidationFailed` |  |
| `IdempotentParameterMismatchException` |  |
| `EventInOtherSession` |  |
| `ResourceConflict` |  |
| `UnsupportedInRegion` |  |

### VerificationStatus

- Kind: enum
- The domain verification status of a publisher:<br>- `ACTION_REQUIRED` - The registry is waiting to find the DNS TXT record described by `domainChallenge`.<br>- `ACTIVE` - The domain is verified. You can associate registry records with the publisher.<br>- `SUSPENDED` - The domain was verified, but a later check found the TXT record missing or changed. The publisher returns to `ACTIVE` when the record is found again, and becomes `FAILED` if the record stays missing. If you can't restore the record, call `ValidatePublisher` to restart verification with a new challenge.<br>- `FAILED` - Verification didn't succeed, for example because the TXT record wasn't found in time or another account verified the domain first. Call `ValidatePublisher` to try again.<br>- `DELETING` - A delete is in progress. You can't associate registry records with the publisher.

| Value | Description |
|---|---|
| `ACTION_REQUIRED` |  |
| `ACTIVE` |  |
| `FAILED` |  |
| `SUSPENDED` |  |
| `DELETING` | A delete is in progress. |

### WorkloadIdentityDetails

- Kind: structure
- The workload identity details associated with a source resource. Present on the source details of a provenance entry when the upstream resource has a workload identity configured.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workloadIdentityArn` | string | yes | length 1..1024 | The Amazon Resource Name (ARN) of the workload identity associated with the source resource. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/agent-registry-control/service/2025-12-01/agent-registry-control-2025-12-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Mentions deprecation: the model description of the data type `RegistryRecordStatus` says "The lifecycle status of a registry record. A record is DRAFT before it is submitted, PENDING_APPROVAL while it awaits curator review, and APPROVED after it is approved and discoverable. Rejecting a newer revision keeps the last approved revision discoverable. A DEPRECATED record isn't discoverable. CREATING, UPDATING, CREATE_FAILED, and UPDATE_FAILED reflect an asynchronous change that is in progress or has failed. CREATE_PENDING_AUTH and UPDATE_PENDING_AUTH mean that the record waits for a GitHub user to authorize access before it synchronizes from its GitHub source." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
