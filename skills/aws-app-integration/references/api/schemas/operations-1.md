---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/schemas/service/2019-12-02/schemas-2019-12-02.json
---

# Schemas operations (schemas)

## Signature / Usage

Operations of `schemas` (sdkId `schemas`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateDiscoverer`, built from the `smithy.api#http` trait; no values or body.

```http
POST /v1/discoverers HTTP/1.1
```

## Options / Props

### `CreateDiscoverer`

- Creates a discoverer.
- HTTP: `POST /v1/discoverers` (success 201)
- CLI: `aws schemas create-discoverer`
- boto3: `create_discoverer` (client `schemas`)
- IAM actions: `schemas:CreateDiscoverer`, `schemas:TagResource`

Request (`CreateDiscovererRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Description` | string | body | no | length 0..256 | A description for the discoverer. |
| `SourceArn` | string | body | yes | length 20..1600 | The ARN of the event bus. |
| `CrossAccount` | boolean | body | no |  | Support discovery of schemas in events sent to the bus from another account. (default: true). |
| `Tags` | map<string, string> | body | no |  | Tags associated with the resource. |

Response (`CreateDiscovererResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | body |  | The description of the discoverer. |
| `DiscovererArn` | string | body |  | The ARN of the discoverer. |
| `DiscovererId` | string | body |  | The ID of the discoverer. |
| `SourceArn` | string | body |  | The ARN of the event bus. |
| `State` | [DiscovererState](shapes-1.md#discovererstate) | body |  | The state of the discoverer. |
| `CrossAccount` | boolean | body |  | The Status if the discoverer will discover schemas from events sent from another account. |
| `Tags` | map<string, string> | body |  | Tags associated with the resource. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateRegistry`

- Creates a registry.
- HTTP: `POST /v1/registries/name/{RegistryName}` (success 201)
- CLI: `aws schemas create-registry`
- boto3: `create_registry` (client `schemas`)
- IAM actions: `schemas:CreateRegistry`, `schemas:TagResource`

Request (`CreateRegistryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Description` | string | body | no | length 0..256 | A description of the registry to be created. |
| `RegistryName` | string | uri | yes |  | The name of the registry. |
| `Tags` | map<string, string> | body | no |  | Tags to associate with the registry. |

Response (`CreateRegistryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | body |  | The description of the registry. |
| `RegistryArn` | string | body |  | The ARN of the registry. |
| `RegistryName` | string | body |  | The name of the registry. |
| `Tags` | map<string, string> | body |  | Tags associated with the registry. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateSchema`

- Creates a schema definition.<br>Note:<br>Inactive schemas will be deleted after two years.
- HTTP: `POST /v1/registries/name/{RegistryName}/schemas/name/{SchemaName}` (success 201)
- CLI: `aws schemas create-schema`
- boto3: `create_schema` (client `schemas`)
- IAM actions: `schemas:CreateSchema`, `schemas:TagResource`

Request (`CreateSchemaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Content` | string | body | yes | length 1..100000 | The source of the schema definition. |
| `Description` | string | body | no | length 0..256 | A description of the schema. |
| `RegistryName` | string | uri | yes |  | The name of the registry. |
| `SchemaName` | string | uri | yes |  | The name of the schema. |
| `Tags` | map<string, string> | body | no |  | Tags associated with the schema. |
| `Type` | [Type](shapes-1.md#type) | body | yes |  | The type of schema. |

Response (`CreateSchemaResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | body |  | The description of the schema. |
| `LastModified` | timestamp | body |  | The date and time that schema was modified. |
| `SchemaArn` | string | body |  | The ARN of the schema. |
| `SchemaName` | string | body |  | The name of the schema. |
| `SchemaVersion` | string | body |  | The version number of the schema |
| `Tags` | map<string, string> | body |  |  |
| `Type` | string | body |  | The type of the schema. |
| `VersionCreatedDate` | timestamp | body |  | The date the schema version was created. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteDiscoverer`

- Deletes a discoverer.
- HTTP: `DELETE /v1/discoverers/id/{DiscovererId}` (success 204)
- CLI: `aws schemas delete-discoverer`
- boto3: `delete_discoverer` (client `schemas`)
- IAM actions: `schemas:DeleteDiscoverer`

Request (`DeleteDiscovererRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DiscovererId` | string | uri | yes |  | The ID of the discoverer. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteRegistry`

- Deletes a Registry.
- HTTP: `DELETE /v1/registries/name/{RegistryName}` (success 204)
- CLI: `aws schemas delete-registry`
- boto3: `delete_registry` (client `schemas`)
- IAM actions: `schemas:DeleteRegistry`

Request (`DeleteRegistryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RegistryName` | string | uri | yes |  | The name of the registry. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteResourcePolicy`

- Delete the resource-based policy attached to the specified registry.
- HTTP: `DELETE /v1/policy` (success 204)
- CLI: `aws schemas delete-resource-policy`
- boto3: `delete_resource_policy` (client `schemas`)
- IAM actions: `schemas:DeleteResourcePolicy`

Request (`DeleteResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RegistryName` | string | query `registryName` | no |  | The name of the registry. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteSchema`

- Delete a schema definition.
- HTTP: `DELETE /v1/registries/name/{RegistryName}/schemas/name/{SchemaName}` (success 204)
- CLI: `aws schemas delete-schema`
- boto3: `delete_schema` (client `schemas`)
- IAM actions: `schemas:DeleteSchema`

Request (`DeleteSchemaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RegistryName` | string | uri | yes |  | The name of the registry. |
| `SchemaName` | string | uri | yes |  | The name of the schema. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteSchemaVersion`

- Delete the schema version definition
- HTTP: `DELETE /v1/registries/name/{RegistryName}/schemas/name/{SchemaName}/version/{SchemaVersion}` (success 204)
- CLI: `aws schemas delete-schema-version`
- boto3: `delete_schema_version` (client `schemas`)
- IAM actions: `schemas:DeleteSchemaVersion`

Request (`DeleteSchemaVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RegistryName` | string | uri | yes |  | The name of the registry. |
| `SchemaName` | string | uri | yes |  | The name of the schema. |
| `SchemaVersion` | string | uri | yes |  | The version number of the schema |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DescribeCodeBinding`

- Describe the code binding URI.
- HTTP: `GET /v1/registries/name/{RegistryName}/schemas/name/{SchemaName}/language/{Language}` (success 200)
- CLI: `aws schemas describe-code-binding`
- boto3: `describe_code_binding` (client `schemas`)
- IAM actions: `schemas:DescribeCodeBinding`

Request (`DescribeCodeBindingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Language` | string | uri | yes |  | The language of the code binding. |
| `RegistryName` | string | uri | yes |  | The name of the registry. |
| `SchemaName` | string | uri | yes |  | The name of the schema. |
| `SchemaVersion` | string | query `schemaVersion` | no |  | Specifying this limits the results to only this schema version. |

Response (`DescribeCodeBindingResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CreationDate` | timestamp | body |  | The time and date that the code binding was created. |
| `LastModified` | timestamp | body |  | The date and time that code bindings were modified. |
| `SchemaVersion` | string | body |  | The version number of the schema. |
| `Status` | [CodeGenerationStatus](shapes-1.md#codegenerationstatus) | body |  | The current status of code binding generation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DescribeDiscoverer`

- Describes the discoverer.
- HTTP: `GET /v1/discoverers/id/{DiscovererId}` (success 200)
- CLI: `aws schemas describe-discoverer`
- boto3: `describe_discoverer` (client `schemas`)
- IAM actions: `schemas:DescribeDiscoverer`

Request (`DescribeDiscovererRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DiscovererId` | string | uri | yes |  | The ID of the discoverer. |

Response (`DescribeDiscovererResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | body |  | The description of the discoverer. |
| `DiscovererArn` | string | body |  | The ARN of the discoverer. |
| `DiscovererId` | string | body |  | The ID of the discoverer. |
| `SourceArn` | string | body |  | The ARN of the event bus. |
| `State` | [DiscovererState](shapes-1.md#discovererstate) | body |  | The state of the discoverer. |
| `CrossAccount` | boolean | body |  | The Status if the discoverer will discover schemas from events sent from another account. |
| `Tags` | map<string, string> | body |  | Tags associated with the resource. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DescribeRegistry`

- Describes the registry.
- HTTP: `GET /v1/registries/name/{RegistryName}` (success 200)
- CLI: `aws schemas describe-registry`
- boto3: `describe_registry` (client `schemas`)
- IAM actions: `schemas:DescribeRegistry`

Request (`DescribeRegistryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RegistryName` | string | uri | yes |  | The name of the registry. |

Response (`DescribeRegistryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | body |  | The description of the registry. |
| `RegistryArn` | string | body |  | The ARN of the registry. |
| `RegistryName` | string | body |  | The name of the registry. |
| `Tags` | map<string, string> | body |  | Tags associated with the registry. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DescribeSchema`

- Retrieve the schema definition.
- HTTP: `GET /v1/registries/name/{RegistryName}/schemas/name/{SchemaName}` (success 200)
- CLI: `aws schemas describe-schema`
- boto3: `describe_schema` (client `schemas`)
- IAM actions: `schemas:DescribeSchema`

Request (`DescribeSchemaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RegistryName` | string | uri | yes |  | The name of the registry. |
| `SchemaName` | string | uri | yes |  | The name of the schema. |
| `SchemaVersion` | string | query `schemaVersion` | no |  | Specifying this limits the results to only this schema version. |

Response (`DescribeSchemaResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Content` | string | body |  | The source of the schema definition. |
| `Description` | string | body |  | The description of the schema. |
| `LastModified` | timestamp | body |  | The date and time that schema was modified. |
| `SchemaArn` | string | body |  | The ARN of the schema. |
| `SchemaName` | string | body |  | The name of the schema. |
| `SchemaVersion` | string | body |  | The version number of the schema |
| `Tags` | map<string, string> | body |  | Tags associated with the resource. |
| `Type` | string | body |  | The type of the schema. |
| `VersionCreatedDate` | timestamp | body |  | The date the schema version was created. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ExportSchema`

- (no description in the model)
- HTTP: `GET /v1/registries/name/{RegistryName}/schemas/name/{SchemaName}/export` (success 200)
- CLI: `aws schemas export-schema`
- boto3: `export_schema` (client `schemas`)
- IAM actions: `schemas:ExportSchema`

Request (`ExportSchemaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RegistryName` | string | uri | yes |  | The name of the registry. |
| `SchemaName` | string | uri | yes |  | The name of the schema. |
| `SchemaVersion` | string | query `schemaVersion` | no |  | Specifying this limits the results to only this schema version. |
| `Type` | string | query `type` | yes |  |  |

Response (`ExportSchemaResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Content` | string | body |  |  |
| `SchemaArn` | string | body |  |  |
| `SchemaName` | string | body |  |  |
| `SchemaVersion` | string | body |  |  |
| `Type` | string | body |  |  |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetCodeBindingSource`

- Get the code binding source URI.
- HTTP: `GET /v1/registries/name/{RegistryName}/schemas/name/{SchemaName}/language/{Language}/source` (success 200)
- CLI: `aws schemas get-code-binding-source`
- boto3: `get_code_binding_source` (client `schemas`)
- IAM actions: `schemas:GetCodeBindingSource`

Request (`GetCodeBindingSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Language` | string | uri | yes |  | The language of the code binding. |
| `RegistryName` | string | uri | yes |  | The name of the registry. |
| `SchemaName` | string | uri | yes |  | The name of the schema. |
| `SchemaVersion` | string | query `schemaVersion` | no |  | Specifying this limits the results to only this schema version. |

Response (`GetCodeBindingSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Body` | blob | payload |  |  |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetDiscoveredSchema`

- Get the discovered schema that was generated based on sampled events.
- HTTP: `POST /v1/discover` (success 200)
- CLI: `aws schemas get-discovered-schema`
- boto3: `get_discovered_schema` (client `schemas`)
- IAM actions: `schemas:GetDiscoveredSchema`

Request (`GetDiscoveredSchemaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Events` | list<string> | body | yes | length 1..10 | An array of strings where each string is a JSON event. These are the events that were used to generate the schema. The array includes a single type of event and has a maximum size of 10 events. |
| `Type` | [Type](shapes-1.md#type) | body | yes |  | The type of event. |

Response (`GetDiscoveredSchemaResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Content` | string | body |  | The source of the schema definition. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetResourcePolicy`

- Retrieves the resource-based policy attached to a given registry.
- HTTP: `GET /v1/policy` (success 200)
- CLI: `aws schemas get-resource-policy`
- boto3: `get_resource_policy` (client `schemas`)
- IAM actions: `schemas:GetResourcePolicy`

Request (`GetResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RegistryName` | string | query `registryName` | no |  | The name of the registry. |

Response (`GetResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Policy` | string | body |  | The resource-based policy. |
| `RevisionId` | string | body |  | The revision ID. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ListDiscoverers`

- List the discoverers.
- HTTP: `GET /v1/discoverers` (success 200)
- CLI: `aws schemas list-discoverers`
- boto3: `list_discoverers` (client `schemas`)
- IAM actions: `schemas:ListDiscoverers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Discoverers`, pageSize `Limit`

Request (`ListDiscoverersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DiscovererIdPrefix` | string | query `discovererIdPrefix` | no |  | Specifying this limits the results to only those discoverer IDs that start with the specified prefix. |
| `Limit` | integer | query `limit` | no |  |  |
| `NextToken` | string | query `nextToken` | no |  | The token that specifies the next page of results to return. To request the first page, leave NextToken empty. The token will expire in 24 hours, and cannot be shared with other accounts. |
| `SourceArnPrefix` | string | query `sourceArnPrefix` | no |  | Specifying this limits the results to only those ARNs that start with the specified prefix. |

Response (`ListDiscoverersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Discoverers` | list<[DiscovererSummary](shapes-1.md#discoverersummary)> | body |  | An array of DiscovererSummary information. |
| `NextToken` | string | body |  | The token that specifies the next page of results to return. To request the first page, leave NextToken empty. The token will expire in 24 hours, and cannot be shared with other accounts. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ListRegistries`

- List the registries.
- HTTP: `GET /v1/registries` (success 200)
- CLI: `aws schemas list-registries`
- boto3: `list_registries` (client `schemas`)
- IAM actions: `schemas:ListRegistries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Registries`, pageSize `Limit`

Request (`ListRegistriesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Limit` | integer | query `limit` | no |  |  |
| `NextToken` | string | query `nextToken` | no |  | The token that specifies the next page of results to return. To request the first page, leave NextToken empty. The token will expire in 24 hours, and cannot be shared with other accounts. |
| `RegistryNamePrefix` | string | query `registryNamePrefix` | no |  | Specifying this limits the results to only those registry names that start with the specified prefix. |
| `Scope` | string | query `scope` | no |  | Can be set to Local or AWS to limit responses to your custom registries, or the ones provided by AWS. |

Response (`ListRegistriesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The token that specifies the next page of results to return. To request the first page, leave NextToken empty. The token will expire in 24 hours, and cannot be shared with other accounts. |
| `Registries` | list<[RegistrySummary](shapes-1.md#registrysummary)> | body |  | An array of registry summaries. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ListSchemaVersions`

- Provides a list of the schema versions and related information.
- HTTP: `GET /v1/registries/name/{RegistryName}/schemas/name/{SchemaName}/versions` (success 200)
- CLI: `aws schemas list-schema-versions`
- boto3: `list_schema_versions` (client `schemas`)
- IAM actions: `schemas:ListSchemaVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SchemaVersions`, pageSize `Limit`

Request (`ListSchemaVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Limit` | integer | query `limit` | no |  |  |
| `NextToken` | string | query `nextToken` | no |  | The token that specifies the next page of results to return. To request the first page, leave NextToken empty. The token will expire in 24 hours, and cannot be shared with other accounts. |
| `RegistryName` | string | uri | yes |  | The name of the registry. |
| `SchemaName` | string | uri | yes |  | The name of the schema. |

Response (`ListSchemaVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The token that specifies the next page of results to return. To request the first page, leave NextToken empty. The token will expire in 24 hours, and cannot be shared with other accounts. |
| `SchemaVersions` | list<[SchemaVersionSummary](shapes-1.md#schemaversionsummary)> | body |  | An array of schema version summaries. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ListSchemas`

- List the schemas.
- HTTP: `GET /v1/registries/name/{RegistryName}/schemas` (success 200)
- CLI: `aws schemas list-schemas`
- boto3: `list_schemas` (client `schemas`)
- IAM actions: `schemas:ListSchemas`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Schemas`, pageSize `Limit`

Request (`ListSchemasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Limit` | integer | query `limit` | no |  |  |
| `NextToken` | string | query `nextToken` | no |  | The token that specifies the next page of results to return. To request the first page, leave NextToken empty. The token will expire in 24 hours, and cannot be shared with other accounts. |
| `RegistryName` | string | uri | yes |  | The name of the registry. |
| `SchemaNamePrefix` | string | query `schemaNamePrefix` | no |  | Specifying this limits the results to only those schema names that start with the specified prefix. |

Response (`ListSchemasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The token that specifies the next page of results to return. To request the first page, leave NextToken empty. The token will expire in 24 hours, and cannot be shared with other accounts. |
| `Schemas` | list<[SchemaSummary](shapes-1.md#schemasummary)> | body |  | An array of schema summaries. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ListTagsForResource`

- Get tags for resource.
- HTTP: `GET /tags/{ResourceArn}` (success 200)
- CLI: `aws schemas list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `schemas`)
- IAM actions: `schemas:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The ARN of the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body |  |  |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `PutCodeBinding`

- Put code binding URI
- HTTP: `POST /v1/registries/name/{RegistryName}/schemas/name/{SchemaName}/language/{Language}` (success 202)
- CLI: `aws schemas put-code-binding`
- boto3: `put_code_binding` (client `schemas`)
- IAM actions: `schemas:PutCodeBinding`

Request (`PutCodeBindingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Language` | string | uri | yes |  | The language of the code binding. |
| `RegistryName` | string | uri | yes |  | The name of the registry. |
| `SchemaName` | string | uri | yes |  | The name of the schema. |
| `SchemaVersion` | string | query `schemaVersion` | no |  | Specifying this limits the results to only this schema version. |

Response (`PutCodeBindingResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CreationDate` | timestamp | body |  | The time and date that the code binding was created. |
| `LastModified` | timestamp | body |  | The date and time that code bindings were modified. |
| `SchemaVersion` | string | body |  | The version number of the schema. |
| `Status` | [CodeGenerationStatus](shapes-1.md#codegenerationstatus) | body |  | The current status of code binding generation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`GoneException`](shapes-1.md#goneexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `PutResourcePolicy`

- The name of the policy.
- HTTP: `PUT /v1/policy` (success 200)
- CLI: `aws schemas put-resource-policy`
- boto3: `put_resource_policy` (client `schemas`)
- IAM actions: `schemas:PutResourcePolicy`

Request (`PutResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Policy` | string | body | yes |  | The resource-based policy. |
| `RegistryName` | string | query `registryName` | no |  | The name of the registry. |
| `RevisionId` | string | body | no |  | The revision ID of the policy. |

Response (`PutResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Policy` | string | body |  | The resource-based policy. |
| `RevisionId` | string | body |  | The revision ID of the policy. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`PreconditionFailedException`](shapes-1.md#preconditionfailedexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `SearchSchemas`

- Search the schemas
- HTTP: `GET /v1/registries/name/{RegistryName}/schemas/search` (success 200)
- CLI: `aws schemas search-schemas`
- boto3: `search_schemas` (client `schemas`)
- IAM actions: `schemas:SearchSchemas`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Schemas`, pageSize `Limit`

Request (`SearchSchemasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Keywords` | string | query `keywords` | yes |  | Specifying this limits the results to only schemas that include the provided keywords. |
| `Limit` | integer | query `limit` | no |  |  |
| `NextToken` | string | query `nextToken` | no |  | The token that specifies the next page of results to return. To request the first page, leave NextToken empty. The token will expire in 24 hours, and cannot be shared with other accounts. |
| `RegistryName` | string | uri | yes |  | The name of the registry. |

Response (`SearchSchemasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The token that specifies the next page of results to return. To request the first page, leave NextToken empty. The token will expire in 24 hours, and cannot be shared with other accounts. |
| `Schemas` | list<[SearchSchemaSummary](shapes-1.md#searchschemasummary)> | body |  | An array of SearchSchemaSummary information. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `StartDiscoverer`

- Starts the discoverer
- HTTP: `POST /v1/discoverers/id/{DiscovererId}/start` (success 200)
- CLI: `aws schemas start-discoverer`
- boto3: `start_discoverer` (client `schemas`)
- IAM actions: `schemas:StartDiscoverer`

Request (`StartDiscovererRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DiscovererId` | string | uri | yes |  | The ID of the discoverer. |

Response (`StartDiscovererResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DiscovererId` | string | body |  | The ID of the discoverer. |
| `State` | [DiscovererState](shapes-1.md#discovererstate) | body |  | The state of the discoverer. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `StopDiscoverer`

- Stops the discoverer
- HTTP: `POST /v1/discoverers/id/{DiscovererId}/stop` (success 200)
- CLI: `aws schemas stop-discoverer`
- boto3: `stop_discoverer` (client `schemas`)
- IAM actions: `schemas:StopDiscoverer`

Request (`StopDiscovererRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DiscovererId` | string | uri | yes |  | The ID of the discoverer. |

Response (`StopDiscovererResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DiscovererId` | string | body |  | The ID of the discoverer. |
| `State` | [DiscovererState](shapes-1.md#discovererstate) | body |  | The state of the discoverer. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `TagResource`

- Add tags to a resource.
- HTTP: `POST /tags/{ResourceArn}` (success 204)
- CLI: `aws schemas tag-resource`
- boto3: `tag_resource` (client `schemas`)
- IAM actions: `schemas:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The ARN of the resource. |
| `Tags` | map<string, string> | body | yes |  | Tags associated with the resource. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `UntagResource`

- Removes tags from a resource.
- HTTP: `DELETE /tags/{ResourceArn}` (success 204)
- CLI: `aws schemas untag-resource`
- boto3: `untag_resource` (client `schemas`)
- IAM actions: `schemas:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The ARN of the resource. |
| `TagKeys` | list<string> | query `tagKeys` | yes |  | Keys of key-value pairs. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `UpdateDiscoverer`

- Updates the discoverer
- HTTP: `PUT /v1/discoverers/id/{DiscovererId}` (success 200)
- CLI: `aws schemas update-discoverer`
- boto3: `update_discoverer` (client `schemas`)
- IAM actions: `schemas:UpdateDiscoverer`

Request (`UpdateDiscovererRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Description` | string | body | no | length 0..256 | The description of the discoverer to update. |
| `DiscovererId` | string | uri | yes |  | The ID of the discoverer. |
| `CrossAccount` | boolean | body | no |  | Support discovery of schemas in events sent to the bus from another account. (default: true) |

Response (`UpdateDiscovererResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | body |  | The description of the discoverer. |
| `DiscovererArn` | string | body |  | The ARN of the discoverer. |
| `DiscovererId` | string | body |  | The ID of the discoverer. |
| `SourceArn` | string | body |  | The ARN of the event bus. |
| `State` | [DiscovererState](shapes-1.md#discovererstate) | body |  | The state of the discoverer. |
| `CrossAccount` | boolean | body |  | The Status if the discoverer will discover schemas from events sent from another account. |
| `Tags` | map<string, string> | body |  | Tags associated with the resource. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateRegistry`

- Updates a registry.
- HTTP: `PUT /v1/registries/name/{RegistryName}` (success 200)
- CLI: `aws schemas update-registry`
- boto3: `update_registry` (client `schemas`)
- IAM actions: `schemas:UpdateRegistry`

Request (`UpdateRegistryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Description` | string | body | no | length 0..256 | The description of the registry to update. |
| `RegistryName` | string | uri | yes |  | The name of the registry. |

Response (`UpdateRegistryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | body |  | The description of the registry. |
| `RegistryArn` | string | body |  | The ARN of the registry. |
| `RegistryName` | string | body |  | The name of the registry. |
| `Tags` | map<string, string> | body |  | Tags associated with the registry. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateSchema`

- Updates the schema definition<br>Note:<br>Inactive schemas will be deleted after two years.
- HTTP: `PUT /v1/registries/name/{RegistryName}/schemas/name/{SchemaName}` (success 200)
- CLI: `aws schemas update-schema`
- boto3: `update_schema` (client `schemas`)
- IAM actions: `schemas:UpdateSchema`

Request (`UpdateSchemaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClientTokenId` | string | body | no | length 0..36 | The ID of the client token. |
| `Content` | string | body | no | length 1..100000 | The source of the schema definition. |
| `Description` | string | body | no | length 0..256 | The description of the schema. |
| `RegistryName` | string | uri | yes |  | The name of the registry. |
| `SchemaName` | string | uri | yes |  | The name of the schema. |
| `Type` | [Type](shapes-1.md#type) | body | no |  | The schema type for the events schema. |

Response (`UpdateSchemaResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | body |  | The description of the schema. |
| `LastModified` | timestamp | body |  | The date and time that schema was modified. |
| `SchemaArn` | string | body |  | The ARN of the schema. |
| `SchemaName` | string | body |  | The name of the schema. |
| `SchemaVersion` | string | body |  | The version number of the schema |
| `Tags` | map<string, string> | body |  |  |
| `Type` | string | body |  | The type of the schema. |
| `VersionCreatedDate` | timestamp | body |  | The date the schema version was created. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/schemas/service/2019-12-02/schemas-2019-12-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_schemas.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/schemas/2019-12-02/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/schemas/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
