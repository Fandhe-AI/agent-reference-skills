---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/agent-discovery/service/2022-07-26/agent-discovery-2022-07-26.json
---

# Agent Discovery data types (agent-discovery)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `agent-discovery`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/agent-discovery/service/2022-07-26/agent-discovery-2022-07-26.json#L784-L797 (shape `DescriptorSource`, lines 784-797 of the model file, verbatim):

```json
    "com.amazonaws.agentdiscovery#DescriptorSource": {
      "type": "structure",
      "members": {
        "fromUrl": {
          "target": "com.amazonaws.agentdiscovery#DescriptorSourceUrl",
          "traits": {
            "smithy.api#documentation": "The URL that hosts the descriptor content."
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "Reference to descriptor content hosted at a URL."
      }
    },
```

## Options / Props

### ArdErrorCode

- Kind: enum
- ARD's error classification (Appendix B). Values are ARD's, uppercase on the wire.

| Value | Description |
|---|---|
| `INVALID_ARGUMENT` |  |
| `UNAUTHENTICATED` |  |
| `NOT_FOUND` |  |
| `RATE_LIMIT_EXCEEDED` |  |
| `INTERNAL_ERROR` |  |

### DescriptorEntry

- Kind: structure
- A descriptor slot value (A2A card, MCP server card, skills definition, custom). Content is either inline (`data`) or a reference (`source`). `additionalData` carries nested sub-descriptors (e.g. mcpServer.tools, agentSkillsDefinition.skillMd).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | string | no | length 0..131072 | Inline descriptor content (JSON string). |
| `version` | string | no | length 1..64 | Descriptor type version. |
| `source` | [DescriptorSource](shapes-1.md#descriptorsource) | no |  | Reference to externally-hosted descriptor content. |
| `additionalData` | map<string, [DescriptorEntry](shapes-1.md#descriptorentry)> | no | length ..32 | Nested sub-descriptors keyed by slot name (e.g. `tools`, `skillMd`). |

### DescriptorSource

- Kind: structure
- Reference to descriptor content hosted at a URL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fromUrl` | [DescriptorSourceUrl](shapes-1.md#descriptorsourceurl) | no |  | The URL that hosts the descriptor content. |

### DescriptorSourceUrl

- Kind: structure
- A URL that hosts descriptor content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | yes | length 1..2048 | The URL of the externally hosted descriptor content. |

### Identifier

- Kind: union
- The resolvable identifier value. Discriminated union — exactly one member is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | no | length 1..253; pattern `^(?=.{1,253}$)([a-zA-Z0-9]([a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,63}$` | Verified domain (e.g. example.com). |
| `uri` | string | no | length 1..2048 | Arbitrary resolvable URI (urn / url / did). |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- Thrown on an internal defect — a bug or malformed state, not a failed dependency.<br>⚠️ Deliberately a \*\*permanent\*\* failure. Repeating a request that failed to serialize will fail identically, so treating a 500 as retryable would spin a poison message through redelivery forever instead of letting it reach a dead-letter queue. Dependency failures that \*are\* worth retrying use `ServiceUnavailableException` and its 503 instead.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `errorCode` | [ArdErrorCode](shapes-1.md#arderrorcode) | no |  | ARD's Appendix B code on the ARD surface, `INTERNAL_ERROR`. |

### ProvenanceLink

- Kind: structure
- Lineage of a record (AI Catalog Provenance Link Object), with only its required members.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `relation` | [ProvenanceRelation](shapes-1.md#provenancerelation) | yes |  | How the contributor got the record. |
| `sourceId` | string | yes | length 1..2048 | The source of the record. Not always a URI. On `publishedFrom` it's the value of the record's `identifier` union member, `identifier.uri` or `identifier.domain`, unchanged. On `discoveredFrom` it's the name the registry gave the partner source when it was configured for crawling, not a URL. |

### ProvenanceRelation

- Kind: enum
- A provenance link's `relation`, in AI Catalog's verb-phrase style (AI Catalog leaves it free text), and the value of an ARD entry's `com.amazon.route53.registry.origin` extension. The `provenance` filter on SearchPublicRecords and ARD takes these values or `authoritative`, `discovered` and `federated`, in any case.

| Value | Description |
|---|---|
| `publishedFrom` | Published to the registry by the record's owner. |
| `discoveredFrom` | Discovered by the registry at a partner source. |
| `federatedFrom` | Received from a peer registry. |

### PublicRecord

- Kind: structure
- A public record returned by search. Only the record's public descriptors are included.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | [Identifier](shapes-1.md#identifier) | yes |  |  |
| `displayName` | string | yes | length 1..255 | The record's display name. |
| `description` | string | no | length 0..4096 | A description of the record. |
| `recordType` | [RecordType](shapes-1.md#recordtype) | yes |  | The kind of resource the record describes, such as an agent, a tool, or a skill. |
| `domain` | string | no | length 1..253; pattern `^(?=.{1,253}$)([a-zA-Z0-9]([a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,63}$` |  |
| `descriptors` | map<string, [DescriptorEntry](shapes-1.md#descriptorentry)> | no | length ..32 | Every PUBLIC descriptor slot the record was published with, as published: each slot's `source`, inline `data`, `version` and nested `additionalData`, the `custom` slot included. Absent on a record discovered at a partner source; ARD serves the partner's cards. |
| `trustManifests` | list<[TrustManifest](shapes-1.md#trustmanifest)> | no | length ..10 | Trust Manifests (AI Catalog Trust Manifest Object), today only the registry's own, `contributor` `did:web:agent-registry.global.api.aws`. Its one provenance link says how the registry got the record: `relation` is `publishedFrom` for a record its owner published and `discoveredFrom` for one the registry discovered at a partner source, with `sourceId` as `ProvenanceLink.sourceId` describes. The `provenance` filter takes the same values (see `ProvenanceRelation`). It's left off when the registry can't name the source: a `federatedFrom` record until the index carries the peer registry, a discovered record with no source, or a missing or unknown origin. The manifest is unsigned, so it attributes the claim to the registry and doesn't authenticate it. |
| `recordVersion` | string | no | length 1..128 | The record's version string, set by its publisher. Left off when the record has none, for example a discovered record whose source carries no version. |
| `createdAt` | timestamp | no |  | When the record was created. |
| `updatedAt` | timestamp | no |  | When the record was last updated. |

### RecordType

- Kind: enum

| Value | Description |
|---|---|
| `AGENT` |  |
| `TOOL` |  |
| `SKILL` |  |
| `CUSTOM` |  |
| `GATEWAY` |  |
| `WEB_BOT` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- Thrown when the caller exceeds a rate/burst limit (D-9). ARD's code for it is `RATE_LIMIT_EXCEEDED`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `errorCode` | [ArdErrorCode](shapes-1.md#arderrorcode) | no |  |  |

### TrustManifest

- Kind: structure
- One contributor's trust metadata about a record (AI Catalog Trust Manifest Object), with only the members the registry sets. AI Catalog's other members (`subject`, `signature`, `trustSchema`, `attestations`, `extensions`) are optional, so each can be added when something sets it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contributor` | string | yes | length 1..2048 | Absolute URI of the contributor these claims are attributed to. |
| `provenance` | list<[ProvenanceLink](shapes-1.md#provenancelink)> | no | length ..20 | The record's lineage as the contributor states it: how the contributor got the record, and from which source. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- Thrown when a request fails input validation.<br>`errorCode` carries ARD's Appendix B code, `INVALID_ARGUMENT`, which ARD's OpenAPI makes a required member of every error body on the ARD surface. The Amazon-shaped and internal surfaces leave it unset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `errorCode` | [ArdErrorCode](shapes-1.md#arderrorcode) | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/agent-discovery/service/2022-07-26/agent-discovery-2022-07-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
