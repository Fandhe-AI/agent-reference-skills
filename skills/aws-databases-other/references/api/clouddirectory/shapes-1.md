---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/clouddirectory/service/2017-01-11/clouddirectory-2017-01-11.json
---

# Amazon CloudDirectory data types (clouddirectory) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `clouddirectory`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/clouddirectory/service/2017-01-11/clouddirectory-2017-01-11.json#L2064-L2070 (shape `BatchAddFacetToObjectResponse`, lines 2064-2070 of the model file, verbatim):

```json
    "com.amazonaws.clouddirectory#BatchAddFacetToObjectResponse": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>The result of a batch add facet to object operation.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- Access denied or directory not found. Either you don't have permissions for this directory or the directory does not exist. Try calling ListDirectories and check your permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AttributeKey

- Kind: structure
- A unique identifier for an attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaArn` | string | yes |  | The Amazon Resource Name (ARN) of the schema that contains the facet and attribute. |
| `FacetName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9._-]*$` | The name of the facet that the attribute exists within. |
| `Name` | string | yes | length 1..230; pattern `^[a-zA-Z0-9._:-]*$` | The name of the attribute. |

### AttributeKeyAndValue

- Kind: structure
- The combination of an attribute key and an attribute value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | [AttributeKey](shapes-1.md#attributekey) | yes |  | The key of the attribute. |
| `Value` | [TypedAttributeValue](shapes-1.md#typedattributevalue) | yes |  | The value of the attribute. |

### AttributeNameAndValue

- Kind: structure
- Identifies the attribute name and value for a typed link.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | yes | length 1..230; pattern `^[a-zA-Z0-9._:-]*$` | The attribute name of the typed link. |
| `Value` | [TypedAttributeValue](shapes-1.md#typedattributevalue) | yes |  | The value for the typed link. |

### BatchAddFacetToObject

- Kind: structure
- Represents the output of a batch add facet to object operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaFacet` | [SchemaFacet](shapes-1.md#schemafacet) | yes |  | Represents the facet being added to the object. |
| `ObjectAttributeList` | list<[AttributeKeyAndValue](shapes-1.md#attributekeyandvalue)> | yes |  | The attributes to set on the object. |
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | A reference to the object being mutated. |

### BatchAddFacetToObjectResponse

- Kind: structure
- The result of a batch add facet to object operation.

(no members)

### BatchAttachObject

- Kind: structure
- Represents the output of an AttachObject operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParentReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | The parent object reference. |
| `ChildReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | The child object reference that is to be attached to the object. |
| `LinkName` | string | yes | length 1..64; pattern `^[^\/\[\]\(\):\{\}#@!?\s\\;]+$` | The name of the link. |

### BatchAttachObjectResponse

- Kind: structure
- Represents the output batch AttachObject response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attachedObjectIdentifier` | string | no |  | The `ObjectIdentifier` of the object that has been attached. |

### BatchAttachPolicy

- Kind: structure
- Attaches a policy object to a regular object inside a BatchRead operation. For more information, see AttachPolicy and BatchReadRequest$Operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | The reference that is associated with the policy object. |
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | The reference that identifies the object to which the policy will be attached. |

### BatchAttachPolicyResponse

- Kind: structure
- Represents the output of an AttachPolicy response operation.

(no members)

### BatchAttachToIndex

- Kind: structure
- Attaches the specified object to the specified index inside a BatchRead operation. For more information, see AttachToIndex and BatchReadRequest$Operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | A reference to the index that you are attaching the object to. |
| `TargetReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | A reference to the object that you are attaching to the index. |

### BatchAttachToIndexResponse

- Kind: structure
- Represents the output of a AttachToIndex response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttachedObjectIdentifier` | string | no |  | The `ObjectIdentifier` of the object that was attached to the index. |

### BatchAttachTypedLink

- Kind: structure
- Attaches a typed link to a specified source and target object inside a BatchRead operation. For more information, see AttachTypedLink and BatchReadRequest$Operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceObjectReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | Identifies the source object that the typed link will attach to. |
| `TargetObjectReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | Identifies the target object that the typed link will attach to. |
| `TypedLinkFacet` | [TypedLinkSchemaAndFacetName](shapes-1.md#typedlinkschemaandfacetname) | yes |  | Identifies the typed link facet that is associated with the typed link. |
| `Attributes` | list<[AttributeNameAndValue](shapes-1.md#attributenameandvalue)> | yes |  | A set of attributes that are associated with the typed link. |

### BatchAttachTypedLinkResponse

- Kind: structure
- Represents the output of a AttachTypedLink response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypedLinkSpecifier` | [TypedLinkSpecifier](shapes-1.md#typedlinkspecifier) | no |  | Returns a typed link specifier as output. |

### BatchCreateIndex

- Kind: structure
- Creates an index object inside of a BatchRead operation. For more information, see CreateIndex and BatchReadRequest$Operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrderedIndexedAttributeList` | list<[AttributeKey](shapes-1.md#attributekey)> | yes |  | Specifies the attributes that should be indexed on. Currently only a single attribute is supported. |
| `IsUnique` | boolean | yes | model default `false` | Indicates whether the attribute that is being indexed has unique values or not. |
| `ParentReference` | [ObjectReference](shapes-1.md#objectreference) | no |  | A reference to the parent object that contains the index object. |
| `LinkName` | string | no | length 1..64; pattern `^[^\/\[\]\(\):\{\}#@!?\s\\;]+$` | The name of the link between the parent object and the index object. |
| `BatchReferenceName` | string | no |  | The batch reference name. See [Transaction Support](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/transaction_support.html) for more information. |

### BatchCreateIndexResponse

- Kind: structure
- Represents the output of a CreateIndex response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectIdentifier` | string | no |  | The `ObjectIdentifier` of the index created by this operation. |

### BatchCreateObject

- Kind: structure
- Represents the output of a CreateObject operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaFacet` | list<[SchemaFacet](shapes-1.md#schemafacet)> | yes |  | A list of `FacetArns` that will be associated with the object. For more information, see arns. |
| `ObjectAttributeList` | list<[AttributeKeyAndValue](shapes-1.md#attributekeyandvalue)> | yes |  | An attribute map, which contains an attribute ARN as the key and attribute value as the map value. |
| `ParentReference` | [ObjectReference](shapes-1.md#objectreference) | no |  | If specified, the parent reference to which this object will be attached. |
| `LinkName` | string | no | length 1..64; pattern `^[^\/\[\]\(\):\{\}#@!?\s\\;]+$` | The name of the link. |
| `BatchReferenceName` | string | no |  | The batch reference name. See [Transaction Support](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/transaction_support.html) for more information. |

### BatchCreateObjectResponse

- Kind: structure
- Represents the output of a CreateObject response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectIdentifier` | string | no |  | The ID that is associated with the object. |

### BatchDeleteObject

- Kind: structure
- Represents the output of a DeleteObject operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | The reference that identifies the object. |

### BatchDeleteObjectResponse

- Kind: structure
- Represents the output of a DeleteObject response operation.

(no members)

### BatchDetachFromIndex

- Kind: structure
- Detaches the specified object from the specified index inside a BatchRead operation. For more information, see DetachFromIndex and BatchReadRequest$Operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | A reference to the index object. |
| `TargetReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | A reference to the object being detached from the index. |

### BatchDetachFromIndexResponse

- Kind: structure
- Represents the output of a DetachFromIndex response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DetachedObjectIdentifier` | string | no |  | The `ObjectIdentifier` of the object that was detached from the index. |

### BatchDetachObject

- Kind: structure
- Represents the output of a DetachObject operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParentReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | Parent reference from which the object with the specified link name is detached. |
| `LinkName` | string | yes | length 1..64; pattern `^[^\/\[\]\(\):\{\}#@!?\s\\;]+$` | The name of the link. |
| `BatchReferenceName` | string | no |  | The batch reference name. See [Transaction Support](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/transaction_support.html) for more information. |

### BatchDetachObjectResponse

- Kind: structure
- Represents the output of a DetachObject response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detachedObjectIdentifier` | string | no |  | The `ObjectIdentifier` of the detached object. |

### BatchDetachPolicy

- Kind: structure
- Detaches the specified policy from the specified directory inside a BatchWrite operation. For more information, see DetachPolicy and BatchWriteRequest$Operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | Reference that identifies the policy object. |
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | Reference that identifies the object whose policy object will be detached. |

### BatchDetachPolicyResponse

- Kind: structure
- Represents the output of a DetachPolicy response operation.

(no members)

### BatchDetachTypedLink

- Kind: structure
- Detaches a typed link from a specified source and target object inside a BatchRead operation. For more information, see DetachTypedLink and BatchReadRequest$Operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypedLinkSpecifier` | [TypedLinkSpecifier](shapes-1.md#typedlinkspecifier) | yes |  | Used to accept a typed link specifier as input. |

### BatchDetachTypedLinkResponse

- Kind: structure
- Represents the output of a DetachTypedLink response operation.

(no members)

### BatchGetLinkAttributes

- Kind: structure
- Retrieves attributes that are associated with a typed link inside a BatchRead operation. For more information, see GetLinkAttributes and BatchReadRequest$Operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypedLinkSpecifier` | [TypedLinkSpecifier](shapes-1.md#typedlinkspecifier) | yes |  | Allows a typed link specifier to be accepted as input. |
| `AttributeNames` | list<string> | yes |  | A list of attribute names whose values will be retrieved. |

### BatchGetLinkAttributesResponse

- Kind: structure
- Represents the output of a GetLinkAttributes response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attributes` | list<[AttributeKeyAndValue](shapes-1.md#attributekeyandvalue)> | no |  | The attributes that are associated with the typed link. |

### BatchGetObjectAttributes

- Kind: structure
- Retrieves attributes within a facet that are associated with an object inside an BatchRead operation. For more information, see GetObjectAttributes and BatchReadRequest$Operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | Reference that identifies the object whose attributes will be retrieved. |
| `SchemaFacet` | [SchemaFacet](shapes-1.md#schemafacet) | yes |  | Identifier for the facet whose attributes will be retrieved. See SchemaFacet for details. |
| `AttributeNames` | list<string> | yes |  | List of attribute names whose values will be retrieved. |

### BatchGetObjectAttributesResponse

- Kind: structure
- Represents the output of a GetObjectAttributes response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attributes` | list<[AttributeKeyAndValue](shapes-1.md#attributekeyandvalue)> | no |  | The attribute values that are associated with an object. |

### BatchGetObjectInformation

- Kind: structure
- Retrieves metadata about an object inside a BatchRead operation. For more information, see GetObjectInformation and BatchReadRequest$Operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | A reference to the object. |

### BatchGetObjectInformationResponse

- Kind: structure
- Represents the output of a GetObjectInformation response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaFacets` | list<[SchemaFacet](shapes-1.md#schemafacet)> | no |  | The facets attached to the specified object. |
| `ObjectIdentifier` | string | no |  | The `ObjectIdentifier` of the specified object. |

### BatchListAttachedIndices

- Kind: structure
- Lists indices attached to an object inside a BatchRead operation. For more information, see ListAttachedIndices and BatchReadRequest$Operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | A reference to the object that has indices attached. |
| `NextToken` | string | no |  | The pagination token. |
| `MaxResults` | integer | no | range 1.. | The maximum number of results to retrieve. |

### BatchListAttachedIndicesResponse

- Kind: structure
- Represents the output of a ListAttachedIndices response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexAttachments` | list<[IndexAttachment](shapes-1.md#indexattachment)> | no |  | The indices attached to the specified object. |
| `NextToken` | string | no |  | The pagination token. |

### BatchListIncomingTypedLinks

- Kind: structure
- Returns a paginated list of all the incoming TypedLinkSpecifier information for an object inside a BatchRead operation. For more information, see ListIncomingTypedLinks and BatchReadRequest$Operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | The reference that identifies the object whose attributes will be listed. |
| `FilterAttributeRanges` | list<[TypedLinkAttributeRange](shapes-1.md#typedlinkattributerange)> | no |  | Provides range filters for multiple attributes. When providing ranges to typed link selection, any inexact ranges must be specified at the end. Any attributes that do not have a range specified are presumed to match the entire range. |
| `FilterTypedLink` | [TypedLinkSchemaAndFacetName](shapes-1.md#typedlinkschemaandfacetname) | no |  | Filters are interpreted in the order of the attributes on the typed link facet, not the order in which they are supplied to any API calls. |
| `NextToken` | string | no |  | The pagination token. |
| `MaxResults` | integer | no | range 1.. | The maximum number of results to retrieve. |

### BatchListIncomingTypedLinksResponse

- Kind: structure
- Represents the output of a ListIncomingTypedLinks response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LinkSpecifiers` | list<[TypedLinkSpecifier](shapes-1.md#typedlinkspecifier)> | no |  | Returns one or more typed link specifiers as output. |
| `NextToken` | string | no |  | The pagination token. |

### BatchListIndex

- Kind: structure
- Lists objects attached to the specified index inside a BatchRead operation. For more information, see ListIndex and BatchReadRequest$Operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RangesOnIndexedValues` | list<[ObjectAttributeRange](shapes-1.md#objectattributerange)> | no |  | Specifies the ranges of indexed values that you want to query. |
| `IndexReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | The reference to the index to list. |
| `MaxResults` | integer | no | range 1.. | The maximum number of results to retrieve. |
| `NextToken` | string | no |  | The pagination token. |

### BatchListIndexResponse

- Kind: structure
- Represents the output of a ListIndex response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexAttachments` | list<[IndexAttachment](shapes-1.md#indexattachment)> | no |  | The objects and indexed values attached to the index. |
| `NextToken` | string | no |  | The pagination token. |

### BatchListObjectAttributes

- Kind: structure
- Represents the output of a ListObjectAttributes operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | Reference of the object whose attributes need to be listed. |
| `NextToken` | string | no |  | The pagination token. |
| `MaxResults` | integer | no | range 1.. | The maximum number of items to be retrieved in a single call. This is an approximate number. |
| `FacetFilter` | [SchemaFacet](shapes-1.md#schemafacet) | no |  | Used to filter the list of object attributes that are associated with a certain facet. |

### BatchListObjectAttributesResponse

- Kind: structure
- Represents the output of a ListObjectAttributes response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attributes` | list<[AttributeKeyAndValue](shapes-1.md#attributekeyandvalue)> | no |  | The attributes map that is associated with the object. `AttributeArn` is the key; attribute value is the value. |
| `NextToken` | string | no |  | The pagination token. |

### BatchListObjectChildren

- Kind: structure
- Represents the output of a ListObjectChildren operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | Reference of the object for which child objects are being listed. |
| `NextToken` | string | no |  | The pagination token. |
| `MaxResults` | integer | no | range 1.. | Maximum number of items to be retrieved in a single call. This is an approximate number. |

### BatchListObjectChildrenResponse

- Kind: structure
- Represents the output of a ListObjectChildren response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Children` | map<string, string> | no |  | The children structure, which is a map with the key as the `LinkName` and `ObjectIdentifier` as the value. |
| `NextToken` | string | no |  | The pagination token. |

### BatchListObjectParentPaths

- Kind: structure
- Retrieves all available parent paths for any object type such as node, leaf node, policy node, and index node objects inside a BatchRead operation. For more information, see ListObjectParentPaths and BatchReadRequest$Operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | The reference that identifies the object whose attributes will be listed. |
| `NextToken` | string | no |  | The pagination token. |
| `MaxResults` | integer | no | range 1.. | The maximum number of results to retrieve. |

### BatchListObjectParentPathsResponse

- Kind: structure
- Represents the output of a ListObjectParentPaths response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PathToObjectIdentifiersList` | list<[PathToObjectIdentifiers](shapes-1.md#pathtoobjectidentifiers)> | no |  | Returns the path to the `ObjectIdentifiers` that are associated with the directory. |
| `NextToken` | string | no |  | The pagination token. |

### BatchListObjectParents

- Kind: structure
- Lists parent objects that are associated with a given object in pagination fashion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  |  |
| `NextToken` | string | no |  | The pagination token. |
| `MaxResults` | integer | no | range 1.. | The maximum number of items to be retrieved in a single call. This is an approximate number. |

### BatchListObjectParentsResponse

- Kind: structure
- Represents the output of a ListObjectParents response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParentLinks` | list<[ObjectIdentifierAndLinkNameTuple](shapes-1.md#objectidentifierandlinknametuple)> | no |  | Returns a list of parent reference and LinkName Tuples. |
| `NextToken` | string | no |  | The pagination token. |

### BatchListObjectPolicies

- Kind: structure
- Returns policies attached to an object in pagination fashion inside a BatchRead operation. For more information, see ListObjectPolicies and BatchReadRequest$Operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | The reference that identifies the object whose attributes will be listed. |
| `NextToken` | string | no |  | The pagination token. |
| `MaxResults` | integer | no | range 1.. | The maximum number of results to retrieve. |

### BatchListObjectPoliciesResponse

- Kind: structure
- Represents the output of a ListObjectPolicies response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttachedPolicyIds` | list<string> | no |  | A list of policy `ObjectIdentifiers`, that are attached to the object. |
| `NextToken` | string | no |  | The pagination token. |

### BatchListOutgoingTypedLinks

- Kind: structure
- Returns a paginated list of all the outgoing TypedLinkSpecifier information for an object inside a BatchRead operation. For more information, see ListOutgoingTypedLinks and BatchReadRequest$Operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | The reference that identifies the object whose attributes will be listed. |
| `FilterAttributeRanges` | list<[TypedLinkAttributeRange](shapes-1.md#typedlinkattributerange)> | no |  | Provides range filters for multiple attributes. When providing ranges to typed link selection, any inexact ranges must be specified at the end. Any attributes that do not have a range specified are presumed to match the entire range. |
| `FilterTypedLink` | [TypedLinkSchemaAndFacetName](shapes-1.md#typedlinkschemaandfacetname) | no |  | Filters are interpreted in the order of the attributes defined on the typed link facet, not the order they are supplied to any API calls. |
| `NextToken` | string | no |  | The pagination token. |
| `MaxResults` | integer | no | range 1.. | The maximum number of results to retrieve. |

### BatchListOutgoingTypedLinksResponse

- Kind: structure
- Represents the output of a ListOutgoingTypedLinks response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypedLinkSpecifiers` | list<[TypedLinkSpecifier](shapes-1.md#typedlinkspecifier)> | no |  | Returns a typed link specifier as output. |
| `NextToken` | string | no |  | The pagination token. |

### BatchListPolicyAttachments

- Kind: structure
- Returns all of the `ObjectIdentifiers` to which a given policy is attached inside a BatchRead operation. For more information, see ListPolicyAttachments and BatchReadRequest$Operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | The reference that identifies the policy object. |
| `NextToken` | string | no |  | The pagination token. |
| `MaxResults` | integer | no | range 1.. | The maximum number of results to retrieve. |

### BatchListPolicyAttachmentsResponse

- Kind: structure
- Represents the output of a ListPolicyAttachments response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectIdentifiers` | list<string> | no |  | A list of `ObjectIdentifiers` to which the policy is attached. |
| `NextToken` | string | no |  | The pagination token. |

### BatchLookupPolicy

- Kind: structure
- Lists all policies from the root of the Directory to the object specified inside a BatchRead operation. For more information, see LookupPolicy and BatchReadRequest$Operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | Reference that identifies the object whose policies will be looked up. |
| `NextToken` | string | no |  | The pagination token. |
| `MaxResults` | integer | no | range 1.. | The maximum number of results to retrieve. |

### BatchLookupPolicyResponse

- Kind: structure
- Represents the output of a LookupPolicy response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyToPathList` | list<[PolicyToPath](shapes-1.md#policytopath)> | no |  | Provides list of path to policies. Policies contain `PolicyId`, `ObjectIdentifier`, and `PolicyType`. For more information, see [Policies](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/key_concepts_directory.html#key_concepts_policies). |
| `NextToken` | string | no |  | The pagination token. |

### BatchReadException

- Kind: structure
- The batch read exception structure, which contains the exception type and message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [BatchReadExceptionType](shapes-1.md#batchreadexceptiontype) | no |  | A type of exception, such as `InvalidArnException`. |
| `Message` | string | no |  | An exception message that is associated with the failure. |

### BatchReadExceptionType

- Kind: enum

| Value | Description |
|---|---|
| `ValidationException` |  |
| `InvalidArnException` |  |
| `ResourceNotFoundException` |  |
| `InvalidNextTokenException` |  |
| `AccessDeniedException` |  |
| `NotNodeException` |  |
| `FacetValidationException` |  |
| `CannotListParentOfRootException` |  |
| `NotIndexException` |  |
| `NotPolicyException` |  |
| `DirectoryNotEnabledException` |  |
| `LimitExceededException` |  |
| `InternalServiceException` |  |

### BatchReadOperation

- Kind: structure
- Represents the output of a `BatchRead` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListObjectAttributes` | [BatchListObjectAttributes](shapes-1.md#batchlistobjectattributes) | no |  | Lists all attributes that are associated with an object. |
| `ListObjectChildren` | [BatchListObjectChildren](shapes-1.md#batchlistobjectchildren) | no |  | Returns a paginated list of child objects that are associated with a given object. |
| `ListAttachedIndices` | [BatchListAttachedIndices](shapes-1.md#batchlistattachedindices) | no |  | Lists indices attached to an object. |
| `ListObjectParentPaths` | [BatchListObjectParentPaths](shapes-1.md#batchlistobjectparentpaths) | no |  | Retrieves all available parent paths for any object type such as node, leaf node, policy node, and index node objects. For more information about objects, see [Directory Structure](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/key_concepts_directorystructure.html). |
| `GetObjectInformation` | [BatchGetObjectInformation](shapes-1.md#batchgetobjectinformation) | no |  | Retrieves metadata about an object. |
| `GetObjectAttributes` | [BatchGetObjectAttributes](shapes-1.md#batchgetobjectattributes) | no |  | Retrieves attributes within a facet that are associated with an object. |
| `ListObjectParents` | [BatchListObjectParents](shapes-1.md#batchlistobjectparents) | no |  | Lists parent objects that are associated with a given object in pagination fashion. |
| `ListObjectPolicies` | [BatchListObjectPolicies](shapes-1.md#batchlistobjectpolicies) | no |  | Returns policies attached to an object in pagination fashion. |
| `ListPolicyAttachments` | [BatchListPolicyAttachments](shapes-1.md#batchlistpolicyattachments) | no |  | Returns all of the `ObjectIdentifiers` to which a given policy is attached. |
| `LookupPolicy` | [BatchLookupPolicy](shapes-1.md#batchlookuppolicy) | no |  | Lists all policies from the root of the Directory to the object specified. If there are no policies present, an empty list is returned. If policies are present, and if some objects don't have the policies attached, it returns the `ObjectIdentifier` for such objects. If policies are present, it returns `ObjectIdentifier`, `policyId`, and `policyType`. Paths that don't lead to the root from the target object are ignored. For more information, see [Policies](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/key_concepts_directory.html#key_concepts_policies). |
| `ListIndex` | [BatchListIndex](shapes-1.md#batchlistindex) | no |  | Lists objects attached to the specified index. |
| `ListOutgoingTypedLinks` | [BatchListOutgoingTypedLinks](shapes-1.md#batchlistoutgoingtypedlinks) | no |  | Returns a paginated list of all the outgoing TypedLinkSpecifier information for an object. It also supports filtering by typed link facet and identity attributes. For more information, see [Typed Links](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_links.html#directory_objects_links_typedlink). |
| `ListIncomingTypedLinks` | [BatchListIncomingTypedLinks](shapes-1.md#batchlistincomingtypedlinks) | no |  | Returns a paginated list of all the incoming TypedLinkSpecifier information for an object. It also supports filtering by typed link facet and identity attributes. For more information, see [Typed Links](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_links.html#directory_objects_links_typedlink). |
| `GetLinkAttributes` | [BatchGetLinkAttributes](shapes-1.md#batchgetlinkattributes) | no |  | Retrieves attributes that are associated with a typed link. |

### BatchReadOperationResponse

- Kind: structure
- Represents the output of a `BatchRead` response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SuccessfulResponse` | [BatchReadSuccessfulResponse](shapes-1.md#batchreadsuccessfulresponse) | no |  | Identifies which operation in a batch has succeeded. |
| `ExceptionResponse` | [BatchReadException](shapes-1.md#batchreadexception) | no |  | Identifies which operation in a batch has failed. |

### BatchReadSuccessfulResponse

- Kind: structure
- Represents the output of a `BatchRead` success response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListObjectAttributes` | [BatchListObjectAttributesResponse](shapes-1.md#batchlistobjectattributesresponse) | no |  | Lists all attributes that are associated with an object. |
| `ListObjectChildren` | [BatchListObjectChildrenResponse](shapes-1.md#batchlistobjectchildrenresponse) | no |  | Returns a paginated list of child objects that are associated with a given object. |
| `GetObjectInformation` | [BatchGetObjectInformationResponse](shapes-1.md#batchgetobjectinformationresponse) | no |  | Retrieves metadata about an object. |
| `GetObjectAttributes` | [BatchGetObjectAttributesResponse](shapes-1.md#batchgetobjectattributesresponse) | no |  | Retrieves attributes within a facet that are associated with an object. |
| `ListAttachedIndices` | [BatchListAttachedIndicesResponse](shapes-1.md#batchlistattachedindicesresponse) | no |  | Lists indices attached to an object. |
| `ListObjectParentPaths` | [BatchListObjectParentPathsResponse](shapes-1.md#batchlistobjectparentpathsresponse) | no |  | Retrieves all available parent paths for any object type such as node, leaf node, policy node, and index node objects. For more information about objects, see [Directory Structure](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/key_concepts_directorystructure.html). |
| `ListObjectPolicies` | [BatchListObjectPoliciesResponse](shapes-1.md#batchlistobjectpoliciesresponse) | no |  | Returns policies attached to an object in pagination fashion. |
| `ListPolicyAttachments` | [BatchListPolicyAttachmentsResponse](shapes-1.md#batchlistpolicyattachmentsresponse) | no |  | Returns all of the `ObjectIdentifiers` to which a given policy is attached. |
| `LookupPolicy` | [BatchLookupPolicyResponse](shapes-1.md#batchlookuppolicyresponse) | no |  | Lists all policies from the root of the Directory to the object specified. If there are no policies present, an empty list is returned. If policies are present, and if some objects don't have the policies attached, it returns the `ObjectIdentifier` for such objects. If policies are present, it returns `ObjectIdentifier`, `policyId`, and `policyType`. Paths that don't lead to the root from the target object are ignored. For more information, see [Policies](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/key_concepts_directory.html#key_concepts_policies). |
| `ListIndex` | [BatchListIndexResponse](shapes-1.md#batchlistindexresponse) | no |  | Lists objects attached to the specified index. |
| `ListOutgoingTypedLinks` | [BatchListOutgoingTypedLinksResponse](shapes-1.md#batchlistoutgoingtypedlinksresponse) | no |  | Returns a paginated list of all the outgoing TypedLinkSpecifier information for an object. It also supports filtering by typed link facet and identity attributes. For more information, see [Typed Links](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_links.html#directory_objects_links_typedlink). |
| `ListIncomingTypedLinks` | [BatchListIncomingTypedLinksResponse](shapes-1.md#batchlistincomingtypedlinksresponse) | no |  | Returns a paginated list of all the incoming TypedLinkSpecifier information for an object. It also supports filtering by typed link facet and identity attributes. For more information, see [Typed Links](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_links.html#directory_objects_links_typedlink). |
| `GetLinkAttributes` | [BatchGetLinkAttributesResponse](shapes-1.md#batchgetlinkattributesresponse) | no |  | The list of attributes to retrieve from the typed link. |
| `ListObjectParents` | [BatchListObjectParentsResponse](shapes-1.md#batchlistobjectparentsresponse) | no |  | The list of parent objects to retrieve. |

### BatchRemoveFacetFromObject

- Kind: structure
- A batch operation to remove a facet from an object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaFacet` | [SchemaFacet](shapes-1.md#schemafacet) | yes |  | The facet to remove from the object. |
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | A reference to the object whose facet will be removed. |

### BatchRemoveFacetFromObjectResponse

- Kind: structure
- An empty result that represents success.

(no members)

### BatchUpdateLinkAttributes

- Kind: structure
- Updates a given typed link’s attributes inside a BatchRead operation. Attributes to be updated must not contribute to the typed link’s identity, as defined by its `IdentityAttributeOrder`. For more information, see UpdateLinkAttributes and BatchReadRequest$Operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypedLinkSpecifier` | [TypedLinkSpecifier](shapes-1.md#typedlinkspecifier) | yes |  | Allows a typed link specifier to be accepted as input. |
| `AttributeUpdates` | list<[LinkAttributeUpdate](shapes-1.md#linkattributeupdate)> | yes |  | The attributes update structure. |

### BatchUpdateLinkAttributesResponse

- Kind: structure
- Represents the output of a UpdateLinkAttributes response operation.

(no members)

### BatchUpdateObjectAttributes

- Kind: structure
- Represents the output of a `BatchUpdate` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | Reference that identifies the object. |
| `AttributeUpdates` | list<[ObjectAttributeUpdate](shapes-1.md#objectattributeupdate)> | yes |  | Attributes update structure. |

### BatchUpdateObjectAttributesResponse

- Kind: structure
- Represents the output of a `BatchUpdate` response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectIdentifier` | string | no |  | ID that is associated with the object. |

### BatchWriteException

- Kind: structure (error, client)
- A `BatchWrite` exception has occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Index` | integer | no | model default `0` |  |
| `Type` | [BatchWriteExceptionType](shapes-1.md#batchwriteexceptiontype) | no |  |  |
| `Message` | string | no |  |  |

### BatchWriteExceptionType

- Kind: enum

| Value | Description |
|---|---|
| `InternalServiceException` |  |
| `ValidationException` |  |
| `InvalidArnException` |  |
| `LinkNameAlreadyInUseException` |  |
| `StillContainsLinksException` |  |
| `FacetValidationException` |  |
| `ObjectNotDetachedException` |  |
| `ResourceNotFoundException` |  |
| `AccessDeniedException` |  |
| `InvalidAttachmentException` |  |
| `NotIndexException` |  |
| `NotNodeException` |  |
| `IndexedAttributeMissingException` |  |
| `ObjectAlreadyDetachedException` |  |
| `NotPolicyException` |  |
| `DirectoryNotEnabledException` |  |
| `LimitExceededException` |  |
| `UnsupportedIndexTypeException` |  |

### BatchWriteOperationResponse

- Kind: structure
- Represents the output of a `BatchWrite` response operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreateObject` | [BatchCreateObjectResponse](shapes-1.md#batchcreateobjectresponse) | no |  | Creates an object in a Directory. |
| `AttachObject` | [BatchAttachObjectResponse](shapes-1.md#batchattachobjectresponse) | no |  | Attaches an object to a Directory. |
| `DetachObject` | [BatchDetachObjectResponse](shapes-1.md#batchdetachobjectresponse) | no |  | Detaches an object from a Directory. |
| `UpdateObjectAttributes` | [BatchUpdateObjectAttributesResponse](shapes-1.md#batchupdateobjectattributesresponse) | no |  | Updates a given object’s attributes. |
| `DeleteObject` | [BatchDeleteObjectResponse](shapes-1.md#batchdeleteobjectresponse) | no |  | Deletes an object in a Directory. |
| `AddFacetToObject` | [BatchAddFacetToObjectResponse](shapes-1.md#batchaddfacettoobjectresponse) | no |  | The result of an add facet to object batch operation. |
| `RemoveFacetFromObject` | [BatchRemoveFacetFromObjectResponse](shapes-1.md#batchremovefacetfromobjectresponse) | no |  | The result of a batch remove facet from object operation. |
| `AttachPolicy` | [BatchAttachPolicyResponse](shapes-1.md#batchattachpolicyresponse) | no |  | Attaches a policy object to a regular object. An object can have a limited number of attached policies. |
| `DetachPolicy` | [BatchDetachPolicyResponse](shapes-1.md#batchdetachpolicyresponse) | no |  | Detaches a policy from a Directory. |
| `CreateIndex` | [BatchCreateIndexResponse](shapes-1.md#batchcreateindexresponse) | no |  | Creates an index object. See [Indexing and search](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/indexing_search.htm) for more information. |
| `AttachToIndex` | [BatchAttachToIndexResponse](shapes-1.md#batchattachtoindexresponse) | no |  | Attaches the specified object to the specified index. |
| `DetachFromIndex` | [BatchDetachFromIndexResponse](shapes-1.md#batchdetachfromindexresponse) | no |  | Detaches the specified object from the specified index. |
| `AttachTypedLink` | [BatchAttachTypedLinkResponse](shapes-1.md#batchattachtypedlinkresponse) | no |  | Attaches a typed link to a specified source and target object. For more information, see [Typed Links](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_links.html#directory_objects_links_typedlink). |
| `DetachTypedLink` | [BatchDetachTypedLinkResponse](shapes-1.md#batchdetachtypedlinkresponse) | no |  | Detaches a typed link from a specified source and target object. For more information, see [Typed Links](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_links.html#directory_objects_links_typedlink). |
| `UpdateLinkAttributes` | [BatchUpdateLinkAttributesResponse](shapes-1.md#batchupdatelinkattributesresponse) | no |  | Represents the output of a `BatchWrite` response operation. |

### CannotListParentOfRootException

- Kind: structure (error, client, HTTP 400)
- Cannot list the parents of a Directory root.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ConsistencyLevel

- Kind: enum

| Value | Description |
|---|---|
| `SERIALIZABLE` |  |
| `EVENTUAL` |  |

### Directory

- Kind: structure
- Directory structure that includes the directory name and directory ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..64; pattern `^[a-zA-Z0-9._-]*$` | The name of the directory. |
| `DirectoryArn` | string | no |  | The Amazon Resource Name (ARN) that is associated with the directory. For more information, see arns. |
| `State` | [DirectoryState](shapes-1.md#directorystate) | no |  | The state of the directory. Can be either `Enabled`, `Disabled`, or `Deleted`. |
| `CreationDateTime` | timestamp | no |  | The date and time when the directory was created. |

### DirectoryAlreadyExistsException

- Kind: structure (error, client, HTTP 400)
- Indicates that a Directory could not be created due to a naming conflict. Choose a different name and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DirectoryDeletedException

- Kind: structure (error, client, HTTP 400)
- A directory that has been deleted and to which access has been attempted. Note: The requested resource will eventually cease to exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DirectoryNotDisabledException

- Kind: structure (error, client, HTTP 400)
- An operation can only operate on a disabled directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DirectoryNotEnabledException

- Kind: structure (error, client, HTTP 400)
- Operations are only permitted on enabled directories.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DirectoryState

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |
| `DELETED` |  |

### Facet

- Kind: structure
- A structure that contains `Name`, `ARN`, `Attributes`, `Rules`, and `ObjectTypes`. See [Facets](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/schemas_whatarefacets.html) for more information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..64; pattern `^[a-zA-Z0-9._-]*$` | The name of the Facet. |
| `ObjectType` | [ObjectType](shapes-1.md#objecttype) | no |  | The object type that is associated with the facet. See CreateFacetRequest$ObjectType for more details. |
| `FacetStyle` | [FacetStyle](shapes-1.md#facetstyle) | no |  | There are two different styles that you can define on any given facet, `Static` and `Dynamic`. For static facets, all attributes must be defined in the schema. For dynamic facets, attributes can be defined during data plane operations. |

### FacetAlreadyExistsException

- Kind: structure (error, client, HTTP 400)
- A facet with the same name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### FacetAttribute

- Kind: structure
- An attribute that is associated with the Facet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..230; pattern `^[a-zA-Z0-9._:-]*$` | The name of the facet attribute. |
| `AttributeDefinition` | [FacetAttributeDefinition](shapes-1.md#facetattributedefinition) | no |  | A facet attribute consists of either a definition or a reference. This structure contains the attribute definition. See [Attribute References](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/schemas_attributereferences.html) for more information. |
| `AttributeReference` | [FacetAttributeReference](shapes-1.md#facetattributereference) | no |  | An attribute reference that is associated with the attribute. See [Attribute References](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/schemas_attributereferences.html) for more information. |
| `RequiredBehavior` | [RequiredAttributeBehavior](shapes-1.md#requiredattributebehavior) | no |  | The required behavior of the `FacetAttribute`. |

### FacetAttributeDefinition

- Kind: structure
- A facet attribute definition. See [Attribute References](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/schemas_attributereferences.html) for more information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [FacetAttributeType](shapes-1.md#facetattributetype) | yes |  | The type of the attribute. |
| `DefaultValue` | [TypedAttributeValue](shapes-1.md#typedattributevalue) | no |  | The default value of the attribute (if configured). |
| `IsImmutable` | boolean | no | model default `false` | Whether the attribute is mutable or not. |
| `Rules` | map<string, [Rule](shapes-1.md#rule)> | no |  | Validation rules attached to the attribute definition. |

### FacetAttributeReference

- Kind: structure
- The facet attribute reference that specifies the attribute definition that contains the attribute facet name and attribute name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetFacetName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9._-]*$` | The target facet name that is associated with the facet reference. See [Attribute References](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/schemas_attributereferences.html) for more information. |
| `TargetAttributeName` | string | yes | length 1..230; pattern `^[a-zA-Z0-9._:-]*$` | The target attribute name that is associated with the facet reference. See [Attribute References](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/schemas_attributereferences.html) for more information. |

### FacetAttributeType

- Kind: enum

| Value | Description |
|---|---|
| `STRING` |  |
| `BINARY` |  |
| `BOOLEAN` |  |
| `NUMBER` |  |
| `DATETIME` |  |
| `VARIANT` |  |

### FacetAttributeUpdate

- Kind: structure
- A structure that contains information used to update an attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [FacetAttribute](shapes-1.md#facetattribute) | no |  | The attribute to update. |
| `Action` | [UpdateActionType](shapes-1.md#updateactiontype) | no |  | The action to perform when updating the attribute. |

### FacetInUseException

- Kind: structure (error, client, HTTP 400)
- Occurs when deleting a facet that contains an attribute that is a target to an attribute reference in a different facet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### FacetNotFoundException

- Kind: structure (error, client, HTTP 400)
- The specified Facet could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### FacetStyle

- Kind: enum

| Value | Description |
|---|---|
| `STATIC` |  |
| `DYNAMIC` |  |

### FacetValidationException

- Kind: structure (error, client, HTTP 400)
- The Facet that you provided was not well formed or could not be validated with the schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### IncompatibleSchemaException

- Kind: structure (error, client, HTTP 400)
- Indicates a failure occurred while performing a check for backward compatibility between the specified schema and the schema that is currently applied to the directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### IndexAttachment

- Kind: structure
- Represents an index and an attached object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexedAttributes` | list<[AttributeKeyAndValue](shapes-1.md#attributekeyandvalue)> | no |  | The indexed attribute values. |
| `ObjectIdentifier` | string | no |  | In response to ListIndex, the `ObjectIdentifier` of the object attached to the index. In response to ListAttachedIndices, the `ObjectIdentifier` of the index attached to the object. This field will always contain the `ObjectIdentifier` of the object on the opposite side of the attachment specified in the query. |

### IndexedAttributeMissingException

- Kind: structure (error, client, HTTP 400)
- An object has been attempted to be attached to an object that does not have the appropriate attribute value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InternalServiceException

- Kind: structure (error, server, HTTP 500)
- Indicates a problem that must be resolved by Amazon Web Services. This might be a transient error in which case you can retry your request until it succeeds. Otherwise, go to the [AWS Service Health Dashboard](http://status.aws.amazon.com/) site to see if there are any operational issues with the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidArnException

- Kind: structure (error, client, HTTP 400)
- Indicates that the provided ARN value is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidAttachmentException

- Kind: structure (error, client, HTTP 400)
- Indicates that an attempt to make an attachment was invalid. For example, attaching two nodes with a link type that is not applicable to the nodes or attempting to apply a schema to a directory a second time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidFacetUpdateException

- Kind: structure (error, client, HTTP 400)
- An attempt to modify a Facet resulted in an invalid schema exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidNextTokenException

- Kind: structure (error, client, HTTP 400)
- Indicates that the `NextToken` value is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidRuleException

- Kind: structure (error, client, HTTP 400)
- Occurs when any of the rule parameter keys or values are invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidSchemaDocException

- Kind: structure (error, client, HTTP 400)
- Indicates that the provided `SchemaDoc` value is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidTaggingRequestException

- Kind: structure (error, client, HTTP 400)
- Can occur for multiple reasons such as when you tag a resource that doesn’t exist or if you specify a higher number of tags for a resource than the allowed limit. Allowed limit is 50 tags per resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LimitExceededException

- Kind: structure (error, client, HTTP 400)
- Indicates that limits are exceeded. See [Limits](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/limits.html) for more information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LinkAttributeAction

- Kind: structure
- The action to take on a typed link attribute value. Updates are only supported for attributes which don’t contribute to link identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeActionType` | [UpdateActionType](shapes-1.md#updateactiontype) | no |  | A type that can be either `UPDATE_OR_CREATE` or `DELETE`. |
| `AttributeUpdateValue` | [TypedAttributeValue](shapes-1.md#typedattributevalue) | no |  | The value that you want to update to. |

### LinkAttributeUpdate

- Kind: structure
- Structure that contains attribute update information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeKey` | [AttributeKey](shapes-1.md#attributekey) | no |  | The key of the attribute being updated. |
| `AttributeAction` | [LinkAttributeAction](shapes-1.md#linkattributeaction) | no |  | The action to perform as part of the attribute update. |

### LinkNameAlreadyInUseException

- Kind: structure (error, client, HTTP 400)
- Indicates that a link could not be created due to a naming conflict. Choose a different name and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NotIndexException

- Kind: structure (error, client, HTTP 400)
- Indicates that the requested operation can only operate on index objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NotNodeException

- Kind: structure (error, client, HTTP 400)
- Occurs when any invalid operations are performed on an object that is not a node, such as calling `ListObjectChildren` for a leaf node object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NotPolicyException

- Kind: structure (error, client, HTTP 400)
- Indicates that the requested operation can only operate on policy objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ObjectAlreadyDetachedException

- Kind: structure (error, client, HTTP 400)
- Indicates that the object is not attached to the index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ObjectAttributeAction

- Kind: structure
- The action to take on the object attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectAttributeActionType` | [UpdateActionType](shapes-1.md#updateactiontype) | no |  | A type that can be either `Update` or `Delete`. |
| `ObjectAttributeUpdateValue` | [TypedAttributeValue](shapes-1.md#typedattributevalue) | no |  | The value that you want to update to. |

### ObjectAttributeRange

- Kind: structure
- A range of attributes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeKey` | [AttributeKey](shapes-1.md#attributekey) | no |  | The key of the attribute that the attribute range covers. |
| `Range` | [TypedAttributeValueRange](shapes-1.md#typedattributevaluerange) | no |  | The range of attribute values being selected. |

### ObjectAttributeUpdate

- Kind: structure
- Structure that contains attribute update information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectAttributeKey` | [AttributeKey](shapes-1.md#attributekey) | no |  | The key of the attribute being updated. |
| `ObjectAttributeAction` | [ObjectAttributeAction](shapes-1.md#objectattributeaction) | no |  | The action to perform as part of the attribute update. |

### ObjectIdentifierAndLinkNameTuple

- Kind: structure
- A pair of ObjectIdentifier and LinkName.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectIdentifier` | string | no |  | The ID that is associated with the object. |
| `LinkName` | string | no | length 1..64; pattern `^[^\/\[\]\(\):\{\}#@!?\s\\;]+$` | The name of the link between the parent and the child object. |

### ObjectNotDetachedException

- Kind: structure (error, client, HTTP 400)
- Indicates that the requested operation cannot be completed because the object has not been detached from the tree.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ObjectReference

- Kind: structure
- The reference that identifies an object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Selector` | string | no |  | A path selector supports easy selection of an object by the parent/child links leading to it from the directory root. Use the link names from each parent/child link to construct the path. Path selectors start with a slash (/) and link names are separated by slashes. For more information about paths, see [Access Objects](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_access_objects.html). You can identify an object in one of the following ways:<br>- $ObjectIdentifier - An object identifier is an opaque string provided by Amazon Cloud Directory. When creating objects, the system will provide you with the identifier of the created object. An object’s identifier is immutable and no two objects will ever share the same object identifier. To identify an object with ObjectIdentifier, the ObjectIdentifier must be wrapped in double quotes.<br>- /some/path - Identifies the object based on path<br>- #SomeBatchReference - Identifies the object in a batch call |

### ObjectType

- Kind: enum

| Value | Description |
|---|---|
| `NODE` |  |
| `LEAF_NODE` |  |
| `POLICY` |  |
| `INDEX` |  |

### PathToObjectIdentifiers

- Kind: structure
- Returns the path to the `ObjectIdentifiers` that is associated with the directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | no |  | The path that is used to identify the object starting from directory root. |
| `ObjectIdentifiers` | list<string> | no |  | Lists `ObjectIdentifiers` starting from directory root to the object in the request. |

### PolicyAttachment

- Kind: structure
- Contains the `PolicyType`, `PolicyId`, and the `ObjectIdentifier` to which it is attached. For more information, see [Policies](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/key_concepts_directory.html#key_concepts_policies).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyId` | string | no |  | The ID of `PolicyAttachment`. |
| `ObjectIdentifier` | string | no |  | The `ObjectIdentifier` that is associated with `PolicyAttachment`. |
| `PolicyType` | string | no |  | The type of policy that can be associated with `PolicyAttachment`. |

### PolicyToPath

- Kind: structure
- Used when a regular object exists in a Directory and you want to find all of the policies that are associated with that object and the parent to that object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | no |  | The path that is referenced from the root. |
| `Policies` | list<[PolicyAttachment](shapes-1.md#policyattachment)> | no |  | List of policy objects. |

### RangeMode

- Kind: enum

| Value | Description |
|---|---|
| `FIRST` |  |
| `LAST` |  |
| `LAST_BEFORE_MISSING_VALUES` |  |
| `INCLUSIVE` |  |
| `EXCLUSIVE` |  |

### RequiredAttributeBehavior

- Kind: enum

| Value | Description |
|---|---|
| `REQUIRED_ALWAYS` |  |
| `NOT_REQUIRED` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### RetryableConflictException

- Kind: structure (error, client, HTTP 409)
- Occurs when a conflict with a previous successful write is detected. For example, if a write operation occurs on an object and then an attempt is made to read the object using “SERIALIZABLE” consistency, this exception may result. This generally occurs when the previous write did not have time to propagate to the host serving the current request. A retry (with appropriate backoff logic) is the recommended response to this exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Rule

- Kind: structure
- Contains an Amazon Resource Name (ARN) and parameters that are associated with the rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [RuleType](shapes-1.md#ruletype) | no |  | The type of attribute validation rule. |
| `Parameters` | map<string, string> | no |  | The minimum and maximum parameters that are associated with the rule. |

### RuleType

- Kind: enum

| Value | Description |
|---|---|
| `BINARY_LENGTH` |  |
| `NUMBER_COMPARISON` |  |
| `STRING_FROM_SET` |  |
| `STRING_LENGTH` |  |

### SchemaAlreadyExistsException

- Kind: structure (error, client, HTTP 400)
- Indicates that a schema could not be created due to a naming conflict. Please select a different name and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### SchemaAlreadyPublishedException

- Kind: structure (error, client, HTTP 400)
- Indicates that a schema is already published.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### SchemaFacet

- Kind: structure
- A facet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaArn` | string | no |  | The ARN of the schema that contains the facet with no minor component. See arns and [In-Place Schema Upgrade](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/schemas_inplaceschemaupgrade.html) for a description of when to provide minor versions. If this value is set, FacetName must also be set. |
| `FacetName` | string | no | length 1..64; pattern `^[a-zA-Z0-9._-]*$` | The name of the facet. If this value is set, SchemaArn must also be set. |

### StillContainsLinksException

- Kind: structure (error, client, HTTP 400)
- The object could not be deleted because links still exist. Remove the links and then try the operation again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Tag

- Kind: structure
- The tag structure that contains a tag key and value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The key that is associated with the tag. |
| `Value` | string | no |  | The value that is associated with the tag. |

### TypedAttributeValue

- Kind: union
- Represents the data for a typed attribute. You can set one, and only one, of the elements. Each attribute in an item is a name-value pair. Attributes have a single value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringValue` | string | no |  | A string data value. |
| `BinaryValue` | blob | no |  | A binary data value. |
| `BooleanValue` | boolean | no |  | A Boolean data value. |
| `NumberValue` | string | no |  | A number data value. |
| `DatetimeValue` | timestamp | no |  | A date and time value. |

### TypedAttributeValueRange

- Kind: structure
- A range of attribute values. For more information, see [Range Filters](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_range_filters.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartMode` | [RangeMode](shapes-1.md#rangemode) | yes |  | The inclusive or exclusive range start. |
| `StartValue` | [TypedAttributeValue](shapes-1.md#typedattributevalue) | no |  | The value to start the range at. |
| `EndMode` | [RangeMode](shapes-1.md#rangemode) | yes |  | The inclusive or exclusive range end. |
| `EndValue` | [TypedAttributeValue](shapes-1.md#typedattributevalue) | no |  | The attribute value to terminate the range at. |

### TypedLinkAttributeDefinition

- Kind: structure
- A typed link attribute definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..230; pattern `^[a-zA-Z0-9._:-]*$` | The unique name of the typed link attribute. |
| `Type` | [FacetAttributeType](shapes-1.md#facetattributetype) | yes |  | The type of the attribute. |
| `DefaultValue` | [TypedAttributeValue](shapes-1.md#typedattributevalue) | no |  | The default value of the attribute (if configured). |
| `IsImmutable` | boolean | no | model default `false` | Whether the attribute is mutable or not. |
| `Rules` | map<string, [Rule](shapes-1.md#rule)> | no |  | Validation rules that are attached to the attribute definition. |
| `RequiredBehavior` | [RequiredAttributeBehavior](shapes-1.md#requiredattributebehavior) | yes |  | The required behavior of the `TypedLinkAttributeDefinition`. |

### TypedLinkAttributeRange

- Kind: structure
- Identifies the range of attributes that are used by a specified filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | no | length 1..230; pattern `^[a-zA-Z0-9._:-]*$` | The unique name of the typed link attribute. |
| `Range` | [TypedAttributeValueRange](shapes-1.md#typedattributevaluerange) | yes |  | The range of attribute values that are being selected. |

### TypedLinkFacet

- Kind: structure
- Defines the typed links structure and its attributes. To create a typed link facet, use the CreateTypedLinkFacet API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^[a-zA-Z0-9._-]*$` | The unique name of the typed link facet. |
| `Attributes` | list<[TypedLinkAttributeDefinition](shapes-1.md#typedlinkattributedefinition)> | yes |  | A set of key-value pairs associated with the typed link. Typed link attributes are used when you have data values that are related to the link itself, and not to one of the two objects being linked. Identity attributes also serve to distinguish the link from others of the same type between the same objects. |
| `IdentityAttributeOrder` | list<string> | yes |  | The set of attributes that distinguish links made from this facet from each other, in the order of significance. Listing typed links can filter on the values of these attributes. See ListOutgoingTypedLinks and ListIncomingTypedLinks for details. |

### TypedLinkSchemaAndFacetName

- Kind: structure
- Identifies the schema Amazon Resource Name (ARN) and facet name for the typed link.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaArn` | string | yes |  | The Amazon Resource Name (ARN) that is associated with the schema. For more information, see arns. |
| `TypedLinkName` | string | yes | pattern `^[a-zA-Z0-9._-]*$` | The unique name of the typed link facet. |

### TypedLinkSpecifier

- Kind: structure
- Contains all the information that is used to uniquely identify a typed link. The parameters discussed in this topic are used to uniquely specify the typed link being operated on. The AttachTypedLink API returns a typed link specifier while the DetachTypedLink API accepts one as input. Similarly, the ListIncomingTypedLinks and ListOutgoingTypedLinks API operations provide typed link specifiers as output. You can also construct a typed link specifier from scratch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypedLinkFacet` | [TypedLinkSchemaAndFacetName](shapes-1.md#typedlinkschemaandfacetname) | yes |  | Identifies the typed link facet that is associated with the typed link. |
| `SourceObjectReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | Identifies the source object that the typed link will attach to. |
| `TargetObjectReference` | [ObjectReference](shapes-1.md#objectreference) | yes |  | Identifies the target object that the typed link will attach to. |
| `IdentityAttributeValues` | list<[AttributeNameAndValue](shapes-1.md#attributenameandvalue)> | yes |  | Identifies the attribute value to update. |

### UnsupportedIndexTypeException

- Kind: structure (error, client, HTTP 400)
- Indicates that the requested index type is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### UpdateActionType

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_OR_UPDATE` |  |
| `DELETE` |  |

## Notes

- Availability: the model description of the service `AmazonCloudDirectory_20170111` says "Amazon Cloud Directory is no longer open to new customers and will reach end of support on July 24, 2027. For alternatives to Amazon Cloud Directory, explore [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) and [Amazon Neptune](https://aws.amazon.com/neptune/). If you need help choosing the right alternative for your use case, or for any other questions, contact [AWS Support](https://aws.amazon.com/support/).".
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/clouddirectory/service/2017-01-11/clouddirectory-2017-01-11.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
