---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/service-catalog-appregistry/service/2020-06-24/service-catalog-appregistry-2020-06-24.json
---

# AWS Service Catalog App Registry data types (service-catalog-appregistry)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `service-catalog-appregistry`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/service-catalog-appregistry/service/2020-06-24/service-catalog-appregistry-2020-06-24.json#L1906-L1918 (shape `ConflictException`, lines 1906-1918 of the model file, verbatim):

```json
    "com.amazonaws.servicecatalogappregistry#ConflictException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.servicecatalogappregistry#String"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>There was a conflict when processing the request (for example, a resource with the given\n      name already exists within the account).</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 409
      }
    },
```

## Options / Props

### AppRegistryConfiguration

- Kind: structure
- Includes all of the AppRegistry settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tagQueryConfiguration` | [TagQueryConfiguration](shapes-1.md#tagqueryconfiguration) | no |  | Includes the definition of a `tagQuery`. |

### Application

- Kind: structure
- Represents a Amazon Web Services Service Catalog AppRegistry application that is the top-level node in a hierarchy of related cloud resource abstractions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 26..26; pattern `^[a-z0-9]+$` | The identifier of the application. |
| `arn` | string | no | pattern `^arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/applications/[a-z0-9]+$` | The Amazon resource name (ARN) that specifies the application across services. |
| `name` | string | no | length 1..256; pattern `^[-.\w]+$` | The name of the application. The name must be unique in the region in which you are creating the application. |
| `description` | string | no | length 0..1024 | The description of the application. |
| `creationTime` | timestamp | no |  | The ISO-8601 formatted timestamp of the moment when the application was created. |
| `lastUpdateTime` | timestamp | no |  | The ISO-8601 formatted timestamp of the moment when the application was last updated. |
| `tags` | map<string, string> | no | length 0..50 | Key-value pairs you can use to associate with the application. |
| `applicationTag` | map<string, string> | no |  | A key-value pair that identifies an associated resource. |

### ApplicationSummary

- Kind: structure
- Summary of a Amazon Web Services Service Catalog AppRegistry application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 26..26; pattern `^[a-z0-9]+$` | The identifier of the application. |
| `arn` | string | no | pattern `^arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/applications/[a-z0-9]+$` | The Amazon resource name (ARN) that specifies the application across services. |
| `name` | string | no | length 1..256; pattern `^[-.\w]+$` | The name of the application. The name must be unique in the region in which you are creating the application. |
| `description` | string | no | length 0..1024 | The description of the application. |
| `creationTime` | timestamp | no |  | The ISO-8601 formatted timestamp of the moment when the application was created. |
| `lastUpdateTime` | timestamp | no |  | The ISO-8601 formatted timestamp of the moment when the application was last updated. |

### ApplicationTagResult

- Kind: structure
- The result of the application tag that's applied to a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationTagStatus` | [ApplicationTagStatus](shapes-1.md#applicationtagstatus) | no |  | The application tag is in the process of being applied to a resource, was successfully applied to a resource, or failed to apply to a resource. |
| `errorMessage` | string | no |  | The message returned if the call fails. |
| `resources` | list<[ResourcesListItem](shapes-1.md#resourceslistitem)> | no |  | The resources associated with an application |
| `nextToken` | string | no | length 1..2024; pattern `^[A-Za-z0-9+/=]+$` | A unique pagination token for each page of results. Make the call again with the returned token to retrieve the next page of results. |

### ApplicationTagStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `SUCCESS` |  |
| `FAILURE` |  |

### AssociationOption

- Kind: enum

| Value | Description |
|---|---|
| `APPLY_APPLICATION_TAG` |  |
| `SKIP_APPLICATION_TAG` |  |

### AttributeGroup

- Kind: structure
- Represents a Amazon Web Services Service Catalog AppRegistry attribute group that is rich metadata which describes an application and its components.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..256; pattern `^[-.\w]+$` | The globally unique attribute group identifier of the attribute group. |
| `arn` | string | no | pattern `^arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/attribute-groups/[-.\w]+$` | The Amazon resource name (ARN) that specifies the attribute group across services. |
| `name` | string | no | length 1..256; pattern `^[-.\w]+$` | The name of the attribute group. |
| `description` | string | no | length 0..1024 | The description of the attribute group that the user provides. |
| `creationTime` | timestamp | no |  | The ISO-8601 formatted timestamp of the moment the attribute group was created. |
| `lastUpdateTime` | timestamp | no |  | The ISO-8601 formatted timestamp of the moment the attribute group was last updated. This time is the same as the creationTime for a newly created attribute group. |
| `tags` | map<string, string> | no | length 0..50 | Key-value pairs you can use to associate with the attribute group. |

### AttributeGroupDetails

- Kind: structure
- The details related to a specific AttributeGroup.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..256; pattern `^[-.\w]+$` | The unique identifier of the attribute group. |
| `arn` | string | no | pattern `^arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/attribute-groups/[-.\w]+$` | The Amazon resource name (ARN) that specifies the attribute group. |
| `name` | string | no | length 1..256; pattern `^[-.\w]+$` | Important:<br>This field is no longer supported. We recommend you don't use the field when using `ListAttributeGroupsForApplication`.<br>The name of the attribute group. |
| `createdBy` | string | no | length 1..128; pattern `^(?!-)([a-z0-9-]+\.)+(aws\.internal\|amazonaws\.com(\.cn)?)$` | The service principal that created the attribute group. |

### AttributeGroupSummary

- Kind: structure
- Summary of a Amazon Web Services Service Catalog AppRegistry attribute group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..256; pattern `^[-.\w]+$` | The globally unique attribute group identifier of the attribute group. |
| `arn` | string | no | pattern `^arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/attribute-groups/[-.\w]+$` | The Amazon resource name (ARN) that specifies the attribute group across services. |
| `name` | string | no | length 1..256; pattern `^[-.\w]+$` | The name of the attribute group. |
| `description` | string | no | length 0..1024 | The description of the attribute group that the user provides. |
| `creationTime` | timestamp | no |  | The ISO-8601 formatted timestamp of the moment the attribute group was created. |
| `lastUpdateTime` | timestamp | no |  | The ISO-8601 formatted timestamp of the moment the attribute group was last updated. This time is the same as the creationTime for a newly created attribute group. |
| `createdBy` | string | no | length 1..128; pattern `^(?!-)([a-z0-9-]+\.)+(aws\.internal\|amazonaws\.com(\.cn)?)$` | The service principal that created the attribute group. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- There was a conflict when processing the request (for example, a resource with the given name already exists within the account).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Integrations

- Kind: structure
- The information about the service integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceGroup` | [ResourceGroup](shapes-1.md#resourcegroup) | no |  | The information about the resource group integration. |
| `applicationTagResourceGroup` | [ResourceGroup](shapes-1.md#resourcegroup) | no |  |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The service is experiencing internal problems.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Resource

- Kind: structure
- The information about the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..256; pattern `^\S+$` | The name of the resource. |
| `arn` | string | no | length 1..1600; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:([a-z]{2}(-gov)?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The Amazon resource name (ARN) of the resource. |
| `associationTime` | timestamp | no |  | The time the resource was associated with the application. |
| `integrations` | [ResourceIntegrations](shapes-1.md#resourceintegrations) | no |  | The service integration information about the resource. |

### ResourceDetails

- Kind: structure
- The details related to the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tagValue` | string | no | length 0..256; pattern `^[\p{L}\p{Z}\p{N}_.:/=+\-@]*$` | The value of the tag. |

### ResourceGroup

- Kind: structure
- The information about the resource group integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `state` | [ResourceGroupState](shapes-1.md#resourcegroupstate) | no |  | The state of the propagation process for the resource group. The states includes:<br>`CREATING`if the resource group is in the process of being created.<br>`CREATE_COMPLETE` if the resource group was created successfully.<br>`CREATE_FAILED` if the resource group failed to be created.<br>`UPDATING` if the resource group is in the process of being updated.<br>`UPDATE_COMPLETE` if the resource group updated successfully.<br>`UPDATE_FAILED` if the resource group could not update successfully. |
| `arn` | string | no | length 1..1600; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:([a-z]{2}(-gov)?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The Amazon resource name (ARN) of the resource group. |
| `errorMessage` | string | no |  | The error message that generates when the propagation process for the resource group fails. |

### ResourceGroupState

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATE_COMPLETE` |  |
| `CREATE_FAILED` |  |
| `UPDATING` |  |
| `UPDATE_COMPLETE` |  |
| `UPDATE_FAILED` |  |

### ResourceInfo

- Kind: structure
- The information about the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..256; pattern `^\S+$` | The name of the resource. |
| `arn` | string | no | length 1..1600; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:([a-z]{2}(-gov)?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The Amazon resource name (ARN) that specifies the resource across services. |
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) | no |  | Provides information about the Service Catalog App Registry resource type. |
| `resourceDetails` | [ResourceDetails](shapes-1.md#resourcedetails) | no |  | The details related to the resource. |
| `options` | list<[AssociationOption](shapes-1.md#associationoption)> | no |  | Determines whether an application tag is applied or skipped. |

### ResourceIntegrations

- Kind: structure
- The service integration information about the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceGroup` | [ResourceGroup](shapes-1.md#resourcegroup) | no |  | The information about the integration of Resource Groups. |

### ResourceItemStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCESS` |  |
| `FAILED` |  |
| `IN_PROGRESS` |  |
| `SKIPPED` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `CFN_STACK` |  |
| `RESOURCE_TAG_VALUE` |  |

### ResourcesListItem

- Kind: structure
- The resource in a list of resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | no | length 1..1600; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:([a-z]{2}(-gov)?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The Amazon resource name (ARN) of the resource. |
| `errorMessage` | string | no | length 1..1024 | The message returned if the call fails. |
| `status` | string | no |  | The status of the list item. |
| `resourceType` | string | no | pattern `^AWS::[a-zA-Z0-9]+::\w+$` | Provides information about the AppRegistry resource type. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The maximum number of resources per account has been reached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SyncAction

- Kind: enum

| Value | Description |
|---|---|
| `START_SYNC` |  |
| `NO_ACTION` |  |

### TagQueryConfiguration

- Kind: structure
- The definition of `tagQuery`. Specifies which resources are associated with an application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tagKey` | string | no | length 0..128; pattern `^(?!\s+$)[\p{L}\p{Z}\p{N}_.:/=+\-@]*$` | Condition in the IAM policy that associates resources to an application. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The maximum number of API requests has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message associated with the Throttling exception. |
| `serviceCode` | string | no |  | The originating service code. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request has invalid or missing parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/service-catalog-appregistry/service/2020-06-24/service-catalog-appregistry-2020-06-24.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `AttributeGroupDetails`: the model description of `name` says "This field is no longer supported. We recommend you don't use the field when using ListAttributeGroupsForApplication.".

## Related

- [README](README.md)
