---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/clouddirectory/service/2017-01-11/clouddirectory-2017-01-11.json
---

# Amazon CloudDirectory data types (clouddirectory) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `clouddirectory`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/clouddirectory/service/2017-01-11/clouddirectory-2017-01-11.json#L11909-L11921 (shape `ValidationException`, lines 11909-11921 of the model file, verbatim):

```json
    "com.amazonaws.clouddirectory#ValidationException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.clouddirectory#ExceptionMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Indicates that your request is malformed in some manner. See the exception\n      message.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 400
      }
    },
```

## Options / Props

### BatchWriteOperation

- Kind: structure
- Represents the output of a `BatchWrite` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreateObject` | [BatchCreateObject](shapes-1.md#batchcreateobject) | no |  | Creates an object. |
| `AttachObject` | [BatchAttachObject](shapes-1.md#batchattachobject) | no |  | Attaches an object to a Directory. |
| `DetachObject` | [BatchDetachObject](shapes-1.md#batchdetachobject) | no |  | Detaches an object from a Directory. |
| `UpdateObjectAttributes` | [BatchUpdateObjectAttributes](shapes-1.md#batchupdateobjectattributes) | no |  | Updates a given object's attributes. |
| `DeleteObject` | [BatchDeleteObject](shapes-1.md#batchdeleteobject) | no |  | Deletes an object in a Directory. |
| `AddFacetToObject` | [BatchAddFacetToObject](shapes-1.md#batchaddfacettoobject) | no |  | A batch operation that adds a facet to an object. |
| `RemoveFacetFromObject` | [BatchRemoveFacetFromObject](shapes-1.md#batchremovefacetfromobject) | no |  | A batch operation that removes a facet from an object. |
| `AttachPolicy` | [BatchAttachPolicy](shapes-1.md#batchattachpolicy) | no |  | Attaches a policy object to a regular object. An object can have a limited number of attached policies. |
| `DetachPolicy` | [BatchDetachPolicy](shapes-1.md#batchdetachpolicy) | no |  | Detaches a policy from a Directory. |
| `CreateIndex` | [BatchCreateIndex](shapes-1.md#batchcreateindex) | no |  | Creates an index object. See [Indexing and search](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/indexing_search.htm) for more information. |
| `AttachToIndex` | [BatchAttachToIndex](shapes-1.md#batchattachtoindex) | no |  | Attaches the specified object to the specified index. |
| `DetachFromIndex` | [BatchDetachFromIndex](shapes-1.md#batchdetachfromindex) | no |  | Detaches the specified object from the specified index. |
| `AttachTypedLink` | [BatchAttachTypedLink](shapes-1.md#batchattachtypedlink) | no |  | Attaches a typed link to a specified source and target object. For more information, see [Typed Links](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_links.html#directory_objects_links_typedlink). |
| `DetachTypedLink` | [BatchDetachTypedLink](shapes-1.md#batchdetachtypedlink) | no |  | Detaches a typed link from a specified source and target object. For more information, see [Typed Links](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_links.html#directory_objects_links_typedlink). |
| `UpdateLinkAttributes` | [BatchUpdateLinkAttributes](shapes-1.md#batchupdatelinkattributes) | no |  | Updates a given object's attributes. |

### TypedLinkFacetAttributeUpdate

- Kind: structure
- A typed link facet attribute update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [TypedLinkAttributeDefinition](shapes-1.md#typedlinkattributedefinition) | yes |  | The attribute to update. |
| `Action` | [UpdateActionType](shapes-1.md#updateactiontype) | yes |  | The action to perform when updating the attribute. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- Indicates that your request is malformed in some manner. See the exception message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Availability: the model description of the service `AmazonCloudDirectory_20170111` says "Amazon Cloud Directory is no longer open to new customers and will reach end of support on July 24, 2027. For alternatives to Amazon Cloud Directory, explore [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) and [Amazon Neptune](https://aws.amazon.com/neptune/). If you need help choosing the right alternative for your use case, or for any other questions, contact [AWS Support](https://aws.amazon.com/support/).".
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/clouddirectory/service/2017-01-11/clouddirectory-2017-01-11.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
