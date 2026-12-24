---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/agent-registry/service/2025-12-01/agent-registry-2025-12-01.json
---

# Agent Registry data types (agent-registry)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `agent-registry`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/agent-registry/service/2025-12-01/agent-registry-2025-12-01.json#L30-L42 (shape `AccessDeniedException`, lines 30-42 of the model file, verbatim):

```json
    "com.amazonaws.agentregistry#AccessDeniedException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.agentregistry#NonBlankString"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The caller is not authorized to perform the requested action.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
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
| `source` | [DescriptorSource](shapes-1.md#descriptorsource) | no |  | The source location from which the A2A (Agent-to-Agent) agent card descriptor content was retrieved. |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The caller is not authorized to perform the requested action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..2048; pattern `^[\s\S]+$` |  |

### AgUiDescriptor

- Kind: structure
- A descriptor for a registry record that exposes an AG-UI protocol endpoint. This descriptor is source-only: it identifies where the endpoint is located and carries no descriptor payload data or schema version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [DescriptorSource](shapes-1.md#descriptorsource) | no |  | The source location of the AG-UI protocol endpoint. |

### AgentSkillsAdditionalData

- Kind: structure
- Additional data for an agent skills definition descriptor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `skillMd` | [AgentSkillsMdDescriptor](shapes-1.md#agentskillsmddescriptor) | no |  | The agent skills markdown descriptor associated with the agent skills definition. |

### AgentSkillsDefinitionDescriptor

- Kind: structure
- Descriptor that defines an agent skills registry record and its associated content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | string | no | length 1..102400; sensitive | The agent skills definition content, serialized as descriptor payload data. |
| `dataSchemaVersion` | string | no | length 1..255 | The schema version of the descriptor payload. |
| `additionalData` | [AgentSkillsAdditionalData](shapes-1.md#agentskillsadditionaldata) | no |  | Additional data for the agent skills definition, such as the skills markdown descriptor. |

### AgentSkillsMdDescriptor

- Kind: structure
- Markdown-format descriptor containing an agent skills document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | string | no | length 1..102400; sensitive | The agent skills markdown content, serialized as descriptor payload data. |
| `dataSchemaVersion` | string | no | length 1..255 | The schema version of the descriptor payload. |
| `source` | [DescriptorSource](shapes-1.md#descriptorsource) | no |  | The source location from which the agent skills markdown content was retrieved. |

### BatchGetDiscoverableRegistryRecordError

- Kind: structure
- Describes why a requested record could not be retrieved.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}$` | The identifier of the registry the record was requested from, echoed from the request. |
| `recordId` | string | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/)?[a-zA-Z0-9]{12}$` | The identifier of the record that could not be retrieved, echoed from the request in the same format that you supplied (ARN or record ID). |
| `errorCode` | [BatchGetDiscoverableRegistryRecordErrorCode](shapes-1.md#batchgetdiscoverableregistryrecorderrorcode) | yes |  | The machine-readable reason that the record could not be retrieved. |
| `message` | string | no |  | An optional human-readable detail about the error. Do not parse this value programmatically. |

### BatchGetDiscoverableRegistryRecordErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `RESOURCE_NOT_FOUND` |  |
| `ACCESS_DENIED` |  |
| `INTERNAL_ERROR` |  |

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

### CustomDescriptor

- Kind: structure
- Custom descriptor for user-defined content

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | string | no | length 1..102400; sensitive | The custom descriptor content, serialized as descriptor payload data. |

### DescriptorSource

- Kind: structure
- The source location from which a descriptor's content was retrieved.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fromUrl` | [DescriptorSourceFromUrl](shapes-1.md#descriptorsourcefromurl) | no |  | The URL-based descriptor source, populated when descriptor content is synchronized from a URL. |

### DescriptorSourceFromUrl

- Kind: structure
- A URL-based descriptor source that identifies where descriptor content is retrieved from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | yes | length 1..2048; pattern `^(https\|s3)://.*$` | The URL from which the descriptor content is retrieved. For an agent skill that synchronizes its SKILL.md from GitHub, this is the GitHub folder URL. The data plane doesn't return Amazon S3 (`s3://`) source URLs. |

### Descriptors

- Kind: structure
- The protocol-specific descriptors that describe how to connect to and use the registry record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mcpServer` | [McpServerDescriptor](shapes-1.md#mcpserverdescriptor) | no |  | The MCP server descriptor, populated when the record type is MCP. |
| `a2aAgentCard` | [A2aAgentCardDescriptor](shapes-1.md#a2aagentcarddescriptor) | no |  | The A2A agent card descriptor, populated when the record type is AGENT. |
| `agentSkillsDefinition` | [AgentSkillsDefinitionDescriptor](shapes-1.md#agentskillsdefinitiondescriptor) | no |  | The agent skills definition descriptor, populated when the record type is SKILL. |
| `custom` | [CustomDescriptor](shapes-1.md#customdescriptor) | no |  | The custom descriptor, populated when the record type is CUSTOM. |
| `http` | [HttpDescriptor](shapes-1.md#httpdescriptor) | no |  | The HTTP descriptor, populated when the record exposes an HTTP endpoint. |
| `agui` | [AgUiDescriptor](shapes-1.md#aguidescriptor) | no |  | The AG-UI descriptor, populated when the record exposes an AG-UI protocol endpoint. |
| `signatureAgentCard` | [SignatureAgentCardDescriptor](shapes-1.md#signatureagentcarddescriptor) | no |  | The signature agent card descriptor, populated when the record represents a web bot. It identifies the JSON Web Key Set (JWKS) used to verify the bot's HTTP message signatures. |

### DiscoverableRegistryRecordSummary

- Kind: structure
- Summary information about a discoverable registry record returned by `ListDiscoverableRegistryRecords`. This summary does not include descriptors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryArn` | string | yes | length 46..2048; pattern `^arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}$` | The Amazon Resource Name (ARN) of the parent registry that owns the record. |
| `recordArn` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/[a-zA-Z0-9]{12}$` | The Amazon Resource Name (ARN) of the registry record. |
| `recordId` | string | yes | length 12..12; pattern `^[a-zA-Z0-9]{12}$` | The unique identifier of the registry record. |
| `name` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*$` | The name of the registry record. Names are unique within a registry. |
| `description` | string | no | length 1..4096; sensitive | A human-readable description of the registry record. Use this field to explain the record's purpose or content to consumers discovering it in the registry. |
| `displayName` | string | no | length 1..255 | The human-readable display name of the registry record. |
| `recordType` | [RecordType](shapes-1.md#recordtype) | yes |  | The type of the registry record. `MCP` is a Model Context Protocol server record, `AGENT` is an Agent-to-Agent (A2A) agent card record, `SKILL` is an agent skills definition record, and `CUSTOM` is a record with a custom descriptor. |
| `recordVersion` | string | yes | length 1..255; pattern `^[a-zA-Z0-9.-]+$` | The version identifier of the registry record. |
| `status` | [RegistryRecordStatus](shapes-1.md#registryrecordstatus) | yes |  | The lifecycle status of the registry record. A record is `DRAFT` before it is submitted, `PENDING_APPROVAL` while awaiting curator review, and `APPROVED` once it is approved and discoverable. `REJECTED` and `DEPRECATED` records are not discoverable. The `CREATING`, `UPDATING`, `CREATE_FAILED`, and `UPDATE_FAILED` values reflect the state of an in-progress or failed asynchronous change. |
| `createdAt` | timestamp | yes |  | The timestamp when the registry record was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the registry record was last updated. |
| `descriptorTypes` | list<string> | no | length ..10 | The descriptor types that are present on this registry record. Each value corresponds to a descriptor entry key on the approved record. |

### HttpDescriptor

- Kind: structure
- A descriptor for a registry record that exposes an HTTP endpoint. This descriptor is source-only: it identifies where the endpoint is located and carries no descriptor payload data or schema version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [DescriptorSource](shapes-1.md#descriptorsource) | no |  | The source location of the HTTP endpoint. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request failed due to an unexpected internal error; the caller may retry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..2048; pattern `^[\s\S]+$` |  |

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
| `source` | [DescriptorSource](shapes-1.md#descriptorsource) | no |  | The source location from which the MCP (Model Context Protocol) server descriptor content was retrieved. |

### McpToolsDescriptor

- Kind: structure
- MCP tools descriptor containing tool definitions

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | string | no | length 1..102400; sensitive | The MCP tools descriptor content, serialized as descriptor payload data. |
| `dataSchemaVersion` | string | no | length 1..255 | The schema version of the descriptor payload. |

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

### RegistryRecordArtifactDownload

- Kind: structure
- The skill package of a registry record, as a short-lived download URL and the package's SHA-256 checksum. Responses never include the package bytes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sha256` | string | no | length 64..64; pattern `^[0-9a-f]{64}$` | The SHA-256 checksum of the package, as 64 lowercase hexadecimal characters. The download response carries no signature that you can check, so compare the checksum of the file that you download with this value before you use the package. |
| `downloadUrl` | string | no | length 1..4096; sensitive | A presigned Amazon S3 URL that downloads the package. The URL is valid for up to 5 minutes, and the response doesn't include its expiry time. To get a new URL, call the operation again. Anyone who has the URL can download the package until it expires, so don't log, store, or share it. |

### RegistryRecordFilter

- Kind: structure
- A single filter applied to a `ListDiscoverableRegistryRecords` request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [RegistryRecordFilterName](shapes-1.md#registryrecordfiltername) | yes |  | The attribute to filter on. |
| `values` | list<string> | yes | length 1..10 | The values to match for the attribute. |

### RegistryRecordFilterName

- Kind: enum
- The attribute to filter registry records on.

| Value | Description |
|---|---|
| `recordType` | Filters records by record type, such as `MCP` or `AGENT`. |
| `descriptorType` |  |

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
- Summary information about a registry record, including its descriptors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryArn` | string | yes | length 46..2048; pattern `^arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}$` | The Amazon Resource Name (ARN) of the parent registry that owns the record. |
| `recordArn` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/[a-zA-Z0-9]{12}$` | The Amazon Resource Name (ARN) of the registry record. |
| `recordId` | string | yes | length 12..12; pattern `^[a-zA-Z0-9]{12}$` | The unique identifier of the registry record. |
| `name` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*$` | The name of the registry record. Names are unique within a registry. |
| `description` | string | no | length 1..4096; sensitive | A human-readable description of the registry record. Use this field to explain the record's purpose or content to consumers discovering it in the registry. |
| `displayName` | string | no | length 1..255 | The human-readable display name of the registry record. |
| `recordType` | [RecordType](shapes-1.md#recordtype) | yes |  | The type of the registry record. `MCP` is a Model Context Protocol server record, `AGENT` is an Agent-to-Agent (A2A) agent card record, `SKILL` is an agent skills definition record, and `CUSTOM` is a record with a custom descriptor. |
| `descriptors` | [Descriptors](shapes-1.md#descriptors) | yes |  | The protocol-specific descriptors that describe how to connect to and use the record. |
| `recordVersion` | string | yes | length 1..255; pattern `^[a-zA-Z0-9.-]+$` | The version identifier of the registry record. |
| `status` | [RegistryRecordStatus](shapes-1.md#registryrecordstatus) | yes |  | The lifecycle status of the registry record. A record is `DRAFT` before it is submitted, `PENDING_APPROVAL` while awaiting curator review, and `APPROVED` once it is approved and discoverable. `REJECTED` and `DEPRECATED` records are not discoverable. The `CREATING`, `UPDATING`, `CREATE_FAILED`, and `UPDATE_FAILED` values reflect the state of an in-progress or failed asynchronous change. |
| `createdAt` | timestamp | yes |  | The timestamp when the registry record was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the registry record was last updated. |
| `customMetadata` | document | no | sensitive | The custom metadata attached to this registry record. Values are strings (maximum 128 characters) or booleans. This field is only present if the registry has a custom metadata schema configured. |
| `artifact` | [RegistryRecordArtifactDownload](shapes-1.md#registryrecordartifactdownload) | no |  | The skill package of the record's latest approved revision, as the package's SHA-256 checksum and a download URL that is valid for up to 5 minutes. Only `BatchGetDiscoverableRegistryRecord` returns this member, not `SearchDiscoverableRegistryRecords`. Absent when the record has no skill package. |

### RegistryRecordsEntry

- Kind: structure
- Binds one registry to the record IDs requested from it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}$` | The identifier of the registry to retrieve the records from. You can provide either the full Amazon Resource Name (ARN) or the registry ID. |
| `recordIds` | list<string> | yes | length 1..100 | The record IDs to retrieve from the registry. You can specify 1 through 100 record IDs. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested resource was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..2048; pattern `^[\s\S]+$` |  |

### SearchType

- Kind: enum
- Specifies the ranking method for a search request.

| Value | Description |
|---|---|
| `HYBRID` | Combines keyword ranking and semantic ranking. Use this type when a query mixes specific terms with a natural language description. |
| `SEMANTIC` | Ranks records by semantic similarity to the query. Use this type for natural language descriptions of a task. Returns the most similar records even when none of them closely matches the query. |
| `KEYWORD` | Ranks records by keyword match between the query terms and the record name, description, descriptors, and custom metadata text values. Use this type for queries built from specific terms, such as tool names or API names. |

### SignatureAgentCardAdditionalData

- Kind: structure
- The additional data for a signature agent card descriptor, such as the bot category of the web bot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `category` | [BotCategory](shapes-1.md#botcategory) | no |  | The bot category that describes the purpose of the web bot identified by the signature agent card descriptor. |

### SignatureAgentCardDescriptor

- Kind: structure
- Descriptor that defines the content of a signature agent card, which identifies a web bot and references the JSON Web Key Set (JWKS) used to verify its HTTP message signatures.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | string | no | length 1..102400; sensitive | The signature agent card descriptor content, serialized as descriptor payload data. |
| `dataSchemaVersion` | string | no | length 1..255 | The schema version of the descriptor payload. |
| `source` | [DescriptorSource](shapes-1.md#descriptorsource) | no |  | The source location from which the signature agent card descriptor content was retrieved. |
| `additionalData` | [SignatureAgentCardAdditionalData](shapes-1.md#signatureagentcardadditionaldata) | no |  | Additional data for the signature agent card, such as its AWS WAF bot category. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling; the caller may retry after a delay.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..2048; pattern `^[\s\S]+$` |  |

### UnauthorizedException

- Kind: structure (error, client, HTTP 401)
- The request could not be authenticated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..2048; pattern `^[\s\S]+$` |  |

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

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/agent-registry/service/2025-12-01/agent-registry-2025-12-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Mentions deprecation: members of the data type `DiscoverableRegistryRecordSummary`: the model description of `status` says "The lifecycle status of the registry record. A record is DRAFT before it is submitted, PENDING_APPROVAL while awaiting curator review, and APPROVED once it is approved and discoverable. REJECTED and DEPRECATED records are not discoverable. The CREATING, UPDATING, CREATE_FAILED, and UPDATE_FAILED values reflect the state of an in-progress or failed asynchronous change." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: the model description of the data type `RegistryRecordStatus` says "The lifecycle status of a registry record. A record is DRAFT before it is submitted, PENDING_APPROVAL while it awaits curator review, and APPROVED after it is approved and discoverable. Rejecting a newer revision keeps the last approved revision discoverable. A DEPRECATED record isn't discoverable. CREATING, UPDATING, CREATE_FAILED, and UPDATE_FAILED reflect an asynchronous change that is in progress or has failed. CREATE_PENDING_AUTH and UPDATE_PENDING_AUTH mean that the record waits for a GitHub user to authorize access before it synchronizes from its GitHub source." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `RegistryRecordSummary`: the model description of `status` says "The lifecycle status of the registry record. A record is DRAFT before it is submitted, PENDING_APPROVAL while awaiting curator review, and APPROVED once it is approved and discoverable. REJECTED and DEPRECATED records are not discoverable. The CREATING, UPDATING, CREATE_FAILED, and UPDATE_FAILED values reflect the state of an in-progress or failed asynchronous change." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
