---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/agent-registry-control/service/2025-12-01/agent-registry-control-2025-12-01.json
---

# Agent Registry Control operations (agent-registry-control)

## Signature / Usage

Operations of `agent-registry-control` (sdkId `Agent Registry Control`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociatePublisher`, built from the `smithy.api#http` trait; no values or body.

```http
POST /associations HTTP/1.1
```

## Options / Props

### `AssociatePublisher`

- Associate a registry record with a publisher and assign the record a public identifier under the publisher's domain. The registry record must be APPROVED and the publisher must be ACTIVE. A registry record can have only one publisher association. The new association starts in PENDING_APPROVAL until a curator approves or rejects it. A ConflictException (HTTP 409) means the publisher is not ACTIVE yet, the registry record already has an association, or another registry record already holds the public identifier. To retry safely, repeat the request with the same clientToken; a retry returns the original association. If the publisher has reached its association quota, the request fails with ServiceQuotaExceededException (HTTP 402). Remove an unused association or request a quota increase.
- HTTP: `POST /associations` (success 201)
- CLI: `aws agent-registry-control associate-publisher`
- boto3: `associate_publisher` (client `agent-registry-control`)
- IAM actions: `agent-registry:AssociatePublisher`

Request (`AssociatePublisherRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recordArn` | string | body | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/[a-zA-Z0-9]{12}$` | The Record being associated. |
| `publisherArn` | string | body | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-z0-9-]+::[0-9]{12}:[a-zA-Z0-9._/-]+$` | The Publisher to associate the Record with. |
| `subdomain` | string | body | no | length 1..63; pattern `^[a-zA-Z0-9]([a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?$` | Optional single DNS label placed in front of the publisher domain (e.g. "agents" -> agents.acme.com). Absent means the Record sits directly on the publisher domain. |
| `categories` | list<string> | body | no | length 0..8 | Optional categorization/hierarchy applied to the public identifier. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | Optional client-provided idempotency token. Retries carrying the same token return the originally-created association instead of creating a duplicate. |

Response (`AssociatePublisherResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recordArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/[a-zA-Z0-9]{12}$` |  |
| `publicIdentifier` | string | body | length 1..512; pattern `^urn:air:([a-zA-Z0-9]([a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,63}(:[a-z0-9._-]+)*:[a-zA-Z0-9._/-]+([#;+$@][a-z][a-z0-9-]*)?$` |  |
| `publisher` | string | body | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-z0-9-]+::[0-9]{12}:[a-zA-Z0-9._/-]+$` |  |
| `status` | [AssociationStatus](shapes-1.md#associationstatus) | body |  |  |
| `statusReason` | string | body | length 0..255 | The reason for the association's current status, such as why it is suspended. Present only when a reason is available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DependencyException`](shapes-1.md#dependencyexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreatePublisher`

- Create a publisher for a domain you control. The publisher starts in ACTION_REQUIRED, and the response includes a domainChallenge. To verify the domain, create a DNS TXT record with the challenge's recordName and recordValue. When the registry finds the record, the publisher becomes ACTIVE and you can associate registry records with it. Your account can have one publisher per domain. Creating a second publisher for the same domain fails with ConflictException unless the request repeats the original clientToken, which returns the existing publisher. The request also fails with ConflictException when another account has already verified the domain. If your account has reached its Publisher quota, the request fails with ServiceQuotaExceededException (HTTP 402). Delete an unused Publisher or request a quota increase.
- HTTP: `POST /publishers` (success 201)
- CLI: `aws agent-registry-control create-publisher`
- boto3: `create_publisher` (client `agent-registry-control`)
- IAM actions: `agent-registry:CreatePublisher`, `agent-registry:TagResource`

Request (`CreatePublisherRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `value` | [Identifier](shapes-1.md#identifier) | body | yes |  |  |
| `tags` | map<string, string> | body | no | length ..50 | The tags to attach to the publisher. Each tag is a key-value pair. You can attach up to 50 tags. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | Optional client-provided idempotency token. Retries of the same Create request carrying the same token return the originally-created resource instead of creating a duplicate. Forwarded to BelfryGlobalCP. Optional and backward-compatible. |

Response (`CreatePublisherResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `value` | [Identifier](shapes-1.md#identifier) | body |  |  |
| `identifierType` | [IdentifierType](shapes-1.md#identifiertype) | body | model default `"DOMAIN"` | The identifier type. `DOMAIN` is the only supported value. |
| `status` | [VerificationStatus](shapes-1.md#verificationstatus) | body |  | The domain verification status of the publisher: - `ACTION_REQUIRED`: The registry is waiting to find the DNS TXT record described by `domainChallenge`. - `ACTIVE`: The domain is verified. You can associate registry records with the publisher. - `SUSPENDED`: The domain was verified, but a later check found the TXT record missing or changed. The publisher returns to `ACTIVE` when the record is found again, and becomes `FAILED` if the record stays missing. - `FAILED`: Verification didn't succeed, for example because the TXT record wasn't found in time or another account verified the domain first. Call `ValidatePublisher` to try again. - `DELETING`: A delete is in progress. |
| `statusReason` | string | body | length 0..255 | The reason for the publisher's current status, such as why verification failed. Present only when a reason is available. |
| `domainChallenge` | [DomainChallenge](shapes-1.md#domainchallenge) | body |  |  |
| `tags` | map<string, string> | body | length ..50 | The tags attached to the publisher. |
| `createdAt` | timestamp | body |  | The date and time that the publisher was created. |
| `updatedAt` | timestamp | body |  | The date and time that the publisher was last updated. |
| `publisherArn` | string | body | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-z0-9-]+::[0-9]{12}:[a-zA-Z0-9._/-]+$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateRegistry`

- Creates a new registry, a catalog that organizes registry records and defines their discovery authorization and record approval behavior. Creation is asynchronous: the registry begins in the CREATING status and becomes usable once it reaches READY.
- HTTP: `POST /registries` (success 202)
- CLI: `aws agent-registry-control create-registry`
- boto3: `create_registry` (client `agent-registry-control`)
- IAM actions: `agent-registry:CreateRegistry`, `agent-registry:TagResource`
- Idempotent

Request (`CreateRegistryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*$` | The name of the registry |
| `description` | string | body | no | length 1..4096; sensitive | The description of the registry |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body | no |  | The optional server-side encryption configuration for the registry. When you provide this field, the specified customer-managed Amazon Web Services KMS key encrypts the registry's content. Omit this field to use an Amazon Web Services-owned encryption key. You cannot change the encryption configuration after registry creation. |
| `discoveryConfiguration` | [DiscoveryConfiguration](shapes-1.md#discoveryconfiguration) | body | no |  | Discovery configuration for the registry |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request, but does not return an error. |
| `tags` | map<string, string> | body | no | length 1..50 | Tags to associate with the registry |
| `approvalConfiguration` | [ApprovalConfiguration](shapes-1.md#approvalconfiguration) | body | no |  | Approval configuration for registry records |
| `customMetadataSchemaConfiguration` | [CustomMetadataSchemaConfiguration](shapes-1.md#custommetadataschemaconfiguration) | body | no | sensitive | The optional custom metadata schema configuration for the registry. When provided, registry records can carry structured metadata validated against this schema. |
| `autoDetectionConfiguration` | [AutoDetectionConfiguration](shapes-1.md#autodetectionconfiguration) | body | no |  | The optional auto-detection configuration for the registry. When provided, the registry is automatically populated with resources discovered according to the configuration. Omit this field for registries whose records are managed exclusively through the Agent Registry Control API. |

Response (`CreateRegistryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `registryArn` | string | body | length 46..2048; pattern `^arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}$` | The ARN of the created registry |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateRegistryRecord`

- Creates a registry record within a registry. A registry record describes a discoverable resource, such as an MCP server, an agent, an agent skill, or a custom resource. For an agent skill, you can upload a skill package in `artifact`, or synchronize the skill from an Amazon S3 or GitHub source. Creation is asynchronous: the operation returns the record with the `CREATING` status while the registry processes it. If a GitHub user must first authorize access to the source, the operation returns the record with the `CREATE_PENDING_AUTH` status instead.
- HTTP: `POST /registries/{registryId}/records` (success 202)
- CLI: `aws agent-registry-control create-registry-record`
- boto3: `create_registry_record` (client `agent-registry-control`)
- IAM actions: `agent-registry:CreateRegistryRecord`, `agent-registry:TagResource`, `bedrock-agentcore:GetResourceOauth2Token`, `bedrock-agentcore:GetWorkloadAccessToken`, `iam:PassRole`
- Idempotent

Request (`CreateRegistryRecordRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `registryId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}$` | The identifier of the registry in which to create the record (ARN or ID) |
| `name` | string | body | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*$` | The name of the registry record |
| `displayName` | string | body | no | length 1..255 | The human-readable display name of the registry record |
| `description` | string | body | no | length 1..4096; sensitive | The description of the registry record |
| `recordType` | [RecordType](shapes-1.md#recordtype) | body | yes |  | The type of the registry record, which determines the descriptor format |
| `descriptors` | [Descriptors](shapes-1.md#descriptors) | body | yes |  | The typed descriptor content for the registry record |
| `artifact` | [RegistryRecordArtifactUpload](shapes-1.md#registryrecordartifactupload) | body | no |  | The skill package to store with the record, for a record of type `SKILL` with an `agentSkillsDefinition` descriptor. The registry validates the package after the operation returns and sets `skillMd.data` from the package's SKILL.md. A request that uploads a package can't also set a skill source or send new `skillMd.data`. |
| `recordVersion` | string | body | no | length 1..255; pattern `^[a-zA-Z0-9.-]+$` | The version of the registry record |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | Client token for idempotency |
| `provenance` | list<[Provenance](shapes-1.md#provenance)> | body | no | length ..1 | The provenance lineage entries for the registry record. This field is reserved for the Amazon Web Services Agent Registry auto-detection service principal. Requests that include this field from other callers are rejected. |
| `customMetadata` | document | body | no | sensitive | The custom metadata for the record. Values are strings or JSON booleans. |
| `tags` | map<string, string> | body | no | length 1..50 | Tags to associate with the registry record |

Response (`CreateRegistryRecordResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recordArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/[a-zA-Z0-9]{12}$` | The ARN of the created registry record |
| `status` | [RegistryRecordStatus](shapes-1.md#registryrecordstatus) | body |  | The status of the registry record. `CREATING` means that the asynchronous workflow is in progress. `CREATE_PENDING_AUTH` means that the record waits for a GitHub user to authorize access before it synchronizes from its GitHub source. For the authorization link, see `authorizationData`. |
| `authorizationData` | [AuthorizationData](shapes-1.md#authorizationdata) | body |  | The authorization that a GitHub user must complete before the record's synchronization starts. Present only in this response, and only while the status is `CREATE_PENDING_AUTH`. If the status is `CREATE_PENDING_AUTH` but this member is absent, call `UpdateRegistryRecord` with `triggerSynchronization` to get a new authorization link. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeletePublisher`

- Delete a publisher. A successful call returns an empty response. You can't delete a publisher that has registry record associations; disassociate every registry record from it first. The request fails with ConflictException while the publisher has associations or another delete is in progress. Association removals can take a few seconds to be reflected, so a delete that follows a disassociation can briefly fail with ConflictException; retry after a short wait. If the publisher ARN names your account and the publisher doesn't exist, the request fails with ResourceNotFoundException.
- HTTP: `DELETE /publishers/{publisherArn}` (success 204)
- CLI: `aws agent-registry-control delete-publisher`
- boto3: `delete_publisher` (client `agent-registry-control`)
- IAM actions: `agent-registry:DeletePublisher`
- Idempotent

Request (`DeletePublisherRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `publisherArn` | string | uri | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-z0-9-]+::[0-9]{12}:[a-zA-Z0-9._/-]+$` |  |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRegistry`

- Deletes a registry. Deletion is asynchronous: the registry transitions to the DELETING status and is removed along with its registry records.
- HTTP: `DELETE /registries/{registryId}` (success 202)
- CLI: `aws agent-registry-control delete-registry`
- boto3: `delete_registry` (client `agent-registry-control`)
- IAM actions: `agent-registry:DeleteRegistry`
- Idempotent

Request (`DeleteRegistryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `registryId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}$` | The identifier of the registry to delete (ARN or ID) |

Response (`DeleteRegistryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [RegistryStatus](shapes-1.md#registrystatus) | body |  | Current status of the registry, set to DELETING when deletion is initiated |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRegistryRecord`

- Deletes a registry record
- HTTP: `DELETE /registries/{registryId}/records/{recordId}` (success 200)
- CLI: `aws agent-registry-control delete-registry-record`
- boto3: `delete_registry_record` (client `agent-registry-control`)
- IAM actions: `agent-registry:DeleteRegistryRecord`
- Idempotent

Request (`DeleteRegistryRecordRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `registryId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}$` | The identifier of the registry containing the record (ARN or ID) |
| `recordId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/)?[a-zA-Z0-9]{12}$` | The identifier of the registry record to delete (ARN or ID) |

Response (`DeleteRegistryRecordResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisassociatePublisher`

- Remove a registry record's publisher association and release its public identifier. A successful call returns an empty response. Disassociating a registry record that has no association succeeds. If another account created the association, the request fails with AccessDeniedException.
- HTTP: `DELETE /associations/{recordArn+}` (success 204)
- CLI: `aws agent-registry-control disassociate-publisher`
- boto3: `disassociate_publisher` (client `agent-registry-control`)
- IAM actions: `agent-registry:DisassociatePublisher`
- Idempotent

Request (`DisassociatePublisherRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recordArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/[a-zA-Z0-9]{12}$` |  |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetPublisher`

- Get a publisher, including its verification status and the DNS challenge for its domain. If the publisher ARN names your account and the publisher doesn't exist, the request fails with ResourceNotFoundException.
- HTTP: `GET /publishers/{publisherArn}` (success 200)
- CLI: `aws agent-registry-control get-publisher`
- boto3: `get_publisher` (client `agent-registry-control`)
- IAM actions: `agent-registry:GetPublisher`
- Read-only

Request (`GetPublisherRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `publisherArn` | string | uri | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-z0-9-]+::[0-9]{12}:[a-zA-Z0-9._/-]+$` |  |

Response (`Publisher`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `value` | [Identifier](shapes-1.md#identifier) | body |  |  |
| `identifierType` | [IdentifierType](shapes-1.md#identifiertype) | body | model default `"DOMAIN"` | The identifier type. `DOMAIN` is the only supported value. |
| `status` | [VerificationStatus](shapes-1.md#verificationstatus) | body |  | The domain verification status of the publisher: - `ACTION_REQUIRED`: The registry is waiting to find the DNS TXT record described by `domainChallenge`. - `ACTIVE`: The domain is verified. You can associate registry records with the publisher. - `SUSPENDED`: The domain was verified, but a later check found the TXT record missing or changed. The publisher returns to `ACTIVE` when the record is found again, and becomes `FAILED` if the record stays missing. - `FAILED`: Verification didn't succeed, for example because the TXT record wasn't found in time or another account verified the domain first. Call `ValidatePublisher` to try again. - `DELETING`: A delete is in progress. |
| `statusReason` | string | body | length 0..255 | The reason for the publisher's current status, such as why verification failed. Present only when a reason is available. |
| `domainChallenge` | [DomainChallenge](shapes-1.md#domainchallenge) | body |  |  |
| `tags` | map<string, string> | body | length ..50 | The tags attached to the publisher. |
| `createdAt` | timestamp | body |  | The date and time that the publisher was created. |
| `updatedAt` | timestamp | body |  | The date and time that the publisher was last updated. |
| `publisherArn` | string | body | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-z0-9-]+::[0-9]{12}:[a-zA-Z0-9._/-]+$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRegistry`

- Gets a registry by identifier (ARN or ID)
- HTTP: `GET /registries/{registryId}` (success 200)
- CLI: `aws agent-registry-control get-registry`
- boto3: `get_registry` (client `agent-registry-control`)
- IAM actions: `agent-registry:GetRegistry`
- Read-only

Request (`GetRegistryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `registryId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}$` | The identifier of the registry to retrieve (ARN or ID) |

Response (`GetRegistryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*$` | The name of the registry |
| `description` | string | body | length 1..4096; sensitive | The description of the registry |
| `registryId` | string | body | length 12..16; pattern `^[a-zA-Z0-9]{12,16}$` | The unique identifier of the registry |
| `registryArn` | string | body | length 46..2048; pattern `^arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}$` | The ARN of the registry |
| `discoveryConfiguration` | [DiscoveryConfiguration](shapes-1.md#discoveryconfiguration) | body |  | Discovery configuration for the registry |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body |  | The server-side encryption configuration for the registry. Appears only when a customer-managed Amazon Web Services KMS key encrypts the registry. |
| `approvalConfiguration` | [ApprovalConfiguration](shapes-1.md#approvalconfiguration) | body |  | Approval configuration for registry records |
| `customMetadataSchemaConfiguration` | [CustomMetadataSchemaConfiguration](shapes-1.md#custommetadataschemaconfiguration) | body | sensitive | The custom metadata schema configuration for this registry, if one has been defined. |
| `status` | [RegistryStatus](shapes-1.md#registrystatus) | body |  | Current status of the registry |
| `statusReason` | string | body |  | The reason for the current status. Typically populated when the status indicates a failure state. |
| `autoDetection` | [AutoDetection](shapes-1.md#autodetection) | body |  | The registry's auto-detection properties, including the requested configuration and the current detection status. Present only when auto-detection was configured for the registry. |
| `createdAt` | timestamp | body |  | The timestamp when the registry was created |
| `updatedAt` | timestamp | body |  | The timestamp when the registry was last updated |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRegistryRecord`

- Retrieves the details of a registry record. The response describes the record's latest revision, including a revision that isn't approved yet. For a skill record, the operation also returns the skill package in `artifact` and the source that the registry last synchronized the skill from in `synchronizedSource`.
- HTTP: `GET /registries/{registryId}/records/{recordId}` (success 200)
- CLI: `aws agent-registry-control get-registry-record`
- boto3: `get_registry_record` (client `agent-registry-control`)
- IAM actions: `agent-registry:GetRegistryRecord`
- Read-only

Request (`GetRegistryRecordRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `registryId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}$` | The identifier of the registry containing the record (ARN or ID) |
| `recordId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/)?[a-zA-Z0-9]{12}$` | The identifier of the registry record to retrieve (ARN or ID) |

Response (`GetRegistryRecordResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `registryArn` | string | body | length 46..2048; pattern `^arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}$` | The Amazon Resource Name (ARN) of the parent registry that owns the record. |
| `recordArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/[a-zA-Z0-9]{12}$` | The Amazon Resource Name (ARN) of the registry record. |
| `recordId` | string | body | length 12..12; pattern `^[a-zA-Z0-9]{12}$` | The unique identifier of the registry record. |
| `name` | string | body | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*$` | The name of the registry record. Names are unique within a registry. |
| `displayName` | string | body | length 1..255 | The human-readable display name of the registry record. |
| `description` | string | body | length 1..4096; sensitive | A description of the registry record. |
| `recordType` | [RecordType](shapes-1.md#recordtype) | body |  | The type of the registry record, such as MCP, AGENT, SKILL, or CUSTOM. |
| `descriptors` | [Descriptors](shapes-1.md#descriptors) | body |  | The typed descriptors that define the content of the registry record. For a skill record with a skill package or a synchronized source, `skillMd.data` contains the SKILL.md that the registry took from the package or the source. |
| `recordVersion` | string | body | length 1..255; pattern `^[a-zA-Z0-9.-]+$` | The version identifier of the registry record. |
| `status` | [RegistryRecordStatus](shapes-1.md#registryrecordstatus) | body |  | The lifecycle status of the registry record. |
| `createdAt` | timestamp | body |  | The timestamp when the registry record was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the registry record was last updated. |
| `statusReason` | string | body |  | The reason for the current status. Typically populated when the status indicates a failure state. |
| `provenance` | list<[Provenance](shapes-1.md#provenance)> | body | length ..1 | The provenance lineage entries for the registry record. Populated for records created by auto-detection; each entry identifies the upstream source that the record was detected from. |
| `createdByAutoDetection` | boolean | body |  | Specifies whether the registry record was created by auto-detection. `true` indicates the record was automatically created by the service based on the registry's auto-detection configuration; `false` indicates the record was created through a control-plane API call. |
| `createdBy` | string | body | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that created the registry record. |
| `customMetadata` | document | body | sensitive | The custom metadata attached to this registry record. Values are strings (maximum 128 characters) or booleans. |
| `customMetadataSchemaComplianceStatus` | [CustomMetadataSchemaComplianceStatus](shapes-1.md#custommetadataschemacompliancestatus) | body |  | Indicates whether this record's custom metadata conforms to the registry's current schema. This status is computed at read time against the latest schema. |
| `artifact` | [RegistryRecordArtifactDownload](shapes-1.md#registryrecordartifactdownload) | body |  | The skill package of the record's latest revision, including a revision in `DRAFT` or `PENDING_APPROVAL` status, as a download URL and a SHA-256 checksum. While an update of the record is in progress or after it fails, this is the last package that passed validation, unless the update switches between an uploaded package and a synchronized one: then it is absent until the update succeeds. Absent while the record is being created or after its creation fails, and when the record has no package, for example when its content is inline or it synchronizes only SKILL.md. |
| `synchronizedSource` | [RegistryRecordSynchronizedSource](shapes-1.md#registryrecordsynchronizedsource) | body |  | The source that the registry last synchronized the record's skill content from, including when the registry read the source and which version it read. Absent until the first successful synchronization, and after an update replaces the synchronized content, for example with an uploaded package. A failed synchronization leaves this member unchanged. After you change the source, this member shows the previous source until the registry successfully synchronizes from the new source. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPublisherAssociations`

- List the registry record associations your account created. Pass publisherArn to list only the associations for that publisher; omit it to list associations across all publishers. Results are eventually consistent, so an association you just created or removed can take a few seconds to appear in or disappear from the list.
- HTTP: `GET /associations` (success 200)
- CLI: `aws agent-registry-control list-publisher-associations`
- boto3: `list_publisher_associations` (client `agent-registry-control`)
- IAM actions: `agent-registry:ListPublisherAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListPublisherAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `publisherArn` | string | query `publisherArn` | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-z0-9-]+::[0-9]{12}:[a-zA-Z0-9._/-]+$` |  |
| `maxResults` | integer | query `maxResults` | no | range 1..100 |  |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` |  |

Response (`ListPublisherAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[PublisherAssociation](shapes-1.md#publisherassociation)> | body |  | The publisher associations on this page of results. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPublishers`

- List the publishers your account owns, followed by the ACTIVE publishers shared with your account.
- HTTP: `GET /publishers` (success 200)
- CLI: `aws agent-registry-control list-publishers`
- boto3: `list_publishers` (client `agent-registry-control`)
- IAM actions: `agent-registry:ListPublishers`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListPublishersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 |  |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` |  |

Response (`ListPublishersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[PublisherSummary](shapes-1.md#publishersummary)> | body |  | Summaries of the publishers on this page of results. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRegistries`

- Lists the registries in the caller's account and Region, with optional filtering by status and discovery authorizer type
- HTTP: `POST /registries-list` (success 200)
- CLI: `aws agent-registry-control list-registries`
- boto3: `list_registries` (client `agent-registry-control`)
- IAM actions: `agent-registry:ListRegistries`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `registries`
- Read-only

Request (`ListRegistriesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..100 | Maximum number of results to return |
| `nextToken` | string | body | no | length 1..2048; pattern `^\S*$` | Token for pagination |
| `filters` | list<[RegistryFilter](shapes-1.md#registryfilter)> | body | no | length ..10 | Filters to apply to the registry list |

Response (`ListRegistriesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `registries` | list<[RegistrySummary](shapes-1.md#registrysummary)> | body |  | List of registry summaries |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | Token for next page of results |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRegistryRecords`

- Lists the registry records within a registry, with optional filtering by name, status, and record type
- HTTP: `POST /registries/{registryId}/records-list` (success 200)
- CLI: `aws agent-registry-control list-registry-records`
- boto3: `list_registry_records` (client `agent-registry-control`)
- IAM actions: `agent-registry:ListRegistryRecords`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `registryRecords`
- Read-only

Request (`ListRegistryRecordsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `registryId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}$` | The identifier of the registry to list records from (ARN or ID) |
| `maxResults` | integer | body | no | range 1..100 | Maximum number of records to return |
| `nextToken` | string | body | no | length 1..2048; pattern `^\S*$` | Token for pagination |
| `filters` | list<[RegistryRecordFilter](shapes-1.md#registryrecordfilter)> | body | no | length ..10 | Filters to apply to the registry record list |

Response (`ListRegistryRecordsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `registryRecords` | list<[RegistryRecordSummary](shapes-1.md#registryrecordsummary)> | body |  | List of registry record summaries |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | Token for next page of results |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags associated with the specified Amazon Web Services Agent Registry resource. Returns the current tag key-value pairs on the resource.
- HTTP: `GET /tags/{resourceArn+}` (success 200)
- CLI: `aws agent-registry-control list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `agent-registry-control`)
- IAM actions: `agent-registry:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource to list tags for. Supported resources include registries and registry records. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..50 | The tags currently associated with the resource, as a map of tag keys to tag values. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `SubmitRegistryRecordForApproval`

- Submits a DRAFT registry record for approval, moving it into the registry's approval workflow. Depending on the registry's approval configuration, the record is either auto-approved or set to PENDING_APPROVAL for a curator to approve or reject.
- HTTP: `POST /registries/{registryId}/records/{recordId}/submit-for-approval` (success 202)
- CLI: `aws agent-registry-control submit-registry-record-for-approval`
- boto3: `submit_registry_record_for_approval` (client `agent-registry-control`)
- IAM actions: `agent-registry:SubmitRegistryRecordForApproval`

Request (`SubmitRegistryRecordForApprovalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `registryId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}$` | The identifier of the registry containing the record (ARN or ID) |
| `recordId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/)?[a-zA-Z0-9]{12}$` | The identifier of the registry record to submit for approval (ARN or ID) |

Response (`SubmitRegistryRecordForApprovalResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `registryArn` | string | body | length 46..2048; pattern `^arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}$` | The ARN of the registry |
| `recordArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/[a-zA-Z0-9]{12}$` | The ARN of the registry record |
| `recordId` | string | body | length 12..12; pattern `^[a-zA-Z0-9]{12}$` | The ID of the registry record |
| `status` | [RegistryRecordStatus](shapes-1.md#registryrecordstatus) | body |  | The resulting status of the registry record |
| `updatedAt` | timestamp | body |  | The timestamp when the record was last updated |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds or overwrites one or more tags for the specified Amazon Web Services Agent Registry resource. Tags are key-value pairs that you can use to categorize and manage Amazon Web Services resources. If a tag with the same key already exists on the resource, the service replaces its value with the value you specify.
- HTTP: `POST /tags/{resourceArn+}` (success 204)
- CLI: `aws agent-registry-control tag-resource`
- boto3: `tag_resource` (client `agent-registry-control`)
- IAM actions: `agent-registry:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource to tag. Supported resources include registries and registry records. |
| `tags` | map<string, string> | body | yes | length 1..50 | The tags to apply to the resource, as a map of tag keys to tag values. Tag keys must be unique within the request. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes one or more tags from the specified Amazon Web Services Agent Registry resource. The operation removes only the tags whose keys you supply; other tags on the resource remain unchanged.
- HTTP: `DELETE /tags/{resourceArn+}` (success 204)
- CLI: `aws agent-registry-control untag-resource`
- boto3: `untag_resource` (client `agent-registry-control`)
- IAM actions: `agent-registry:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource to remove tags from. Supported resources include registries and registry records. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 1..50 | The keys of the tags to remove from the resource. Tags with keys not included in this list remain on the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdatePublisherAssociationApprovalStatus`

- Record the curator's decision (APPROVED or REJECTED) on a registry record's publisher association. A successful call returns an empty response. Repeating the decision the association already holds changes nothing; the same approvalStatus with a different approvalStatusReason updates the reason. If the caller has no publisher association for the registry record, the request fails with AccessDeniedException. A ConflictException (HTTP 409) means the association is not in a state that accepts the decision (e.g. not PENDING_APPROVAL/APPROVED/REJECTED) or it changed while the request was being applied; read it again before deciding whether to resubmit.
- HTTP: `PATCH /associations/{recordArn+}` (success 200)
- CLI: `aws agent-registry-control update-publisher-association-approval-status`
- boto3: `update_publisher_association_approval_status` (client `agent-registry-control`)
- IAM actions: `agent-registry:UpdatePublisherAssociationApprovalStatus`
- Idempotent

Request (`UpdatePublisherAssociationApprovalStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recordArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/[a-zA-Z0-9]{12}$` |  |
| `approvalStatus` | [AssociationApprovalStatus](shapes-1.md#associationapprovalstatus) | body | yes |  |  |
| `approvalStatusReason` | string | body | yes | length 0..255 | The curator's reason for the decision; may be empty. |

Response (`UpdatePublisherAssociationApprovalStatusResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRegistry`

- Updates an existing registry. This operation uses PATCH semantics: specify only the fields you want to change, and omit the rest to leave them unchanged. Updates are applied asynchronously and the registry transitions to the UPDATING status while they are processed.
- HTTP: `PATCH /registries/{registryId}` (success 202)
- CLI: `aws agent-registry-control update-registry`
- boto3: `update_registry` (client `agent-registry-control`)
- IAM actions: `agent-registry:UpdateRegistry`

Request (`UpdateRegistryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `registryId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}$` | The identifier of the registry to update (ARN or ID) |
| `name` | string | body | no | length 1..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*$` | The updated name of the registry |
| `description` | [UpdatedDescription](shapes-1.md#updateddescription) | body | no |  | The updated description of the registry |
| `discoveryConfiguration` | [UpdatedDiscoveryConfiguration](shapes-1.md#updateddiscoveryconfiguration) | body | no |  | The updated discovery configuration. Changing the discovery authorization can break existing consumers that rely on the previous authorization type. |
| `approvalConfiguration` | [UpdatedApprovalConfiguration](shapes-1.md#updatedapprovalconfiguration) | body | no |  | The updated approval configuration. The change applies only to records that move to PENDING_APPROVAL after the update; records already in PENDING_APPROVAL are unaffected. |
| `customMetadataSchemaConfiguration` | [UpdatedCustomMetadataSchemaConfiguration](shapes-1.md#updatedcustommetadataschemaconfiguration) | body | no |  | The new custom metadata schema configuration, which replaces the current one. You can add fields and allowed values, but you can't remove a field or an allowed value, or change a field's type. |
| `autoDetectionConfiguration` | [UpdatedAutoDetectionConfiguration](shapes-1.md#updatedautodetectionconfiguration) | body | no |  | The updated auto-detection configuration for the registry, with PATCH semantics. Omit this field to leave the current configuration unchanged. Supply an empty wrapper to unset it. Supply `optionalValue` to replace it. |

Response (`UpdateRegistryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*$` | The name of the registry |
| `description` | string | body | length 1..4096; sensitive | The description of the registry |
| `registryId` | string | body | length 12..16; pattern `^[a-zA-Z0-9]{12,16}$` | The unique identifier of the registry |
| `registryArn` | string | body | length 46..2048; pattern `^arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}$` | The ARN of the registry |
| `discoveryConfiguration` | [DiscoveryConfiguration](shapes-1.md#discoveryconfiguration) | body |  | Discovery configuration for the registry |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body |  | The server-side encryption configuration for the registry. Appears only when a customer-managed Amazon Web Services KMS key encrypts the registry. |
| `approvalConfiguration` | [ApprovalConfiguration](shapes-1.md#approvalconfiguration) | body |  | Approval configuration for registry records |
| `customMetadataSchemaConfiguration` | [CustomMetadataSchemaConfiguration](shapes-1.md#custommetadataschemaconfiguration) | body | sensitive | The custom metadata schema configuration for this registry, if one has been defined. |
| `status` | [RegistryStatus](shapes-1.md#registrystatus) | body |  | Current status of the registry |
| `statusReason` | string | body |  | The reason for the current status. Typically populated when the status indicates a failure state. |
| `autoDetection` | [AutoDetection](shapes-1.md#autodetection) | body |  | The registry's auto-detection properties, including the requested configuration and the current detection status. Present only when auto-detection was configured for the registry. |
| `createdAt` | timestamp | body |  | The timestamp when the registry was created |
| `updatedAt` | timestamp | body |  | The timestamp when the registry was last updated |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRegistryRecord`

- Updates a registry record. The update is asynchronous: the operation returns the record with the `UPDATING` status while the registry processes it. If a GitHub user must first authorize access to the record's skill source, the operation returns the record with the `UPDATE_PENDING_AUTH` status instead. Fields that use update wrappers follow PATCH semantics: omit the field to leave it unchanged.
- HTTP: `PATCH /registries/{registryId}/records/{recordId}` (success 202)
- CLI: `aws agent-registry-control update-registry-record`
- boto3: `update_registry_record` (client `agent-registry-control`)
- IAM actions: `agent-registry:UpdateRegistryRecord`, `bedrock-agentcore:GetResourceOauth2Token`, `bedrock-agentcore:GetWorkloadAccessToken`, `iam:PassRole`

Request (`UpdateRegistryRecordRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `registryId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}$` | The identifier of the registry containing the record (ARN or ID) |
| `recordId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/)?[a-zA-Z0-9]{12}$` | The identifier of the registry record to update (ARN or ID) |
| `name` | string | body | no | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*$` | The updated name of the registry record. Omit to leave the name unchanged. |
| `displayName` | [UpdatedDisplayName](shapes-1.md#updateddisplayname) | body | no |  | The updated display name of the registry record. Omit to leave the display name unchanged; provide an empty wrapper to unset it. |
| `description` | [UpdatedDescription](shapes-1.md#updateddescription) | body | no |  | The updated description of the registry record. Omit to leave the description unchanged; provide an empty wrapper to unset it. |
| `recordType` | [RecordType](shapes-1.md#recordtype) | body | no |  | The updated type of the registry record. Omit to leave the record type unchanged. |
| `descriptors` | [UpdatedDescriptors](shapes-1.md#updateddescriptors) | body | no |  | The updated typed descriptor content for the registry record. Omit to leave the descriptors unchanged. |
| `artifact` | [UpdatedRegistryRecordArtifact](shapes-1.md#updatedregistryrecordartifact) | body | no |  | The change to the record's uploaded skill package. Omit it to keep the current package, specify an empty object to remove an uploaded package, or specify `optionalValue` to upload a new package. An empty object doesn't remove a package that the record synchronizes from a source. To stop that synchronization, remove `skillPackage`. A request that changes `skillMd.data` replaces the record's package with that text, even if you omit this member. |
| `recordVersion` | string | body | no | length 1..255; pattern `^[a-zA-Z0-9.-]+$` | The updated version of the registry record. Omit to leave the version unchanged. |
| `customMetadata` | [UpdatedCustomMetadataMap](shapes-1.md#updatedcustommetadatamap) | body | no |  | The updated custom metadata for the registry record. Values can be strings (maximum 128 characters) or native JSON booleans (`true` or `false`). Omit to leave the existing metadata unchanged. Supply the wrapper with a full replacement set to update, or with a null value to clear all metadata. |
| `triggerSynchronization` | boolean | body | no |  | Specifies whether to synchronize the record's descriptor content from its source. For a skill record, the registry reads the stored `skillMd.source` or `skillPackage.source` again, because it doesn't watch the source for changes. For a GitHub source, the operation also returns a new authorization link when one is needed. An update that sets a different skill source starts a synchronization even if you omit this member. |
| `forceAuthentication` | boolean | body | no |  | Specifies whether to ask a GitHub user to authorize access again, even when the current authorization still works, for example to use a different GitHub account. You can use it only together with `triggerSynchronization`, for a GitHub source whose credential provider uses the `AUTHORIZATION_CODE` grant. The new authorization also replaces the one that the same IAM principal's other records in the registry use for the same host, credential provider, scopes, and custom parameters. |
| `provenance` | list<[Provenance](shapes-1.md#provenance)> | body | no | length ..1 | The provenance lineage re-assertion for the registry record. This field is reserved for the Amazon Web Services Agent Registry auto-detection service principal. Requests that include this field from other callers are rejected. The source identity of an existing lineage is immutable; a re-assertion may only refresh the source details. |

Response (`UpdateRegistryRecordResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `registryArn` | string | body | length 46..2048; pattern `^arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}$` | The Amazon Resource Name (ARN) of the parent registry that owns the record. |
| `recordArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/[a-zA-Z0-9]{12}$` | The Amazon Resource Name (ARN) of the registry record. |
| `recordId` | string | body | length 12..12; pattern `^[a-zA-Z0-9]{12}$` | The unique identifier of the registry record. |
| `name` | string | body | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*$` | The name of the registry record. Names are unique within a registry. |
| `displayName` | string | body | length 1..255 | The human-readable display name of the registry record. |
| `description` | string | body | length 1..4096; sensitive | A description of the registry record. |
| `recordType` | [RecordType](shapes-1.md#recordtype) | body |  | The type of the registry record, such as MCP, AGENT, SKILL, or CUSTOM. |
| `descriptors` | [Descriptors](shapes-1.md#descriptors) | body |  | The typed descriptors that define the content of the registry record. |
| `recordVersion` | string | body | length 1..255; pattern `^[a-zA-Z0-9.-]+$` | The version identifier of the registry record. |
| `status` | [RegistryRecordStatus](shapes-1.md#registryrecordstatus) | body |  | The lifecycle status of the registry record. `UPDATE_PENDING_AUTH` means that the update waits for a GitHub user to authorize access before the record synchronizes from its GitHub source. For the authorization link, see `authorizationData`. |
| `createdAt` | timestamp | body |  | The timestamp when the registry record was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the registry record was last updated. |
| `statusReason` | string | body |  | The reason for the current status. Typically populated when the status indicates a failure state. |
| `provenance` | list<[Provenance](shapes-1.md#provenance)> | body | length ..1 | The provenance lineage entries for the registry record. Populated for records created by auto-detection; each entry identifies the upstream source that the record was detected from. |
| `createdByAutoDetection` | boolean | body |  | Specifies whether the registry record was created by auto-detection. `true` indicates the record was automatically created by the service based on the registry's auto-detection configuration; `false` indicates the record was created through a control-plane API call. |
| `createdBy` | string | body | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that created the registry record. |
| `customMetadata` | document | body | sensitive | The custom metadata attached to this registry record. Values are strings (maximum 128 characters) or booleans. |
| `customMetadataSchemaComplianceStatus` | [CustomMetadataSchemaComplianceStatus](shapes-1.md#custommetadataschemacompliancestatus) | body |  | Indicates whether this record's custom metadata conforms to the registry's current schema. This status is computed at read time against the latest schema. |
| `authorizationData` | [AuthorizationData](shapes-1.md#authorizationdata) | body |  | The authorization that a GitHub user must complete before the record's synchronization starts. Present only in this response, and only while the status is `UPDATE_PENDING_AUTH`. If the status is `UPDATE_PENDING_AUTH` but this member is absent, call `UpdateRegistryRecord` again with `triggerSynchronization` to get a new authorization link. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRegistryRecordStatus`

- Updates the status of a registry record as part of the registry's curation workflow, for example to approve or reject a record that is pending approval, or to deprecate an approved record so that it is no longer discoverable
- HTTP: `PATCH /registries/{registryId}/records/{recordId}/status` (success 202)
- CLI: `aws agent-registry-control update-registry-record-status`
- boto3: `update_registry_record_status` (client `agent-registry-control`)
- IAM actions: `agent-registry:UpdateRegistryRecordStatus`

Request (`UpdateRegistryRecordStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `registryId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}$` | The identifier of the registry containing the record (ARN or ID) |
| `recordId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/)?[a-zA-Z0-9]{12}$` | The identifier of the registry record to update the status of (ARN or ID) |
| `status` | [RegistryRecordStatus](shapes-1.md#registryrecordstatus) | body | yes |  | The target status for the registry record |
| `statusReason` | string | body | yes | length 0..255 | The reason for the status change, for example why the record was approved, rejected, or deprecated |

Response (`UpdateRegistryRecordStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `registryArn` | string | body | length 46..2048; pattern `^arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}$` | The ARN of the registry |
| `recordArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/[a-zA-Z0-9]{12}$` | The ARN of the registry record |
| `recordId` | string | body | length 12..12; pattern `^[a-zA-Z0-9]{12}$` | The ID of the registry record |
| `status` | [RegistryRecordStatus](shapes-1.md#registryrecordstatus) | body |  | The resulting status of the registry record |
| `statusReason` | string | body |  | The reason for the status change |
| `updatedAt` | timestamp | body |  | The timestamp when the record was last updated |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ValidatePublisher`

- Restart domain verification for a publisher in FAILED or SUSPENDED. The publisher returns to ACTION_REQUIRED with a new domainChallenge, which the response includes. Update the DNS TXT record with the new recordValue; the previous value no longer verifies the domain. The request fails with ConflictException when the publisher is ACTIVE, verification is already in progress (ACTION_REQUIRED), or the publisher is being deleted.
- HTTP: `POST /publishers/{publisherArn}/verification` (success 200)
- CLI: `aws agent-registry-control validate-publisher`
- boto3: `validate_publisher` (client `agent-registry-control`)
- IAM actions: `agent-registry:ValidatePublisher`

Request (`ValidatePublisherRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `publisherArn` | string | uri | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-z0-9-]+::[0-9]{12}:[a-zA-Z0-9._/-]+$` |  |

Response (`ValidatePublisherResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `value` | [Identifier](shapes-1.md#identifier) | body |  |  |
| `identifierType` | [IdentifierType](shapes-1.md#identifiertype) | body | model default `"DOMAIN"` | The identifier type. `DOMAIN` is the only supported value. |
| `status` | [VerificationStatus](shapes-1.md#verificationstatus) | body |  | The domain verification status of the publisher: - `ACTION_REQUIRED`: The registry is waiting to find the DNS TXT record described by `domainChallenge`. - `ACTIVE`: The domain is verified. You can associate registry records with the publisher. - `SUSPENDED`: The domain was verified, but a later check found the TXT record missing or changed. The publisher returns to `ACTIVE` when the record is found again, and becomes `FAILED` if the record stays missing. - `FAILED`: Verification didn't succeed, for example because the TXT record wasn't found in time or another account verified the domain first. Call `ValidatePublisher` to try again. - `DELETING`: A delete is in progress. |
| `statusReason` | string | body | length 0..255 | The reason for the publisher's current status, such as why verification failed. Present only when a reason is available. |
| `domainChallenge` | [DomainChallenge](shapes-1.md#domainchallenge) | body |  |  |
| `tags` | map<string, string> | body | length ..50 | The tags attached to the publisher. |
| `createdAt` | timestamp | body |  | The date and time that the publisher was created. |
| `updatedAt` | timestamp | body |  | The date and time that the publisher was last updated. |
| `publisherArn` | string | body | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-z0-9-]+::[0-9]{12}:[a-zA-Z0-9._/-]+$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/agent-registry-control/service/2025-12-01/agent-registry-control-2025-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: input members of the operation `UpdateRegistryRecordStatus`: the model description of `statusReason` says "The reason for the status change, for example why the record was approved, rejected, or deprecated" (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_agent-registry.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/agent-registry-control/2025-12-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/agent-registry-control/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
