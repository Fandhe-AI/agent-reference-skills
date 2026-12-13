---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/schemas/service/2019-12-02/schemas-2019-12-02.json
---

# Schemas data types (schemas)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `schemas`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/schemas/service/2019-12-02/schemas-2019-12-02.json#L1230-L1246 (shape `DiscovererState`, lines 1230-1246 of the model file, verbatim):

```json
    "com.amazonaws.schemas#DiscovererState": {
      "type": "enum",
      "members": {
        "STARTED": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "STARTED"
          }
        },
        "STOPPED": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "STOPPED"
          }
        }
      }
    },
```

## Options / Props

### BadRequestException

- Kind: structure (error, client, HTTP 400)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | yes |  | The error code. |
| `Message` | string | yes |  | The message string of the error output. |

### CodeGenerationStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_IN_PROGRESS` |  |
| `CREATE_COMPLETE` |  |
| `CREATE_FAILED` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | yes |  | The error code. |
| `Message` | string | yes |  | The message string of the error output. |

### DiscovererState

- Kind: enum

| Value | Description |
|---|---|
| `STARTED` |  |
| `STOPPED` |  |

### DiscovererSummary

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DiscovererArn` | string | no |  | The ARN of the discoverer. |
| `DiscovererId` | string | no |  | The ID of the discoverer. |
| `SourceArn` | string | no |  | The ARN of the event bus. |
| `State` | [DiscovererState](shapes-1.md#discovererstate) | no |  | The state of the discoverer. |
| `CrossAccount` | boolean | no |  | The Status if the discoverer will discover schemas from events sent from another account. |
| `Tags` | map<string, string> | no |  | Tags associated with the resource. |

### ForbiddenException

- Kind: structure (error, client, HTTP 403)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | yes |  | The error code. |
| `Message` | string | yes |  | The message string of the error output. |

### GoneException

- Kind: structure (error, client, HTTP 410)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | yes |  | The error code. |
| `Message` | string | yes |  | The message string of the error output. |

### InternalServerErrorException

- Kind: structure (error, server, HTTP 500)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | yes |  | The error code. |
| `Message` | string | yes |  | The message string of the error output. |

### NotFoundException

- Kind: structure (error, client, HTTP 404)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | yes |  | The error code. |
| `Message` | string | yes |  | The message string of the error output. |

### PreconditionFailedException

- Kind: structure (error, client, HTTP 412)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | yes |  | The error code. |
| `Message` | string | yes |  | The message string of the error output. |

### RegistrySummary

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegistryArn` | string | no |  | The ARN of the registry. |
| `RegistryName` | string | no |  | The name of the registry. |
| `Tags` | map<string, string> | no |  | Tags associated with the registry. |

### SchemaSummary

- Kind: structure
- A summary of schema details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LastModified` | timestamp | no |  | The date and time that schema was modified. |
| `SchemaArn` | string | no |  | The ARN of the schema. |
| `SchemaName` | string | no |  | The name of the schema. |
| `Tags` | map<string, string> | no |  | Tags associated with the schema. |
| `VersionCount` | long | no |  | The number of versions available for the schema. |

### SchemaVersionSummary

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaArn` | string | no |  | The ARN of the schema version. |
| `SchemaName` | string | no |  | The name of the schema. |
| `SchemaVersion` | string | no |  | The version number of the schema. |
| `Type` | [Type](shapes-1.md#type) | no |  | The type of schema. |

### SearchSchemaSummary

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegistryName` | string | no |  | The name of the registry. |
| `SchemaArn` | string | no |  | The ARN of the schema. |
| `SchemaName` | string | no |  | The name of the schema. |
| `SchemaVersions` | list<[SearchSchemaVersionSummary](shapes-1.md#searchschemaversionsummary)> | no |  | An array of schema version summaries. |

### SearchSchemaVersionSummary

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedDate` | timestamp | no |  | The date the schema version was created. |
| `SchemaVersion` | string | no |  | The version number of the schema |
| `Type` | [Type](shapes-1.md#type) | no |  | The type of schema. |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | yes |  | The error code. |
| `Message` | string | yes |  | The message string of the error output. |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | yes |  | The error code. |
| `Message` | string | yes |  | The message string of the error output. |

### Type

- Kind: enum

| Value | Description |
|---|---|
| `OpenApi3` |  |
| `JSONSchemaDraft4` |  |

### UnauthorizedException

- Kind: structure (error, client, HTTP 401)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | yes |  | The error code. |
| `Message` | string | yes |  | The message string of the error output. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/schemas/service/2019-12-02/schemas-2019-12-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
