---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/clouddirectory/service/2017-01-11/clouddirectory-2017-01-11.json
---

# Amazon CloudDirectory operations (clouddirectory) (part 1/2)

## Signature / Usage

Operations of `clouddirectory` (sdkId `CloudDirectory`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AddFacetToObject`

- Adds a new Facet to an object. An object can have more than one facet applied on it.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/object/facets` (success 200)
- CLI: `aws clouddirectory add-facet-to-object`
- boto3: `add_facet_to_object` (client `clouddirectory`)
- IAM actions: `clouddirectory:AddFacetToObject`

Request (`AddFacetToObjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the Directory where the object resides. For more information, see arns. |
| `SchemaFacet` | [SchemaFacet](shapes-1.md#schemafacet) | body | yes |  | Identifiers for the facet that you are adding to the object. See SchemaFacet for details. |
| `ObjectAttributeList` | list<[AttributeKeyAndValue](shapes-1.md#attributekeyandvalue)> | body | no |  | Attributes on the facet that you are adding to the object. |
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | A reference to the object you are adding the specified facet to. |

Response (`AddFacetToObjectResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`FacetValidationException`](shapes-1.md#facetvalidationexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `AddFacetToObject`, lines 85-100 of the model file, verbatim): To add a facet to an object

```json
          {
            "title": "To add a facet to an object",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY",
              "SchemaFacet": {
                "SchemaArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY/schema/org/1",
                "FacetName": "node1"
              },
              "ObjectAttributeList": [],
              "ObjectReference": {
                "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TWmspn1fxfQmSQaaVKSbvEiQ"
              }
            },
            "output": {}
          }
```

### `ApplySchema`

- Copies the input published schema, at the specified version, into the Directory with the same name and version as that of the published schema.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/schema/apply` (success 200)
- CLI: `aws clouddirectory apply-schema`
- boto3: `apply_schema` (client `clouddirectory`)
- IAM actions: `clouddirectory:ApplySchema`

Request (`ApplySchemaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PublishedSchemaArn` | string | body | yes |  | Published schema Amazon Resource Name (ARN) that needs to be copied. For more information, see arns. |
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the Directory into which the schema is copied. For more information, see arns. |

Response (`ApplySchemaResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppliedSchemaArn` | string | body |  | The applied schema ARN that is associated with the copied schema in the Directory. You can use this ARN to describe the schema information applied on this directory. For more information, see arns. |
| `DirectoryArn` | string | body |  | The ARN that is associated with the Directory. For more information, see arns. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidAttachmentException`](shapes-1.md#invalidattachmentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`SchemaAlreadyExistsException`](shapes-1.md#schemaalreadyexistsexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ApplySchema`, lines 1362-1373 of the model file, verbatim): To apply a schema

```json
          {
            "title": "To apply a schema",
            "documentation": "",
            "input": {
              "PublishedSchemaArn": "arn:aws:clouddirectory:us-west-2:45132example:schema/published/org/1",
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AfMr4qym1kZTvwqOafAYfqI"
            },
            "output": {
              "AppliedSchemaArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AfMr4qym1kZTvwqOafAYfqI/schema/org/1",
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AfMr4qym1kZTvwqOafAYfqI"
            }
          }
```

### `AttachObject`

- Attaches an existing object to another object. An object can be accessed in two ways:<br>- Using the path<br>- Using `ObjectIdentifier`
- HTTP: `PUT /amazonclouddirectory/2017-01-11/object/attach` (success 200)
- CLI: `aws clouddirectory attach-object`
- boto3: `attach_object` (client `clouddirectory`)
- IAM actions: `clouddirectory:AttachObject`

Request (`AttachObjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | Amazon Resource Name (ARN) that is associated with the Directory where both objects reside. For more information, see arns. |
| `ParentReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | The parent object reference. |
| `ChildReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | The child object reference to be attached to the object. |
| `LinkName` | string | body | yes | length 1..64; pattern `^[^\/\[\]\(\):\{\}#@!?\s\\;]+$` | The link name with which the child object is attached to the parent. |

Response (`AttachObjectResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AttachedObjectIdentifier` | string | body |  | The attached `ObjectIdentifier`, which is the child `ObjectIdentifier`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`FacetValidationException`](shapes-1.md#facetvalidationexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidAttachmentException`](shapes-1.md#invalidattachmentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`LinkNameAlreadyInUseException`](shapes-1.md#linknamealreadyinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `AttachObject`, lines 1480-1496 of the model file, verbatim): To attach an object

```json
          {
            "title": "To attach an object",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY",
              "ParentReference": {
                "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TWcU7IARvOTeaR09zme1sVsw"
              },
              "ChildReference": {
                "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TWSvfuEnDqTdmeCuTs6YBNUA"
              },
              "LinkName": "link2"
            },
            "output": {
              "AttachedObjectIdentifier": "AQGG_ADlfNZBzYHY_JgDt3TWSvfuEnDqTdmeCuTs6YBNUA"
            }
          }
```

### `AttachPolicy`

- Attaches a policy object to a regular object. An object can have a limited number of attached policies.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/policy/attach` (success 200)
- CLI: `aws clouddirectory attach-policy`
- boto3: `attach_policy` (client `clouddirectory`)
- IAM actions: `clouddirectory:AttachPolicy`

Request (`AttachPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the Directory where both objects reside. For more information, see arns. |
| `PolicyReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | The reference that is associated with the policy object. |
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | The reference that identifies the object to which the policy will be attached. |

Response (`AttachPolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotPolicyException`](shapes-1.md#notpolicyexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `AttachPolicy`, lines 1596-1609 of the model file, verbatim): To attach a policy to an object

```json
          {
            "title": "To attach a policy to an object",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY",
              "PolicyReference": {
                "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TWgcBsTVmcQEWs6jlygfhuew"
              },
              "ObjectReference": {
                "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TWQoovm1s3Ts2v0NKrzdVnPw"
              }
            },
            "output": {}
          }
```

### `AttachToIndex`

- Attaches the specified object to the specified index.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/index/attach` (success 200)
- CLI: `aws clouddirectory attach-to-index`
- boto3: `attach_to_index` (client `clouddirectory`)
- IAM actions: `clouddirectory:AttachToIndex`

Request (`AttachToIndexRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) of the directory where the object and index exist. |
| `IndexReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | A reference to the index that you are attaching the object to. |
| `TargetReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | A reference to the object that you are attaching to the index. |

Response (`AttachToIndexResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AttachedObjectIdentifier` | string | body |  | The `ObjectIdentifier` of the object that was attached to the index. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`IndexedAttributeMissingException`](shapes-1.md#indexedattributemissingexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidAttachmentException`](shapes-1.md#invalidattachmentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`LinkNameAlreadyInUseException`](shapes-1.md#linknamealreadyinuseexception), [`NotIndexException`](shapes-1.md#notindexexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `AttachToIndex`, lines 1704-1719 of the model file, verbatim): To attach a index to an object

```json
          {
            "title": "To attach a index to an object",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY",
              "IndexReference": {
                "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TW45F26R1HTY2z-stwKBte_Q"
              },
              "TargetReference": {
                "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TWcU7IARvOTeaR09zme1sVsw"
              }
            },
            "output": {
              "AttachedObjectIdentifier": "AQGG_ADlfNZBzYHY_JgDt3TWcU7IARvOTeaR09zme1sVsw"
            }
          }
```

### `AttachTypedLink`

- Attaches a typed link to a specified source and target object. For more information, see [Typed Links](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_links.html#directory_objects_links_typedlink).
- HTTP: `PUT /amazonclouddirectory/2017-01-11/typedlink/attach` (success 200)
- CLI: `aws clouddirectory attach-typed-link`
- boto3: `attach_typed_link` (client `clouddirectory`)
- IAM actions: `clouddirectory:AttachTypedLink`

Request (`AttachTypedLinkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) of the directory where you want to attach the typed link. |
| `SourceObjectReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | Identifies the source object that the typed link will attach to. |
| `TargetObjectReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | Identifies the target object that the typed link will attach to. |
| `TypedLinkFacet` | [TypedLinkSchemaAndFacetName](shapes-1.md#typedlinkschemaandfacetname) | body | yes |  | Identifies the typed link facet that is associated with the typed link. |
| `Attributes` | list<[AttributeNameAndValue](shapes-1.md#attributenameandvalue)> | body | yes |  | A set of attributes that are associated with the typed link. |

Response (`AttachTypedLinkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TypedLinkSpecifier` | [TypedLinkSpecifier](shapes-1.md#typedlinkspecifier) | body |  | Returns a typed link specifier as output. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`FacetValidationException`](shapes-1.md#facetvalidationexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidAttachmentException`](shapes-1.md#invalidattachmentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `AttachTypedLink`, lines 1815-1861 of the model file, verbatim): To attach a typed link to an object

```json
          {
            "title": "To attach a typed link to an object",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY",
              "SourceObjectReference": {
                "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TWSvfuEnDqTdmeCuTs6YBNUA"
              },
              "TargetObjectReference": {
                "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TWcU7IARvOTeaR09zme1sVsw"
              },
              "TypedLinkFacet": {
                "TypedLinkName": "exampletypedlink8",
                "SchemaArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY/schema/org/1"
              },
              "Attributes": [
                {
                  "AttributeName": "22",
                  "Value": {
                    "BinaryValue": "c3Ry"
                  }
                }
              ]
            },
            "output": {
              "TypedLinkSpecifier": {
                "SourceObjectReference": {
                  "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TWSvfuEnDqTdmeCuTs6YBNUA"
                },
                "IdentityAttributeValues": [
                  {
                    "AttributeName": "22",
                    "Value": {
                      "BinaryValue": "c3Ry"
                    }
                  }
                ],
                "TargetObjectReference": {
                  "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TWcU7IARvOTeaR09zme1sVsw"
                },
                "TypedLinkFacet": {
                  "TypedLinkName": "exampletypedlink8",
                  "SchemaArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY/schema/org/1"
                }
              }
            }
          }
```

### `BatchRead`

- Performs all the read operations in a batch.
- HTTP: `POST /amazonclouddirectory/2017-01-11/batchread` (success 200)
- CLI: `aws clouddirectory batch-read`
- boto3: `batch_read` (client `clouddirectory`)
- IAM actions: `clouddirectory:BatchRead`, `clouddirectory:GetLinkAttributes`, `clouddirectory:GetObjectAttributes`, `clouddirectory:GetObjectInformation`, `clouddirectory:ListAttachedIndices`, `clouddirectory:ListIncomingTypedLinks`, `clouddirectory:ListIndex`, `clouddirectory:ListObjectAttributes`, `clouddirectory:ListObjectChildren`, `clouddirectory:ListObjectParentPaths`, `clouddirectory:ListObjectParents`, `clouddirectory:ListObjectPolicies`, `clouddirectory:ListOutgoingTypedLinks`, `clouddirectory:ListPolicyAttachments`, `clouddirectory:LookupPolicy`

Request (`BatchReadRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the Directory. For more information, see arns. |
| `Operations` | list<[BatchReadOperation](shapes-1.md#batchreadoperation)> | body | yes |  | A list of operations that are part of the batch. |
| `ConsistencyLevel` | [ConsistencyLevel](shapes-1.md#consistencylevel) | header `x-amz-consistency-level` | no |  | Represents the manner and timing in which the successful write or update of an object is reflected in a subsequent read operation of that same object. |

Response (`BatchReadResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Responses` | list<[BatchReadOperationResponse](shapes-1.md#batchreadoperationresponse)> | body |  | A list of all the responses for each batch read. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `BatchRead`, lines 3195-3206 of the model file, verbatim): To run a batch read command

```json
          {
            "title": "To run a batch read command",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY",
              "Operations": [],
              "ConsistencyLevel": "EVENTUAL"
            },
            "output": {
              "Responses": []
            }
          }
```

### `BatchWrite`

- Performs all the write operations in a batch. Either all the operations succeed or none.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/batchwrite` (success 200)
- CLI: `aws clouddirectory batch-write`
- boto3: `batch_write` (client `clouddirectory`)
- IAM actions: `clouddirectory:AddFacetToObject`, `clouddirectory:AttachObject`, `clouddirectory:AttachPolicy`, `clouddirectory:AttachToIndex`, `clouddirectory:AttachTypedLink`, `clouddirectory:BatchWrite`, `clouddirectory:CreateIndex`, `clouddirectory:CreateObject`, `clouddirectory:DeleteObject`, `clouddirectory:DetachFromIndex`, `clouddirectory:DetachObject`, `clouddirectory:DetachTypedLink`, `clouddirectory:RemoveFacetFromObject`, `clouddirectory:UpdateLinkAttributes`, `clouddirectory:UpdateObjectAttributes`

Request (`BatchWriteRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the Directory. For more information, see arns. |
| `Operations` | list<[BatchWriteOperation](shapes-2.md#batchwriteoperation)> | body | yes |  | A list of operations that are part of the batch. |

Response (`BatchWriteResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Responses` | list<[BatchWriteOperationResponse](shapes-1.md#batchwriteoperationresponse)> | body |  | A list of all the responses for each batch write. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BatchWriteException`](shapes-1.md#batchwriteexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `BatchWrite`, lines 3712-3722 of the model file, verbatim): To run a batch write command

```json
          {
            "title": "To run a batch write command",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY",
              "Operations": []
            },
            "output": {
              "Responses": []
            }
          }
```

### `CreateDirectory`

- Creates a Directory by copying the published schema into the directory. A directory cannot be created without a schema.<br>You can also quickly create a directory using a managed schema, called the `QuickStartSchema`. For more information, see [Managed Schema](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/schemas_managed.html) in the Amazon Cloud Directory Developer Guide.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/directory/create` (success 200)
- CLI: `aws clouddirectory create-directory`
- boto3: `create_directory` (client `clouddirectory`)
- IAM actions: `clouddirectory:CreateDirectory`

Request (`CreateDirectoryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..64; pattern `^[a-zA-Z0-9._-]*$` | The name of the Directory. Should be unique per account, per region. |
| `SchemaArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) of the published schema that will be copied into the data Directory. For more information, see arns. |

Response (`CreateDirectoryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DirectoryArn` | string | body |  | The ARN that is associated with the Directory. For more information, see arns. |
| `Name` | string | body | length 1..64; pattern `^[a-zA-Z0-9._-]*$` | The name of the Directory. |
| `ObjectIdentifier` | string | body |  | The root object node of the created directory. |
| `AppliedSchemaArn` | string | body |  | The ARN of the published schema in the Directory. Once a published schema is copied into the directory, it has its own ARN, which is referred to applied schema ARN. For more information, see arns. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryAlreadyExistsException`](shapes-1.md#directoryalreadyexistsexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateDirectory`, lines 4189-4202 of the model file, verbatim): To create a new Cloud Directory

```json
          {
            "title": "To create a new Cloud Directory",
            "documentation": "",
            "input": {
              "Name": "ExampleCD",
              "SchemaArn": "arn:aws:clouddirectory:us-west-2:45132example:schema/published/person/1"
            },
            "output": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AfMr4qym1kZTvwqOafAYfqI",
              "Name": "ExampleCD",
              "ObjectIdentifier": "AQHzK-KsptZGU78KjmnwGH6i-4guCM3uQFOTA9_NjeHDrg",
              "AppliedSchemaArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AfMr4qym1kZTvwqOafAYfqI/schema/person/1"
            }
          }
```

### `CreateFacet`

- Creates a new Facet in a schema. Facet creation is allowed only in development or applied schemas.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/facet/create` (success 200)
- CLI: `aws clouddirectory create-facet`
- boto3: `create_facet` (client `clouddirectory`)
- IAM actions: `clouddirectory:CreateFacet`

Request (`CreateFacetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SchemaArn` | string | header `x-amz-data-partition` | yes |  | The schema ARN in which the new Facet will be created. For more information, see arns. |
| `Name` | string | body | yes | length 1..64; pattern `^[a-zA-Z0-9._-]*$` | The name of the Facet, which is unique for a given schema. |
| `Attributes` | list<[FacetAttribute](shapes-1.md#facetattribute)> | body | no |  | The attributes that are associated with the Facet. |
| `ObjectType` | [ObjectType](shapes-1.md#objecttype) | body | no |  | Specifies whether a given object created from this facet is of type node, leaf node, policy or index.<br>- Node: Can have multiple children but one parent.<br>- Leaf node: Cannot have children but can have multiple parents.<br>- Policy: Allows you to store a policy document and policy type. For more information, see [Policies](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/key_concepts_directory.html#key_concepts_policies).<br>- Index: Can be created with the Index API. |
| `FacetStyle` | [FacetStyle](shapes-1.md#facetstyle) | body | no |  | There are two different styles that you can define on any given facet, `Static` and `Dynamic`. For static facets, all attributes must be defined in the schema. For dynamic facets, attributes can be defined during data plane operations. |

Response (`CreateFacetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`FacetAlreadyExistsException`](shapes-1.md#facetalreadyexistsexception), [`FacetValidationException`](shapes-1.md#facetvalidationexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidRuleException`](shapes-1.md#invalidruleexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateFacet`, lines 4313-4322 of the model file, verbatim): To create a facet

```json
          {
            "title": "To create a facet",
            "documentation": "",
            "input": {
              "SchemaArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY/schema/org/1",
              "Name": "node1",
              "ObjectType": "NODE"
            },
            "output": {}
          }
```

### `CreateIndex`

- Creates an index object. See [Indexing and search](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/indexing_search.html) for more information.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/index` (success 200)
- CLI: `aws clouddirectory create-index`
- boto3: `create_index` (client `clouddirectory`)
- IAM actions: `clouddirectory:AttachObject`, `clouddirectory:CreateIndex`

Request (`CreateIndexRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The ARN of the directory where the index should be created. |
| `OrderedIndexedAttributeList` | list<[AttributeKey](shapes-1.md#attributekey)> | body | yes |  | Specifies the attributes that should be indexed on. Currently only a single attribute is supported. |
| `IsUnique` | boolean | body | yes | model default `false` | Indicates whether the attribute that is being indexed has unique values or not. |
| `ParentReference` | [ObjectReference](shapes-1.md#objectreference) | body | no |  | A reference to the parent object that contains the index object. |
| `LinkName` | string | body | no | length 1..64; pattern `^[^\/\[\]\(\):\{\}#@!?\s\\;]+$` | The name of the link between the parent object and the index object. |

Response (`CreateIndexResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ObjectIdentifier` | string | body |  | The `ObjectIdentifier` of the index created by this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`FacetValidationException`](shapes-1.md#facetvalidationexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`LinkNameAlreadyInUseException`](shapes-1.md#linknamealreadyinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`UnsupportedIndexTypeException`](shapes-1.md#unsupportedindextypeexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateIndex`, lines 4425-4438 of the model file, verbatim): To create an index

```json
          {
            "title": "To create an index",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AXQXDXvdgkOWktRXV4HnRa8",
              "OrderedIndexedAttributeList": [],
              "IsUnique": true,
              "ParentReference": {},
              "LinkName": "Examplelink"
            },
            "output": {
              "ObjectIdentifier": "AQF0Fw173YJDlpLUV1eB50WvYsWFtVoUSmOzZjz_BLULIA"
            }
          }
```

### `CreateObject`

- Creates an object in a Directory. Additionally attaches the object to a parent, if a parent reference and `LinkName` is specified. An object is simply a collection of Facet attributes. You can also use this API call to create a policy object, if the facet from which you create the object is a policy facet.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/object` (success 200)
- CLI: `aws clouddirectory create-object`
- boto3: `create_object` (client `clouddirectory`)
- IAM actions: `clouddirectory:AttachObject`, `clouddirectory:CreateObject`

Request (`CreateObjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the Directory in which the object will be created. For more information, see arns. |
| `SchemaFacets` | list<[SchemaFacet](shapes-1.md#schemafacet)> | body | yes |  | A list of schema facets to be associated with the object. Do not provide minor version components. See SchemaFacet for details. |
| `ObjectAttributeList` | list<[AttributeKeyAndValue](shapes-1.md#attributekeyandvalue)> | body | no |  | The attribute map whose attribute ARN contains the key and attribute value as the map value. |
| `ParentReference` | [ObjectReference](shapes-1.md#objectreference) | body | no |  | If specified, the parent reference to which this object will be attached. |
| `LinkName` | string | body | no | length 1..64; pattern `^[^\/\[\]\(\):\{\}#@!?\s\\;]+$` | The name of link that is used to attach this object to a parent. |

Response (`CreateObjectResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ObjectIdentifier` | string | body |  | The identifier that is associated with the object. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`FacetValidationException`](shapes-1.md#facetvalidationexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`LinkNameAlreadyInUseException`](shapes-1.md#linknamealreadyinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`UnsupportedIndexTypeException`](shapes-1.md#unsupportedindextypeexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateObject`, lines 4550-4565 of the model file, verbatim): To create an object

```json
          {
            "title": "To create an object",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AXQXDXvdgkOWktRXV4HnRa8",
              "SchemaFacets": [
                {
                  "SchemaArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AXQXDXvdgkOWktRXV4HnRa8/schema/ExampleOrgPersonSchema/1",
                  "FacetName": "Organization_Person"
                }
              ]
            },
            "output": {
              "ObjectIdentifier": "AQF0Fw173YJDlpLUV1eB50WvScvjsYXcS3K2nP1HwDuuYQ"
            }
          }
```

### `CreateSchema`

- Creates a new schema in a development state. A schema can exist in three phases:<br>- Development: This is a mutable phase of the schema. All new schemas are in the development phase. Once the schema is finalized, it can be published.<br>- Published: Published schemas are immutable and have a version associated with them.<br>- Applied: Applied schemas are mutable in a way that allows you to add new schema facets. You can also add new, nonrequired attributes to existing schema facets. You can apply only published schemas to directories.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/schema/create` (success 200)
- CLI: `aws clouddirectory create-schema`
- boto3: `create_schema` (client `clouddirectory`)
- IAM actions: `clouddirectory:CreateSchema`

Request (`CreateSchemaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..32; pattern `^[a-zA-Z0-9._-]*$` | The name that is associated with the schema. This is unique to each account and in each region. |

Response (`CreateSchemaResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SchemaArn` | string | body |  | The Amazon Resource Name (ARN) that is associated with the schema. For more information, see arns. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`SchemaAlreadyExistsException`](shapes-1.md#schemaalreadyexistsexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateSchema`, lines 4663-4672 of the model file, verbatim): To create a schema

```json
          {
            "title": "To create a schema",
            "documentation": "",
            "input": {
              "Name": "Customers"
            },
            "output": {
              "SchemaArn": "arn:aws:clouddirectory:us-west-2:45132example:schema/development/Customers"
            }
          }
```

### `CreateTypedLinkFacet`

- Creates a TypedLinkFacet. For more information, see [Typed Links](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_links.html#directory_objects_links_typedlink).
- HTTP: `PUT /amazonclouddirectory/2017-01-11/typedlink/facet/create` (success 200)
- CLI: `aws clouddirectory create-typed-link-facet`
- boto3: `create_typed_link_facet` (client `clouddirectory`)
- IAM actions: `clouddirectory:CreateTypedLinkFacet`

Request (`CreateTypedLinkFacetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SchemaArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the schema. For more information, see arns. |
| `Facet` | [TypedLinkFacet](shapes-1.md#typedlinkfacet) | body | yes |  | Facet structure that is associated with the typed link facet. |

Response (`CreateTypedLinkFacetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`FacetAlreadyExistsException`](shapes-1.md#facetalreadyexistsexception), [`FacetValidationException`](shapes-1.md#facetvalidationexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidRuleException`](shapes-1.md#invalidruleexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateTypedLinkFacet`, lines 4753-4773 of the model file, verbatim): To create a typed link facet

```json
          {
            "title": "To create a typed link facet",
            "documentation": "",
            "input": {
              "SchemaArn": "arn:aws:clouddirectory:us-west-2:45132example:schema/development/typedlinkschema",
              "Facet": {
                "Name": "FacetExample",
                "Attributes": [
                  {
                    "Name": "1",
                    "Type": "BINARY",
                    "RequiredBehavior": "REQUIRED_ALWAYS"
                  }
                ],
                "IdentityAttributeOrder": [
                  "1"
                ]
              }
            },
            "output": {}
          }
```

### `DeleteDirectory`

- Deletes a directory. Only disabled directories can be deleted. A deleted directory cannot be undone. Exercise extreme caution when deleting directories.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/directory` (success 200)
- CLI: `aws clouddirectory delete-directory`
- boto3: `delete_directory` (client `clouddirectory`)
- IAM actions: `clouddirectory:DeleteDirectory`

Request (`DeleteDirectoryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The ARN of the directory to delete. |

Response (`DeleteDirectoryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DirectoryArn` | string | body |  | The ARN of the deleted directory. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryDeletedException`](shapes-1.md#directorydeletedexception), [`DirectoryNotDisabledException`](shapes-1.md#directorynotdisabledexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteDirectory`, lines 4858-4867 of the model file, verbatim): To delete a directory

```json
          {
            "title": "To delete a directory",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AXQXDXvdgkOWktRXV4HnRa8"
            },
            "output": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AXQXDXvdgkOWktRXV4HnRa8"
            }
          }
```

### `DeleteFacet`

- Deletes a given Facet. All attributes and Rules that are associated with the facet will be deleted. Only development schema facets are allowed deletion.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/facet/delete` (success 200)
- CLI: `aws clouddirectory delete-facet`
- boto3: `delete_facet` (client `clouddirectory`)
- IAM actions: `clouddirectory:DeleteFacet`

Request (`DeleteFacetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SchemaArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the Facet. For more information, see arns. |
| `Name` | string | body | yes | length 1..64; pattern `^[a-zA-Z0-9._-]*$` | The name of the facet to delete. |

Response (`DeleteFacetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`FacetInUseException`](shapes-1.md#facetinuseexception), [`FacetNotFoundException`](shapes-1.md#facetnotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteFacet`, lines 4947-4955 of the model file, verbatim): To delete a facet

```json
          {
            "title": "To delete a facet",
            "documentation": "",
            "input": {
              "SchemaArn": "arn:aws:clouddirectory:us-west-2:45132example:schema/development/exampleorgtest",
              "Name": "Organization"
            },
            "output": {}
          }
```

### `DeleteObject`

- Deletes an object and its associated attributes. Only objects with no children and no parents can be deleted. The maximum number of attributes that can be deleted during an object deletion is 30. For more information, see [Amazon Cloud Directory Limits](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/limits.html).
- HTTP: `PUT /amazonclouddirectory/2017-01-11/object/delete` (success 200)
- CLI: `aws clouddirectory delete-object`
- boto3: `delete_object` (client `clouddirectory`)
- IAM actions: `clouddirectory:DeleteObject`

Request (`DeleteObjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the Directory where the object resides. For more information, see arns. |
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | A reference that identifies the object. |

Response (`DeleteObjectResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ObjectNotDetachedException`](shapes-1.md#objectnotdetachedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteObject`, lines 5034-5044 of the model file, verbatim): To delete an object

```json
          {
            "title": "To delete an object",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AfMr4qym1kZTvwqOafAYfqI",
              "ObjectReference": {
                "Selector": "$AQHzK-KsptZGU78KjmnwGH6i8H-voMZDSNCqfx-fRUcBFg"
              }
            },
            "output": {}
          }
```

### `DeleteSchema`

- Deletes a given schema. Schemas in a development and published state can only be deleted.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/schema` (success 200)
- CLI: `aws clouddirectory delete-schema`
- boto3: `delete_schema` (client `clouddirectory`)
- IAM actions: `clouddirectory:DeleteSchema`

Request (`DeleteSchemaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SchemaArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) of the development schema. For more information, see arns. |

Response (`DeleteSchemaResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SchemaArn` | string | body |  | The input ARN that is returned as part of the response. For more information, see arns. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`StillContainsLinksException`](shapes-1.md#stillcontainslinksexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteSchema`, lines 5120-5129 of the model file, verbatim): To delete a schema

```json
          {
            "title": "To delete a schema",
            "documentation": "",
            "input": {
              "SchemaArn": "arn:aws:clouddirectory:us-west-2:45132example:schema/development/exampleorgtest"
            },
            "output": {
              "SchemaArn": "arn:aws:clouddirectory:us-west-2:45132example:schema/development/exampleorgtest"
            }
          }
```

### `DeleteTypedLinkFacet`

- Deletes a TypedLinkFacet. For more information, see [Typed Links](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_links.html#directory_objects_links_typedlink).
- HTTP: `PUT /amazonclouddirectory/2017-01-11/typedlink/facet/delete` (success 200)
- CLI: `aws clouddirectory delete-typed-link-facet`
- boto3: `delete_typed_link_facet` (client `clouddirectory`)
- IAM actions: `clouddirectory:DeleteTypedLinkFacet`

Request (`DeleteTypedLinkFacetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SchemaArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the schema. For more information, see arns. |
| `Name` | string | body | yes | pattern `^[a-zA-Z0-9._-]*$` | The unique name of the typed link facet. |

Response (`DeleteTypedLinkFacetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`FacetNotFoundException`](shapes-1.md#facetnotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteTypedLinkFacet`, lines 5205-5213 of the model file, verbatim): To delete a typed link facet

```json
          {
            "title": "To delete a typed link facet",
            "documentation": "",
            "input": {
              "SchemaArn": "arn:aws:clouddirectory:us-west-2:45132example:schema/development/typedlinkschematest",
              "Name": "ExampleFacet"
            },
            "output": {}
          }
```

### `DetachFromIndex`

- Detaches the specified object from the specified index.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/index/detach` (success 200)
- CLI: `aws clouddirectory detach-from-index`
- boto3: `detach_from_index` (client `clouddirectory`)
- IAM actions: `clouddirectory:DetachFromIndex`

Request (`DetachFromIndexRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) of the directory the index and object exist in. |
| `IndexReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | A reference to the index object. |
| `TargetReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | A reference to the object being detached from the index. |

Response (`DetachFromIndexResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DetachedObjectIdentifier` | string | body |  | The `ObjectIdentifier` of the object that was detached from the index. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotIndexException`](shapes-1.md#notindexexception), [`ObjectAlreadyDetachedException`](shapes-1.md#objectalreadydetachedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DetachFromIndex`, lines 5295-5310 of the model file, verbatim): To detach an object from an index

```json
          {
            "title": "To detach an object from an index",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY",
              "IndexReference": {
                "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TW45F26R1HTY2z-stwKBte_Q"
              },
              "TargetReference": {
                "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TWcU7IARvOTeaR09zme1sVsw"
              }
            },
            "output": {
              "DetachedObjectIdentifier": "AQGG_ADlfNZBzYHY_JgDt3TWcU7IARvOTeaR09zme1sVsw"
            }
          }
```

### `DetachObject`

- Detaches a given object from the parent object. The object that is to be detached from the parent is specified by the link name.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/object/detach` (success 200)
- CLI: `aws clouddirectory detach-object`
- boto3: `detach_object` (client `clouddirectory`)
- IAM actions: `clouddirectory:DetachObject`

Request (`DetachObjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the Directory where objects reside. For more information, see arns. |
| `ParentReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | The parent reference from which the object with the specified link name is detached. |
| `LinkName` | string | body | yes | length 1..64; pattern `^[^\/\[\]\(\):\{\}#@!?\s\\;]+$` | The link name associated with the object that needs to be detached. |

Response (`DetachObjectResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DetachedObjectIdentifier` | string | body |  | The `ObjectIdentifier` that was detached from the object. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotNodeException`](shapes-1.md#notnodeexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DetachObject`, lines 5403-5416 of the model file, verbatim): To detach an object from its parent object

```json
          {
            "title": "To detach an object from its parent object",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY",
              "ParentReference": {
                "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TWcU7IARvOTeaR09zme1sVsw"
              },
              "LinkName": "link2"
            },
            "output": {
              "DetachedObjectIdentifier": "AQGG_ADlfNZBzYHY_JgDt3TWSvfuEnDqTdmeCuTs6YBNUA"
            }
          }
```

### `DetachPolicy`

- Detaches a policy from an object.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/policy/detach` (success 200)
- CLI: `aws clouddirectory detach-policy`
- boto3: `detach_policy` (client `clouddirectory`)
- IAM actions: `clouddirectory:DetachPolicy`

Request (`DetachPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the Directory where both objects reside. For more information, see arns. |
| `PolicyReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | Reference that identifies the policy object. |
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | Reference that identifies the object whose policy object will be detached. |

Response (`DetachPolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotPolicyException`](shapes-1.md#notpolicyexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DetachPolicy`, lines 5509-5522 of the model file, verbatim): To detach a policy from an object

```json
          {
            "title": "To detach a policy from an object",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY",
              "PolicyReference": {
                "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TWgcBsTVmcQEWs6jlygfhuew"
              },
              "ObjectReference": {
                "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TWQoovm1s3Ts2v0NKrzdVnPw"
              }
            },
            "output": {}
          }
```

### `DetachTypedLink`

- Detaches a typed link from a specified source and target object. For more information, see [Typed Links](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_links.html#directory_objects_links_typedlink).
- HTTP: `PUT /amazonclouddirectory/2017-01-11/typedlink/detach` (success 200)
- CLI: `aws clouddirectory detach-typed-link`
- boto3: `detach_typed_link` (client `clouddirectory`)
- IAM actions: `clouddirectory:DetachTypedLink`

Request (`DetachTypedLinkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) of the directory where you want to detach the typed link. |
| `TypedLinkSpecifier` | [TypedLinkSpecifier](shapes-1.md#typedlinkspecifier) | body | yes |  | Used to accept a typed link specifier as input. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`FacetValidationException`](shapes-1.md#facetvalidationexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DetachTypedLink`, lines 5608-5634 of the model file, verbatim): To detach a typed link from an object

```json
          {
            "title": "To detach a typed link from an object",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY",
              "TypedLinkSpecifier": {
                "SourceObjectReference": {
                  "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TWSvfuEnDqTdmeCuTs6YBNUA"
                },
                "IdentityAttributeValues": [
                  {
                    "AttributeName": "22",
                    "Value": {
                      "BinaryValue": "c3Ry"
                    }
                  }
                ],
                "TargetObjectReference": {
                  "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TWcU7IARvOTeaR09zme1sVsw"
                },
                "TypedLinkFacet": {
                  "TypedLinkName": "exampletypedlink8",
                  "SchemaArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY/schema/org/1"
                }
              }
            }
          }
```

### `DisableDirectory`

- Disables the specified directory. Disabled directories cannot be read or written to. Only enabled directories can be disabled. Disabled directories may be reenabled.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/directory/disable` (success 200)
- CLI: `aws clouddirectory disable-directory`
- boto3: `disable_directory` (client `clouddirectory`)
- IAM actions: `clouddirectory:DisableDirectory`

Request (`DisableDirectoryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The ARN of the directory to disable. |

Response (`DisableDirectoryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DirectoryArn` | string | body |  | The ARN of the directory that has been disabled. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryDeletedException`](shapes-1.md#directorydeletedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DisableDirectory`, lines 5829-5838 of the model file, verbatim): To disable a directory

```json
          {
            "title": "To disable a directory",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AXQXDXvdgkOWktRXV4HnRa8"
            },
            "output": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AXQXDXvdgkOWktRXV4HnRa8"
            }
          }
```

### `EnableDirectory`

- Enables the specified directory. Only disabled directories can be enabled. Once enabled, the directory can then be read and written to.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/directory/enable` (success 200)
- CLI: `aws clouddirectory enable-directory`
- boto3: `enable_directory` (client `clouddirectory`)
- IAM actions: `clouddirectory:EnableDirectory`

Request (`EnableDirectoryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The ARN of the directory to enable. |

Response (`EnableDirectoryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DirectoryArn` | string | body |  | The ARN of the enabled directory. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryDeletedException`](shapes-1.md#directorydeletedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `EnableDirectory`, lines 5915-5924 of the model file, verbatim): To enable a disabled directory

```json
          {
            "title": "To enable a disabled directory",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AXQXDXvdgkOWktRXV4HnRa8"
            },
            "output": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AXQXDXvdgkOWktRXV4HnRa8"
            }
          }
```

### `GetAppliedSchemaVersion`

- Returns current applied schema version ARN, including the minor version in use.
- HTTP: `POST /amazonclouddirectory/2017-01-11/schema/getappliedschema` (success 200)
- CLI: `aws clouddirectory get-applied-schema-version`
- boto3: `get_applied_schema_version` (client `clouddirectory`)
- IAM actions: `clouddirectory:GetAppliedSchemaVersion`

Request (`GetAppliedSchemaVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SchemaArn` | string | body | yes |  | The ARN of the applied schema. |

Response (`GetAppliedSchemaVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppliedSchemaArn` | string | body |  | Current applied schema ARN, including the minor version in use if one was provided. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetDirectory`

- Retrieves metadata about a directory.
- HTTP: `POST /amazonclouddirectory/2017-01-11/directory/get` (success 200)
- CLI: `aws clouddirectory get-directory`
- boto3: `get_directory` (client `clouddirectory`)
- IAM actions: `clouddirectory:GetDirectory`

Request (`GetDirectoryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The ARN of the directory. |

Response (`GetDirectoryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Directory` | [Directory](shapes-1.md#directory) | body |  | Metadata about the directory. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetDirectory`, lines 6340-6354 of the model file, verbatim): To get information about a directory

```json
          {
            "title": "To get information about a directory",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY"
            },
            "output": {
              "Directory": {
                "CreationDateTime": 1506115781.186,
                "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY",
                "Name": "ExampleCD",
                "State": "ENABLED"
              }
            }
          }
```

### `GetFacet`

- Gets details of the Facet, such as facet name, attributes, Rules, or `ObjectType`. You can call this on all kinds of schema facets -- published, development, or applied.
- HTTP: `POST /amazonclouddirectory/2017-01-11/facet` (success 200)
- CLI: `aws clouddirectory get-facet`
- boto3: `get_facet` (client `clouddirectory`)
- IAM actions: `clouddirectory:GetFacet`

Request (`GetFacetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SchemaArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the Facet. For more information, see arns. |
| `Name` | string | body | yes | length 1..64; pattern `^[a-zA-Z0-9._-]*$` | The name of the facet to retrieve. |

Response (`GetFacetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Facet` | [Facet](shapes-1.md#facet) | body |  | The Facet structure that is associated with the facet. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`FacetNotFoundException`](shapes-1.md#facetnotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetFacet`, lines 6431-6444 of the model file, verbatim): To get information about a facet

```json
          {
            "title": "To get information about a facet",
            "documentation": "",
            "input": {
              "SchemaArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY/schema/org/1",
              "Name": "node2"
            },
            "output": {
              "Facet": {
                "Name": "node2",
                "ObjectType": "NODE"
              }
            }
          }
```

### `GetLinkAttributes`

- Retrieves attributes that are associated with a typed link.
- HTTP: `POST /amazonclouddirectory/2017-01-11/typedlink/attributes/get` (success 200)
- CLI: `aws clouddirectory get-link-attributes`
- boto3: `get_link_attributes` (client `clouddirectory`)
- IAM actions: `clouddirectory:GetLinkAttributes`

Request (`GetLinkAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the Directory where the typed link resides. For more information, see arns or [Typed Links](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_links.html#directory_objects_links_typedlink). |
| `TypedLinkSpecifier` | [TypedLinkSpecifier](shapes-1.md#typedlinkspecifier) | body | yes |  | Allows a typed link specifier to be accepted as input. |
| `AttributeNames` | list<string> | body | yes |  | A list of attribute names whose values will be retrieved. |
| `ConsistencyLevel` | [ConsistencyLevel](shapes-1.md#consistencylevel) | body | no |  | The consistency level at which to retrieve the attributes on a typed link. |

Response (`GetLinkAttributesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Attributes` | list<[AttributeKeyAndValue](shapes-1.md#attributekeyandvalue)> | body |  | The attributes that are associated with the typed link. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`FacetValidationException`](shapes-1.md#facetvalidationexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetObjectAttributes`

- Retrieves attributes within a facet that are associated with an object.
- HTTP: `POST /amazonclouddirectory/2017-01-11/object/attributes/get` (success 200)
- CLI: `aws clouddirectory get-object-attributes`
- boto3: `get_object_attributes` (client `clouddirectory`)
- IAM actions: `clouddirectory:GetObjectAttributes`

Request (`GetObjectAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the Directory where the object resides. |
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | Reference that identifies the object whose attributes will be retrieved. |
| `ConsistencyLevel` | [ConsistencyLevel](shapes-1.md#consistencylevel) | header `x-amz-consistency-level` | no |  | The consistency level at which to retrieve the attributes on an object. |
| `SchemaFacet` | [SchemaFacet](shapes-1.md#schemafacet) | body | yes |  | Identifier for the facet whose attributes will be retrieved. See SchemaFacet for details. |
| `AttributeNames` | list<string> | body | yes |  | List of attribute names whose values will be retrieved. |

Response (`GetObjectAttributesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Attributes` | list<[AttributeKeyAndValue](shapes-1.md#attributekeyandvalue)> | body |  | The attributes that are associated with the object. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`FacetValidationException`](shapes-1.md#facetvalidationexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetObjectInformation`

- Retrieves metadata about an object.
- HTTP: `POST /amazonclouddirectory/2017-01-11/object/information` (success 200)
- CLI: `aws clouddirectory get-object-information`
- boto3: `get_object_information` (client `clouddirectory`)
- IAM actions: `clouddirectory:GetObjectInformation`

Request (`GetObjectInformationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The ARN of the directory being retrieved. |
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | A reference to the object. |
| `ConsistencyLevel` | [ConsistencyLevel](shapes-1.md#consistencylevel) | header `x-amz-consistency-level` | no |  | The consistency level at which to retrieve the object information. |

Response (`GetObjectInformationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SchemaFacets` | list<[SchemaFacet](shapes-1.md#schemafacet)> | body |  | The facets attached to the specified object. Although the response does not include minor version information, the most recently applied minor version of each Facet is in effect. See GetAppliedSchemaVersion for details. |
| `ObjectIdentifier` | string | body |  | The `ObjectIdentifier` of the specified object. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetObjectInformation`, lines 6727-6746 of the model file, verbatim): To get information about an object

```json
          {
            "title": "To get information about an object",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY",
              "ObjectReference": {
                "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TWmspn1fxfQmSQaaVKSbvEiQ"
              },
              "ConsistencyLevel": "SERIALIZABLE"
            },
            "output": {
              "SchemaFacets": [
                {
                  "FacetName": "node2",
                  "SchemaArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY/schema/org/1"
                }
              ],
              "ObjectIdentifier": "AQGG_ADlfNZBzYHY_JgDt3TWmspn1fxfQmSQaaVKSbvEiQ"
            }
          }
```

### `GetSchemaAsJson`

- Retrieves a JSON representation of the schema. See [JSON Schema Format](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/schemas_jsonformat.html#schemas_json) for more information.
- HTTP: `POST /amazonclouddirectory/2017-01-11/schema/json` (success 200)
- CLI: `aws clouddirectory get-schema-as-json`
- boto3: `get_schema_as_json` (client `clouddirectory`)
- IAM actions: `clouddirectory:GetSchemaAsJson`

Request (`GetSchemaAsJsonRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SchemaArn` | string | header `x-amz-data-partition` | yes |  | The ARN of the schema to retrieve. |

Response (`GetSchemaAsJsonResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..32; pattern `^[a-zA-Z0-9._-]*$` | The name of the retrieved schema. |
| `Document` | string | body |  | The JSON representation of the schema document. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetSchemaAsJson`, lines 6839-6849 of the model file, verbatim): To get schema information and display it in JSON format

```json
          {
            "title": "To get schema information and display it in JSON format",
            "documentation": "",
            "input": {
              "SchemaArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY/schema/org/1"
            },
            "output": {
              "Document": "{\"sourceSchemaArn\":\"arn:aws:clouddirectory:us-west-2:45132example:schema/published/org/1\",\"facets\":{\"node2\":{\"facetAttributes\":{},\"objectType\":\"NODE\"},\"Organization\":{\"facetAttributes\":{\"account_id\":{\"attributeDefinition\":{\"attributeType\":\"STRING\",\"isImmutable\":false,\"attributeRules\":{\"nameLength\":{\"parameters\":{\"min\":\"1\",\"max\":\"1024\"},\"ruleType\":\"STRING_LENGTH\"}}},\"requiredBehavior\":\"NOT_REQUIRED\"},\"account_name\":{\"attributeDefinition\":{\"attributeType\":\"STRING\",\"isImmutable\":false,\"attributeRules\":{\"nameLength\":{\"parameters\":{\"min\":\"1\",\"max\":\"1024\"},\"ruleType\":\"STRING_LENGTH\"}}},\"requiredBehavior\":\"NOT_REQUIRED\"},\"telephone_number\":{\"attributeDefinition\":{\"attributeType\":\"STRING\",\"isImmutable\":false,\"attributeRules\":{\"nameLength\":{\"parameters\":{\"min\":\"1\",\"max\":\"1024\"},\"ruleType\":\"STRING_LENGTH\"}}},\"requiredBehavior\":\"NOT_REQUIRED\"},\"description\":{\"attributeDefinition\":{\"attributeType\":\"STRING\",\"isImmutable\":false,\"attributeRules\":{\"nameLength\":{\"parameters\":{\"min\":\"1\",\"max\":\"1024\"},\"ruleType\":\"STRING_LENGTH\"}}},\"requiredBehavior\":\"NOT_REQUIRED\"},\"mailing_address_country\":{\"attributeDefinition\":{\"attributeType\":\"STRING\",\"isImmutable\":false,\"attributeRules\":{\"nameLength\":{\"parameters\":{\"min\":\"1\",\"max\":\"1024\"},\"ruleType\":\"STRING_LENGTH\"}}},\"requiredBehavior\":\"NOT_REQUIRED\"},\"mailing_address_state\":{\"attributeDefinition\":{\"attributeType\":\"STRING\",\"isImmutable\":false,\"attributeRules\":{\"nameLength\":{\"parameters\":{\"min\":\"1\",\"max\":\"1024\"},\"ruleType\":\"STRING_LENGTH\"}}},\"requiredBehavior\":\"NOT_REQUIRED\"},\"mailing_address_street2\":{\"attributeDefinition\":{\"attributeType\":\"STRING\",\"isImmutable\":false,\"attributeRules\":{\"nameLength\":{\"parameters\":{\"min\":\"1\",\"max\":\"1024\"},\"ruleType\":\"STRING_LENGTH\"}}},\"requiredBehavior\":\"NOT_REQUIRED\"},\"mailing_address_street1\":{\"attributeDefinition\":{\"attributeType\":\"STRING\",\"isImmutable\":false,\"attributeRules\":{\"nameLength\":{\"parameters\":{\"min\":\"1\",\"max\":\"1024\"},\"ruleType\":\"STRING_LENGTH\"}}},\"requiredBehavior\":\"NOT_REQUIRED\"},\"web_site\":{\"attributeDefinition\":{\"attributeType\":\"STRING\",\"isImmutable\":false,\"attributeRules\":{\"nameLength\":{\"parameters\":{\"min\":\"1\",\"max\":\"1024\"},\"ruleType\":\"STRING_LENGTH\"}}},\"requiredBehavior\":\"NOT_REQUIRED\"},\"email\":{\"attributeDefinition\":{\"attributeType\":\"STRING\",\"isImmutable\":false,\"attributeRules\":{\"nameLength\":{\"parameters\":{\"min\":\"1\",\"max\":\"1024\"},\"ruleType\":\"STRING_LENGTH\"}}},\"requiredBehavior\":\"NOT_REQUIRED\"},\"mailing_address_city\":{\"attributeDefinition\":{\"attributeType\":\"STRING\",\"isImmutable\":false,\"attributeRules\":{\"nameLength\":{\"parameters\":{\"min\":\"1\",\"max\":\"1024\"},\"ruleType\":\"STRING_LENGTH\"}}},\"requiredBehavior\":\"NOT_REQUIRED\"},\"organization_status\":{\"attributeDefinition\":{\"attributeType\":\"STRING\",\"isImmutable\":false,\"attributeRules\":{\"nameLength\":{\"parameters\":{\"min\":\"1\",\"max\":\"1024\"},\"ruleType\":\"STRING_LENGTH\"}}},\"requiredBehavior\":\"NOT_REQUIRED\"},\"mailing_address_postal_code\":{\"attributeDefinition\":{\"attributeType\":\"STRING\",\"isImmutable\":false,\"attributeRules\":{\"nameLength\":{\"parameters\":{\"min\":\"1\",\"max\":\"1024\"},\"ruleType\":\"STRING_LENGTH\"}}},\"requiredBehavior\":\"NOT_REQUIRED\"}},\"objectType\":\"LEAF_NODE\"},\"nodex\":{\"facetAttributes\":{},\"objectType\":\"NODE\"},\"Legal_Entity\":{\"facetAttributes\":{\"industry_vertical\":{\"attributeDefinition\":{\"attributeType\":\"STRING\",\"isImmutable\":false,\"attributeRules\":{\"nameLength\":{\"parameters\":{\"min\":\"1\",\"max\":\"1024\"},\"ruleType\":\"STRING_LENGTH\"}}},\"requiredBehavior\":\"NOT_REQUIRED\"},\"registered_company_name\":{\"attributeDefinition\":{\"attributeType\":\"STRING\",\"isImmutable\":false,\"attributeRules\":{\"nameLength\":{\"parameters\":{\"min\":\"1\",\"max\":\"1024\"},\"ruleType\":\"STRING_LENGTH\"}}},\"requiredBehavior\":\"NOT_REQUIRED\"},\"billing_currency\":{\"attributeDefinition\":{\"attributeType\":\"STRING\",\"isImmutable\":false,\"attributeRules\":{\"nameLength\":{\"parameters\":{\"min\":\"1\",\"max\":\"1024\"},\"ruleType\":\"STRING_LENGTH\"}}},\"requiredBehavior\":\"NOT_REQUIRED\"},\"mailing_address_country\":{\"attributeDefinition\":{\"attributeType\":\"STRING\",\"isImmutable\":false,\"attributeRules\":{\"nameLength\":{\"parameters\":{\"min\":\"1\",\"max\":\"1024\"},\"ruleType\":\"STRING_LENGTH\"}}},\"requiredBehavior\":\"NOT_REQUIRED\"},\"mailing_address_state\":{\"attributeDefinition\":{\"attributeType\":\"STRING\",\"isImmutable\":false,\"attributeRules\":{\"nameLength\":{\"parameters\":{\"min\":\"1\",\"max\":\"1024\"},\"ruleType\":\"STRING_LENGTH\"}}},\"requiredBehavior\":\"NOT_REQUIRED\"},\"mailing_address_street2\":{\"attributeDefinition\":{\"attributeType\":\"STRING\",\"isImmutable\":false,\"attributeRules\":{\"nameLength\":{\"parameters\":{\"min\":\"1\",\"max\":\"1024\"},\"ruleType\":\"STRING_LENGTH\"}}},\"requiredBehavior\":\"NOT_REQUIRED\"},\"mailing_address_street1\":{\"attributeDefinition\":{\"attributeType\":\"STRING\",\"isImmutable\":false,\"attributeRules\":{\"nameLength\":{\"parameters\":{\"min\":\"1\",\"max\":\"1024\"},\"ruleType\":\"STRING_LENGTH\"}}},\"requiredBehavior\":\"NOT_REQUIRED\"},\"tax_id\":{\"attributeDefinition\":{\"attributeType\":\"STRING\",\"isImmutable\":false,\"attributeRules\":{\"nameLength\":{\"parameters\":{\"min\":\"1\",\"max\":\"1024\"},\"ruleType\":\"STRING_LENGTH\"}}},\"requiredBehavior\":\"NOT_REQUIRED\"},\"mailing_address_city\":{\"attributeDefinition\":{\"attributeType\":\"STRING\",\"isImmutable\":false,\"attributeRules\":{\"nameLength\":{\"parameters\":{\"min\":\"1\",\"max\":\"1024\"},\"ruleType\":\"STRING_LENGTH\"}}},\"requiredBehavior\":\"NOT_REQUIRED\"},\"mailing_address_postal_code\":{\"attributeDefinition\":{\"attributeType\":\"STRING\",\"isImmutable\":false,\"attributeRules\":{\"nameLength\":{\"parameters\":{\"min\":\"1\",\"max\":\"1024\"},\"ruleType\":\"STRING_LENGTH\"}}},\"requiredBehavior\":\"NOT_REQUIRED\"}},\"objectType\":\"LEAF_NODE\"},\"policyfacet\":{\"facetAttributes\":{},\"objectType\":\"POLICY\"},\"node1\":{\"facetAttributes\":{},\"objectType\":\"NODE\"}},\"typedLinkFacets\":{\"exampletypedlink\":{\"facetAttributes\":{\"1\":{\"attributeDefinition\":{\"attributeType\":\"BINARY\",\"isImmutable\":false,\"attributeRules\":{}},\"requiredBehavior\":\"REQUIRED_ALWAYS\"}},\"identityAttributeOrder\":[\"1\"]},\"exampletypedlink8\":{\"facetAttributes\":{\"22\":{\"attributeDefinition\":{\"attributeType\":\"BINARY\",\"isImmutable\":false,\"attributeRules\":{}},\"requiredBehavior\":\"REQUIRED_ALWAYS\"}},\"identityAttributeOrder\":[\"22\"]}}}",
              "Name": "org"
            }
          }
```

### `GetTypedLinkFacetInformation`

- Returns the identity attribute order for a specific TypedLinkFacet. For more information, see [Typed Links](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_links.html#directory_objects_links_typedlink).
- HTTP: `POST /amazonclouddirectory/2017-01-11/typedlink/facet/get` (success 200)
- CLI: `aws clouddirectory get-typed-link-facet-information`
- boto3: `get_typed_link_facet_information` (client `clouddirectory`)
- IAM actions: `clouddirectory:GetTypedLinkFacetInformation`

Request (`GetTypedLinkFacetInformationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SchemaArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the schema. For more information, see arns. |
| `Name` | string | body | yes | pattern `^[a-zA-Z0-9._-]*$` | The unique name of the typed link facet. |

Response (`GetTypedLinkFacetInformationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IdentityAttributeOrder` | list<string> | body |  | The order of identity attributes for the facet, from most significant to least significant. The ability to filter typed links considers the order that the attributes are defined on the typed link facet. When providing ranges to typed link selection, any inexact ranges must be specified at the end. Any attributes that do not have a range specified are presumed to match the entire range. Filters are interpreted in the order of the attributes on the typed link facet, not the order in which they are supplied to any API calls. For more information about identity attributes, see [Typed Links](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_links.html#directory_objects_links_typedlink). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`FacetNotFoundException`](shapes-1.md#facetnotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetTypedLinkFacetInformation`, lines 6934-6946 of the model file, verbatim): To get information about a typed link facet

```json
          {
            "title": "To get information about a typed link facet",
            "documentation": "",
            "input": {
              "SchemaArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY/schema/org/1",
              "Name": "exampletypedlink8"
            },
            "output": {
              "IdentityAttributeOrder": [
                "22"
              ]
            }
          }
```

### `ListAppliedSchemaArns`

- Lists schema major versions applied to a directory. If `SchemaArn` is provided, lists the minor version.
- HTTP: `POST /amazonclouddirectory/2017-01-11/schema/applied` (success 200)
- CLI: `aws clouddirectory list-applied-schema-arns`
- boto3: `list_applied_schema_arns` (client `clouddirectory`)
- IAM actions: `clouddirectory:ListAppliedSchemaArns`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListAppliedSchemaArnsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | body | yes |  | The ARN of the directory you are listing. |
| `SchemaArn` | string | body | no |  | The response for `ListAppliedSchemaArns` when this parameter is used will list all minor version ARNs for a major version. |
| `NextToken` | string | body | no |  | The pagination token. |
| `MaxResults` | integer | body | no | range 1.. | The maximum number of results to retrieve. |

Response (`ListAppliedSchemaArnsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SchemaArns` | list<string> | body |  | The ARNs of schemas that are applied to the directory. |
| `NextToken` | string | body |  | The pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListAppliedSchemaArns`, lines 7276-7287 of the model file, verbatim): To list applied schema ARNs for a specified directory

```json
          {
            "title": "To list applied schema ARNs for a specified directory",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY"
            },
            "output": {
              "SchemaArns": [
                "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY/schema/org/1"
              ]
            }
          }
```

### `ListAttachedIndices`

- Lists indices attached to the specified object.
- HTTP: `POST /amazonclouddirectory/2017-01-11/object/indices` (success 200)
- CLI: `aws clouddirectory list-attached-indices`
- boto3: `list_attached_indices` (client `clouddirectory`)
- IAM actions: `clouddirectory:ListAttachedIndices`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListAttachedIndicesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The ARN of the directory. |
| `TargetReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | A reference to the object that has indices attached. |
| `NextToken` | string | body | no |  | The pagination token. |
| `MaxResults` | integer | body | no | range 1.. | The maximum number of results to retrieve. |
| `ConsistencyLevel` | [ConsistencyLevel](shapes-1.md#consistencylevel) | header `x-amz-consistency-level` | no |  | The consistency level to use for this operation. |

Response (`ListAttachedIndicesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IndexAttachments` | list<[IndexAttachment](shapes-1.md#indexattachment)> | body |  | The indices attached to the specified object. |
| `NextToken` | string | body |  | The pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListAttachedIndices`, lines 7391-7408 of the model file, verbatim): To list the indices attached to an object

```json
          {
            "title": "To list the indices attached to an object",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY",
              "TargetReference": {
                "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TWcU7IARvOTeaR09zme1sVsw"
              }
            },
            "output": {
              "IndexAttachments": [
                {
                  "IndexedAttributes": [],
                  "ObjectIdentifier": "AQGG_ADlfNZBzYHY_JgDt3TW45F26R1HTY2z-stwKBte_Q"
                }
              ]
            }
          }
```

## Notes

- Availability: the model description of the service `AmazonCloudDirectory_20170111` says "Amazon Cloud Directory is no longer open to new customers and will reach end of support on July 24, 2027. For alternatives to Amazon Cloud Directory, explore [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) and [Amazon Neptune](https://aws.amazon.com/neptune/). If you need help choosing the right alternative for your use case, or for any other questions, contact [AWS Support](https://aws.amazon.com/support/).".
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/clouddirectory/service/2017-01-11/clouddirectory-2017-01-11.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_clouddirectory.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/clouddirectory/2017-01-11/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/clouddirectory/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
