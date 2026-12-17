---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/clouddirectory/service/2017-01-11/clouddirectory-2017-01-11.json
---

# Amazon CloudDirectory operations (clouddirectory) (part 2/2)

## Signature / Usage

Operations of `clouddirectory` (sdkId `CloudDirectory`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ListDevelopmentSchemaArns`

- Retrieves each Amazon Resource Name (ARN) of schemas in the development state.
- HTTP: `POST /amazonclouddirectory/2017-01-11/schema/development` (success 200)
- CLI: `aws clouddirectory list-development-schema-arns`
- boto3: `list_development_schema_arns` (client `clouddirectory`)
- IAM actions: `clouddirectory:ListDevelopmentSchemaArns`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListDevelopmentSchemaArnsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no |  | The pagination token. |
| `MaxResults` | integer | body | no | range 1.. | The maximum number of results to retrieve. |

Response (`ListDevelopmentSchemaArnsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SchemaArns` | list<string> | body |  | The ARNs of retrieved development schemas. |
| `NextToken` | string | body |  | The pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListDevelopmentSchemaArns`, lines 7521-7534 of the model file, verbatim): To list all development schema arns in your AWS account

```json
          {
            "title": "To list all development schema arns in your AWS account",
            "documentation": "",
            "output": {
              "SchemaArns": [
                "arn:aws:clouddirectory:us-west-2:45132example:schema/development/typedlinkschematest",
                "arn:aws:clouddirectory:us-west-2:45132example:schema/development/testCDschema",
                "arn:aws:clouddirectory:us-west-2:45132example:schema/development/Customers",
                "arn:aws:clouddirectory:us-west-2:45132example:schema/development/CourseCatalog",
                "arn:aws:clouddirectory:us-west-2:45132example:schema/development/Consumers",
                "arn:aws:clouddirectory:us-west-2:45132example:schema/development/exampleorg"
              ]
            }
          }
```

### `ListDirectories`

- Lists directories created within an account.
- HTTP: `POST /amazonclouddirectory/2017-01-11/directory/list` (success 200)
- CLI: `aws clouddirectory list-directories`
- boto3: `list_directories` (client `clouddirectory`)
- IAM actions: `clouddirectory:ListDirectories`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListDirectoriesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no |  | The pagination token. |
| `MaxResults` | integer | body | no | range 1.. | The maximum number of results to retrieve. |
| `state` | [DirectoryState](shapes-1.md#directorystate) | body | no |  | The state of the directories in the list. Can be either Enabled, Disabled, or Deleted. |

Response (`ListDirectoriesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Directories` | list<[Directory](shapes-1.md#directory)> | body |  | Lists all directories that are associated with your account in pagination fashion. |
| `NextToken` | string | body |  | The pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListDirectories`, lines 7622-7659 of the model file, verbatim): To list all directories in your AWS account

```json
          {
            "title": "To list all directories in your AWS account",
            "documentation": "",
            "output": {
              "Directories": [
                {
                  "State": "ENABLED",
                  "CreationDateTime": 1506121791.167,
                  "Name": "ExampleCD4",
                  "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/Ae89hOKmw0bRpvYgW8EAsus"
                },
                {
                  "State": "DELETED",
                  "CreationDateTime": 1485473189.746,
                  "Name": "testCD",
                  "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AXQXDXvdgkOWktRXV4HnRa8"
                },
                {
                  "State": "ENABLED",
                  "CreationDateTime": 1506115781.186,
                  "Name": "ExampleCD",
                  "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY"
                },
                {
                  "State": "ENABLED",
                  "CreationDateTime": 1506118003.859,
                  "Name": "ExampleCD2",
                  "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AfMr4qym1kZTvwqOafAYfqI"
                },
                {
                  "State": "DELETED",
                  "CreationDateTime": 1485477107.925,
                  "Name": "testCD2",
                  "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AWeI1yjiB0SylWVTvQklCD0"
                }
              ]
            }
          }
```

### `ListFacetAttributes`

- Retrieves attributes attached to the facet.
- HTTP: `POST /amazonclouddirectory/2017-01-11/facet/attributes` (success 200)
- CLI: `aws clouddirectory list-facet-attributes`
- boto3: `list_facet_attributes` (client `clouddirectory`)
- IAM actions: `clouddirectory:ListFacetAttributes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListFacetAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SchemaArn` | string | header `x-amz-data-partition` | yes |  | The ARN of the schema where the facet resides. |
| `Name` | string | body | yes | length 1..64; pattern `^[a-zA-Z0-9._-]*$` | The name of the facet whose attributes will be retrieved. |
| `NextToken` | string | body | no |  | The pagination token. |
| `MaxResults` | integer | body | no | range 1.. | The maximum number of results to retrieve. |

Response (`ListFacetAttributesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Attributes` | list<[FacetAttribute](shapes-1.md#facetattribute)> | body |  | The attributes attached to the facet. |
| `NextToken` | string | body |  | The pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`FacetNotFoundException`](shapes-1.md#facetnotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListFacetNames`

- Retrieves the names of facets that exist in a schema.
- HTTP: `POST /amazonclouddirectory/2017-01-11/facet/list` (success 200)
- CLI: `aws clouddirectory list-facet-names`
- boto3: `list_facet_names` (client `clouddirectory`)
- IAM actions: `clouddirectory:ListFacetNames`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListFacetNamesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SchemaArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) to retrieve facet names from. |
| `NextToken` | string | body | no |  | The pagination token. |
| `MaxResults` | integer | body | no | range 1.. | The maximum number of results to retrieve. |

Response (`ListFacetNamesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FacetNames` | list<string> | body |  | The names of facets that exist within the schema. |
| `NextToken` | string | body |  | The pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListFacetNames`, lines 8048-8064 of the model file, verbatim): To list facet names

```json
          {
            "title": "To list facet names",
            "documentation": "",
            "input": {
              "SchemaArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY/schema/org/1"
            },
            "output": {
              "FacetNames": [
                "Legal_Entity",
                "Organization",
                "node1",
                "node2",
                "nodex",
                "policyfacet"
              ]
            }
          }
```

### `ListIncomingTypedLinks`

- Returns a paginated list of all the incoming TypedLinkSpecifier information for an object. It also supports filtering by typed link facet and identity attributes. For more information, see [Typed Links](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_links.html#directory_objects_links_typedlink).
- HTTP: `POST /amazonclouddirectory/2017-01-11/typedlink/incoming` (success 200)
- CLI: `aws clouddirectory list-incoming-typed-links`
- boto3: `list_incoming_typed_links` (client `clouddirectory`)
- IAM actions: `clouddirectory:ListIncomingTypedLinks`

Request (`ListIncomingTypedLinksRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) of the directory where you want to list the typed links. |
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | Reference that identifies the object whose attributes will be listed. |
| `FilterAttributeRanges` | list<[TypedLinkAttributeRange](shapes-1.md#typedlinkattributerange)> | body | no |  | Provides range filters for multiple attributes. When providing ranges to typed link selection, any inexact ranges must be specified at the end. Any attributes that do not have a range specified are presumed to match the entire range. |
| `FilterTypedLink` | [TypedLinkSchemaAndFacetName](shapes-1.md#typedlinkschemaandfacetname) | body | no |  | Filters are interpreted in the order of the attributes on the typed link facet, not the order in which they are supplied to any API calls. |
| `NextToken` | string | body | no |  | The pagination token. |
| `MaxResults` | integer | body | no | range 1.. | The maximum number of results to retrieve. |
| `ConsistencyLevel` | [ConsistencyLevel](shapes-1.md#consistencylevel) | body | no |  | The consistency level to execute the request at. |

Response (`ListIncomingTypedLinksResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LinkSpecifiers` | list<[TypedLinkSpecifier](shapes-1.md#typedlinkspecifier)> | body |  | Returns one or more typed link specifiers as output. |
| `NextToken` | string | body |  | The pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`FacetValidationException`](shapes-1.md#facetvalidationexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListIncomingTypedLinks`, lines 8169-8243 of the model file, verbatim): To list incoming typed links

```json
          {
            "title": "To list incoming typed links",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY",
              "ObjectReference": {
                "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TWcU7IARvOTeaR09zme1sVsw"
              }
            },
            "output": {
              "LinkSpecifiers": [
                {
                  "SourceObjectReference": {
                    "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TWSvfuEnDqTdmeCuTs6YBNUA"
                  },
                  "IdentityAttributeValues": [
                    {
                      "AttributeName": "22",
                      "Value": {
                        "BinaryValue": ""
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
                },
                {
                  "SourceObjectReference": {
                    "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TWSvfuEnDqTdmeCuTs6YBNUA"
                  },
                  "IdentityAttributeValues": [
                    {
                      "AttributeName": "22",
                      "Value": {
                        "BinaryValue": "MA=="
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
                },
                {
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
              ],
              "NextToken": ""
            }
          }
```

### `ListIndex`

- Lists objects attached to the specified index.
- HTTP: `POST /amazonclouddirectory/2017-01-11/index/targets` (success 200)
- CLI: `aws clouddirectory list-index`
- boto3: `list_index` (client `clouddirectory`)
- IAM actions: `clouddirectory:ListIndex`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListIndexRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The ARN of the directory that the index exists in. |
| `RangesOnIndexedValues` | list<[ObjectAttributeRange](shapes-1.md#objectattributerange)> | body | no |  | Specifies the ranges of indexed values that you want to query. |
| `IndexReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | The reference to the index to list. |
| `MaxResults` | integer | body | no | range 1.. | The maximum number of objects in a single page to retrieve from the index during a request. For more information, see [Amazon Cloud Directory Limits](http://docs.aws.amazon.com/clouddirectory/latest/developerguide/limits.html). |
| `NextToken` | string | body | no |  | The pagination token. |
| `ConsistencyLevel` | [ConsistencyLevel](shapes-1.md#consistencylevel) | header `x-amz-consistency-level` | no |  | The consistency level to execute the request at. |

Response (`ListIndexResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IndexAttachments` | list<[IndexAttachment](shapes-1.md#indexattachment)> | body |  | The objects and indexed values attached to the index. |
| `NextToken` | string | body |  | The pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`FacetValidationException`](shapes-1.md#facetvalidationexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotIndexException`](shapes-1.md#notindexexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListIndex`, lines 8371-8397 of the model file, verbatim): To list an index

```json
          {
            "title": "To list an index",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY",
              "IndexReference": {
                "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TW45F26R1HTY2z-stwKBte_Q"
              }
            },
            "output": {
              "IndexAttachments": [
                {
                  "ObjectIdentifier": "AQGG_ADlfNZBzYHY_JgDt3TWcU7IARvOTeaR09zme1sVsw",
                  "IndexedAttributes": [
                    {
                      "Value": {},
                      "Key": {
                        "SchemaArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY/schema/org/1",
                        "FacetName": "Organization",
                        "Name": "description"
                      }
                    }
                  ]
                }
              ]
            }
          }
```

### `ListManagedSchemaArns`

- Lists the major version families of each managed schema. If a major version ARN is provided as SchemaArn, the minor version revisions in that family are listed instead.
- HTTP: `POST /amazonclouddirectory/2017-01-11/schema/managed` (success 200)
- CLI: `aws clouddirectory list-managed-schema-arns`
- boto3: `list_managed_schema_arns` (client `clouddirectory`)
- IAM actions: `clouddirectory:ListManagedSchemaArns`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListManagedSchemaArnsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SchemaArn` | string | body | no |  | The response for ListManagedSchemaArns. When this parameter is used, all minor version ARNs for a major version are listed. |
| `NextToken` | string | body | no |  | The pagination token. |
| `MaxResults` | integer | body | no | range 1.. | The maximum number of results to retrieve. |

Response (`ListManagedSchemaArnsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SchemaArns` | list<string> | body |  | The ARNs for all AWS managed schemas. |
| `NextToken` | string | body |  | The pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListObjectAttributes`

- Lists all attributes that are associated with an object.
- HTTP: `POST /amazonclouddirectory/2017-01-11/object/attributes` (success 200)
- CLI: `aws clouddirectory list-object-attributes`
- boto3: `list_object_attributes` (client `clouddirectory`)
- IAM actions: `clouddirectory:ListObjectAttributes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListObjectAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the Directory where the object resides. For more information, see arns. |
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | The reference that identifies the object whose attributes will be listed. |
| `NextToken` | string | body | no |  | The pagination token. |
| `MaxResults` | integer | body | no | range 1.. | The maximum number of items to be retrieved in a single call. This is an approximate number. |
| `ConsistencyLevel` | [ConsistencyLevel](shapes-1.md#consistencylevel) | header `x-amz-consistency-level` | no |  | Represents the manner and timing in which the successful write or update of an object is reflected in a subsequent read operation of that same object. |
| `FacetFilter` | [SchemaFacet](shapes-1.md#schemafacet) | body | no |  | Used to filter the list of object attributes that are associated with a certain facet. |

Response (`ListObjectAttributesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Attributes` | list<[AttributeKeyAndValue](shapes-1.md#attributekeyandvalue)> | body |  | Attributes map that is associated with the object. `AttributeArn` is the key, and attribute value is the value. |
| `NextToken` | string | body |  | The pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`FacetValidationException`](shapes-1.md#facetvalidationexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListObjectAttributes`, lines 8610-8643 of the model file, verbatim): To list object attributes

```json
          {
            "title": "To list object attributes",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY",
              "ObjectReference": {
                "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TW45F26R1HTY2z-stwKBte_Q"
              }
            },
            "output": {
              "Attributes": [
                {
                  "Value": {
                    "BooleanValue": true
                  },
                  "Key": {
                    "SchemaArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY/schema/CloudDirectory/1.0",
                    "FacetName": "INDEX",
                    "Name": "index_is_unique"
                  }
                },
                {
                  "Value": {
                    "StringValue": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY/schema/org/1*Organization*description"
                  },
                  "Key": {
                    "SchemaArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY/schema/CloudDirectory/1.0",
                    "FacetName": "INDEX",
                    "Name": "ordered_indexed_attributes"
                  }
                }
              ]
            }
          }
```

### `ListObjectChildren`

- Returns a paginated list of child objects that are associated with a given object.
- HTTP: `POST /amazonclouddirectory/2017-01-11/object/children` (success 200)
- CLI: `aws clouddirectory list-object-children`
- boto3: `list_object_children` (client `clouddirectory`)
- IAM actions: `clouddirectory:ListObjectChildren`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListObjectChildrenRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the Directory where the object resides. For more information, see arns. |
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | The reference that identifies the object for which child objects are being listed. |
| `NextToken` | string | body | no |  | The pagination token. |
| `MaxResults` | integer | body | no | range 1.. | The maximum number of items to be retrieved in a single call. This is an approximate number. |
| `ConsistencyLevel` | [ConsistencyLevel](shapes-1.md#consistencylevel) | header `x-amz-consistency-level` | no |  | Represents the manner and timing in which the successful write or update of an object is reflected in a subsequent read operation of that same object. |

Response (`ListObjectChildrenResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Children` | map<string, string> | body |  | Children structure, which is a map with key as the `LinkName` and `ObjectIdentifier` as the value. |
| `NextToken` | string | body |  | The pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotNodeException`](shapes-1.md#notnodeexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListObjectChildren`, lines 8768-8782 of the model file, verbatim): To list an objects children

```json
          {
            "title": "To list an objects children",
            "documentation": "",
            "input": {
              "DirectoryArn": "arn:aws:clouddirectory:us-west-2:45132example:directory/AYb8AOV81kHNgdj8mAO3dNY",
              "ObjectReference": {
                "Selector": "$AQGG_ADlfNZBzYHY_JgDt3TWcU7IARvOTeaR09zme1sVsw"
              }
            },
            "output": {
              "Children": {
                "link2": "AQGG_ADlfNZBzYHY_JgDt3TWSvfuEnDqTdmeCuTs6YBNUA"
              }
            }
          }
```

### `ListObjectParentPaths`

- Retrieves all available parent paths for any object type such as node, leaf node, policy node, and index node objects. For more information about objects, see [Directory Structure](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/key_concepts_directorystructure.html).<br>Use this API to evaluate all parents for an object. The call returns all objects from the root of the directory up to the requested object. The API returns the number of paths based on user-defined `MaxResults`, in case there are multiple paths to the parent. The order of the paths and nodes returned is consistent among multiple API calls unless the objects are deleted or moved. Paths not leading to the directory root are ignored from the target object.
- HTTP: `POST /amazonclouddirectory/2017-01-11/object/parentpaths` (success 200)
- CLI: `aws clouddirectory list-object-parent-paths`
- boto3: `list_object_parent_paths` (client `clouddirectory`)
- IAM actions: `clouddirectory:ListObjectParentPaths`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListObjectParentPathsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The ARN of the directory to which the parent path applies. |
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | The reference that identifies the object whose parent paths are listed. |
| `NextToken` | string | body | no |  | The pagination token. |
| `MaxResults` | integer | body | no | range 1.. | The maximum number of items to be retrieved in a single call. This is an approximate number. |

Response (`ListObjectParentPathsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PathToObjectIdentifiersList` | list<[PathToObjectIdentifiers](shapes-1.md#pathtoobjectidentifiers)> | body |  | Returns the path to the `ObjectIdentifiers` that are associated with the directory. |
| `NextToken` | string | body |  | The pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListObjectParents`

- Lists parent objects that are associated with a given object in pagination fashion.
- HTTP: `POST /amazonclouddirectory/2017-01-11/object/parent` (success 200)
- CLI: `aws clouddirectory list-object-parents`
- boto3: `list_object_parents` (client `clouddirectory`)
- IAM actions: `clouddirectory:ListObjectParents`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListObjectParentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the Directory where the object resides. For more information, see arns. |
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | The reference that identifies the object for which parent objects are being listed. |
| `NextToken` | string | body | no |  | The pagination token. |
| `MaxResults` | integer | body | no | range 1.. | The maximum number of items to be retrieved in a single call. This is an approximate number. |
| `ConsistencyLevel` | [ConsistencyLevel](shapes-1.md#consistencylevel) | header `x-amz-consistency-level` | no |  | Represents the manner and timing in which the successful write or update of an object is reflected in a subsequent read operation of that same object. |
| `IncludeAllLinksToEachParent` | boolean | body | no | model default `false` | When set to True, returns all ListObjectParentsResponse$ParentLinks. There could be multiple links between a parent-child pair. |

Response (`ListObjectParentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Parents` | map<string, string> | body |  | The parent structure, which is a map with key as the `ObjectIdentifier` and LinkName as the value. |
| `NextToken` | string | body |  | The pagination token. |
| `ParentLinks` | list<[ObjectIdentifierAndLinkNameTuple](shapes-1.md#objectidentifierandlinknametuple)> | body |  | Returns a list of parent reference and LinkName Tuples. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`CannotListParentOfRootException`](shapes-1.md#cannotlistparentofrootexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListObjectPolicies`

- Returns policies attached to an object in pagination fashion.
- HTTP: `POST /amazonclouddirectory/2017-01-11/object/policy` (success 200)
- CLI: `aws clouddirectory list-object-policies`
- boto3: `list_object_policies` (client `clouddirectory`)
- IAM actions: `clouddirectory:ListObjectPolicies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListObjectPoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the Directory where objects reside. For more information, see arns. |
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | Reference that identifies the object for which policies will be listed. |
| `NextToken` | string | body | no |  | The pagination token. |
| `MaxResults` | integer | body | no | range 1.. | The maximum number of items to be retrieved in a single call. This is an approximate number. |
| `ConsistencyLevel` | [ConsistencyLevel](shapes-1.md#consistencylevel) | header `x-amz-consistency-level` | no |  | Represents the manner and timing in which the successful write or update of an object is reflected in a subsequent read operation of that same object. |

Response (`ListObjectPoliciesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AttachedPolicyIds` | list<string> | body |  | A list of policy `ObjectIdentifiers`, that are attached to the object. |
| `NextToken` | string | body |  | The pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListOutgoingTypedLinks`

- Returns a paginated list of all the outgoing TypedLinkSpecifier information for an object. It also supports filtering by typed link facet and identity attributes. For more information, see [Typed Links](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_links.html#directory_objects_links_typedlink).
- HTTP: `POST /amazonclouddirectory/2017-01-11/typedlink/outgoing` (success 200)
- CLI: `aws clouddirectory list-outgoing-typed-links`
- boto3: `list_outgoing_typed_links` (client `clouddirectory`)
- IAM actions: `clouddirectory:ListOutgoingTypedLinks`

Request (`ListOutgoingTypedLinksRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) of the directory where you want to list the typed links. |
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | A reference that identifies the object whose attributes will be listed. |
| `FilterAttributeRanges` | list<[TypedLinkAttributeRange](shapes-1.md#typedlinkattributerange)> | body | no |  | Provides range filters for multiple attributes. When providing ranges to typed link selection, any inexact ranges must be specified at the end. Any attributes that do not have a range specified are presumed to match the entire range. |
| `FilterTypedLink` | [TypedLinkSchemaAndFacetName](shapes-1.md#typedlinkschemaandfacetname) | body | no |  | Filters are interpreted in the order of the attributes defined on the typed link facet, not the order they are supplied to any API calls. |
| `NextToken` | string | body | no |  | The pagination token. |
| `MaxResults` | integer | body | no | range 1.. | The maximum number of results to retrieve. |
| `ConsistencyLevel` | [ConsistencyLevel](shapes-1.md#consistencylevel) | body | no |  | The consistency level to execute the request at. |

Response (`ListOutgoingTypedLinksResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TypedLinkSpecifiers` | list<[TypedLinkSpecifier](shapes-1.md#typedlinkspecifier)> | body |  | Returns a typed link specifier as output. |
| `NextToken` | string | body |  | The pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`FacetValidationException`](shapes-1.md#facetvalidationexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListPolicyAttachments`

- Returns all of the `ObjectIdentifiers` to which a given policy is attached.
- HTTP: `POST /amazonclouddirectory/2017-01-11/policy/attachment` (success 200)
- CLI: `aws clouddirectory list-policy-attachments`
- boto3: `list_policy_attachments` (client `clouddirectory`)
- IAM actions: `clouddirectory:ListPolicyAttachments`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListPolicyAttachmentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the Directory where objects reside. For more information, see arns. |
| `PolicyReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | The reference that identifies the policy object. |
| `NextToken` | string | body | no |  | The pagination token. |
| `MaxResults` | integer | body | no | range 1.. | The maximum number of items to be retrieved in a single call. This is an approximate number. |
| `ConsistencyLevel` | [ConsistencyLevel](shapes-1.md#consistencylevel) | header `x-amz-consistency-level` | no |  | Represents the manner and timing in which the successful write or update of an object is reflected in a subsequent read operation of that same object. |

Response (`ListPolicyAttachmentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ObjectIdentifiers` | list<string> | body |  | A list of `ObjectIdentifiers` to which the policy is attached. |
| `NextToken` | string | body |  | The pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotPolicyException`](shapes-1.md#notpolicyexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListPublishedSchemaArns`

- Lists the major version families of each published schema. If a major version ARN is provided as `SchemaArn`, the minor version revisions in that family are listed instead.
- HTTP: `POST /amazonclouddirectory/2017-01-11/schema/published` (success 200)
- CLI: `aws clouddirectory list-published-schema-arns`
- boto3: `list_published_schema_arns` (client `clouddirectory`)
- IAM actions: `clouddirectory:ListPublishedSchemaArns`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListPublishedSchemaArnsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SchemaArn` | string | body | no |  | The response for `ListPublishedSchemaArns` when this parameter is used will list all minor version ARNs for a major version. |
| `NextToken` | string | body | no |  | The pagination token. |
| `MaxResults` | integer | body | no | range 1.. | The maximum number of results to retrieve. |

Response (`ListPublishedSchemaArnsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SchemaArns` | list<string> | body |  | The ARNs of published schemas. |
| `NextToken` | string | body |  | The pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTagsForResource`

- Returns tags for a resource. Tagging is currently supported only for directories with a limit of 50 tags per directory. All 50 tags are returned for a given directory with this API call.
- HTTP: `POST /amazonclouddirectory/2017-01-11/tags` (success 200)
- CLI: `aws clouddirectory list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `clouddirectory`)
- IAM actions: `clouddirectory:ListTagsForResource`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the resource. Tagging is only supported for directories. |
| `NextToken` | string | body | no |  | The pagination token. This is for future use. Currently pagination is not supported for tagging. |
| `MaxResults` | integer | body | no | range 50.. | The `MaxResults` parameter sets the maximum number of results returned in a single page. This is for future use and is not supported currently. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | body |  | A list of tag key value pairs that are associated with the response. |
| `NextToken` | string | body |  | The token to use to retrieve the next page of results. This value is null when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidTaggingRequestException`](shapes-1.md#invalidtaggingrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTypedLinkFacetAttributes`

- Returns a paginated list of all attribute definitions for a particular TypedLinkFacet. For more information, see [Typed Links](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_links.html#directory_objects_links_typedlink).
- HTTP: `POST /amazonclouddirectory/2017-01-11/typedlink/facet/attributes` (success 200)
- CLI: `aws clouddirectory list-typed-link-facet-attributes`
- boto3: `list_typed_link_facet_attributes` (client `clouddirectory`)
- IAM actions: `clouddirectory:ListTypedLinkFacetAttributes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListTypedLinkFacetAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SchemaArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the schema. For more information, see arns. |
| `Name` | string | body | yes | pattern `^[a-zA-Z0-9._-]*$` | The unique name of the typed link facet. |
| `NextToken` | string | body | no |  | The pagination token. |
| `MaxResults` | integer | body | no | range 1.. | The maximum number of results to retrieve. |

Response (`ListTypedLinkFacetAttributesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Attributes` | list<[TypedLinkAttributeDefinition](shapes-1.md#typedlinkattributedefinition)> | body |  | An ordered set of attributes associate with the typed link. |
| `NextToken` | string | body |  | The pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`FacetNotFoundException`](shapes-1.md#facetnotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTypedLinkFacetNames`

- Returns a paginated list of `TypedLink` facet names for a particular schema. For more information, see [Typed Links](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_links.html#directory_objects_links_typedlink).
- HTTP: `POST /amazonclouddirectory/2017-01-11/typedlink/facet/list` (success 200)
- CLI: `aws clouddirectory list-typed-link-facet-names`
- boto3: `list_typed_link_facet_names` (client `clouddirectory`)
- IAM actions: `clouddirectory:ListTypedLinkFacetNames`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListTypedLinkFacetNamesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SchemaArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the schema. For more information, see arns. |
| `NextToken` | string | body | no |  | The pagination token. |
| `MaxResults` | integer | body | no | range 1.. | The maximum number of results to retrieve. |

Response (`ListTypedLinkFacetNamesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FacetNames` | list<string> | body |  | The names of typed link facets that exist within the schema. |
| `NextToken` | string | body |  | The pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `LookupPolicy`

- Lists all policies from the root of the Directory to the object specified. If there are no policies present, an empty list is returned. If policies are present, and if some objects don't have the policies attached, it returns the `ObjectIdentifier` for such objects. If policies are present, it returns `ObjectIdentifier`, `policyId`, and `policyType`. Paths that don't lead to the root from the target object are ignored. For more information, see [Policies](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/key_concepts_directory.html#key_concepts_policies).
- HTTP: `POST /amazonclouddirectory/2017-01-11/policy/lookup` (success 200)
- CLI: `aws clouddirectory lookup-policy`
- boto3: `lookup_policy` (client `clouddirectory`)
- IAM actions: `clouddirectory:LookupPolicy`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`LookupPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the Directory. For more information, see arns. |
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | Reference that identifies the object whose policies will be looked up. |
| `NextToken` | string | body | no |  | The token to request the next page of results. |
| `MaxResults` | integer | body | no | range 1.. | The maximum number of items to be retrieved in a single call. This is an approximate number. |

Response (`LookupPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PolicyToPathList` | list<[PolicyToPath](shapes-1.md#policytopath)> | body |  | Provides list of path to policies. Policies contain `PolicyId`, `ObjectIdentifier`, and `PolicyType`. For more information, see [Policies](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/key_concepts_directory.html#key_concepts_policies). |
| `NextToken` | string | body |  | The pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `PublishSchema`

- Publishes a development schema with a major version and a recommended minor version.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/schema/publish` (success 200)
- CLI: `aws clouddirectory publish-schema`
- boto3: `publish_schema` (client `clouddirectory`)
- IAM actions: `clouddirectory:PublishSchema`

Request (`PublishSchemaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DevelopmentSchemaArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the development schema. For more information, see arns. |
| `Version` | string | body | yes | length 1..10; pattern `^[a-zA-Z0-9._-]*$` | The major version under which the schema will be published. Schemas have both a major and minor version associated with them. |
| `MinorVersion` | string | body | no | length 1..10; pattern `^[a-zA-Z0-9._-]*$` | The minor version under which the schema will be published. This parameter is recommended. Schemas have both a major and minor version associated with them. |
| `Name` | string | body | no | length 1..32; pattern `^[a-zA-Z0-9._-]*$` | The new name under which the schema will be published. If this is not provided, the development schema is considered. |

Response (`PublishSchemaResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PublishedSchemaArn` | string | body |  | The ARN that is associated with the published schema. For more information, see arns. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`SchemaAlreadyPublishedException`](shapes-1.md#schemaalreadypublishedexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutSchemaFromJson`

- Allows a schema to be updated using JSON upload. Only available for development schemas. See [JSON Schema Format](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/schemas_jsonformat.html#schemas_json) for more information.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/schema/json` (success 200)
- CLI: `aws clouddirectory put-schema-from-json`
- boto3: `put_schema_from_json` (client `clouddirectory`)
- IAM actions: `clouddirectory:PutSchemaFromJson`

Request (`PutSchemaFromJsonRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SchemaArn` | string | header `x-amz-data-partition` | yes |  | The ARN of the schema to update. |
| `Document` | string | body | yes |  | The replacement JSON schema. |

Response (`PutSchemaFromJsonResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The ARN of the schema to update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidRuleException`](shapes-1.md#invalidruleexception), [`InvalidSchemaDocException`](shapes-1.md#invalidschemadocexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `RemoveFacetFromObject`

- Removes the specified facet from the specified object.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/object/facets/delete` (success 200)
- CLI: `aws clouddirectory remove-facet-from-object`
- boto3: `remove_facet_from_object` (client `clouddirectory`)
- IAM actions: `clouddirectory:RemoveFacetFromObject`

Request (`RemoveFacetFromObjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The ARN of the directory in which the object resides. |
| `SchemaFacet` | [SchemaFacet](shapes-1.md#schemafacet) | body | yes |  | The facet to remove. See SchemaFacet for details. |
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | A reference to the object to remove the facet from. |

Response (`RemoveFacetFromObjectResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`FacetValidationException`](shapes-1.md#facetvalidationexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `TagResource`

- An API operation for adding tags to a resource.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/tags/add` (success 200)
- CLI: `aws clouddirectory tag-resource`
- boto3: `tag_resource` (client `clouddirectory`)
- IAM actions: `clouddirectory:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the resource. Tagging is only supported for directories. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | yes |  | A list of tag key-value pairs. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidTaggingRequestException`](shapes-1.md#invalidtaggingrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `UntagResource`

- An API operation for removing tags from a resource.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/tags/remove` (success 200)
- CLI: `aws clouddirectory untag-resource`
- boto3: `untag_resource` (client `clouddirectory`)
- IAM actions: `clouddirectory:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the resource. Tagging is only supported for directories. |
| `TagKeys` | list<string> | body | yes |  | Keys of the tag that need to be removed from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidTaggingRequestException`](shapes-1.md#invalidtaggingrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateFacet`

- Does the following:<br>- Adds new `Attributes`, `Rules`, or `ObjectTypes`.<br>- Updates existing `Attributes`, `Rules`, or `ObjectTypes`.<br>- Deletes existing `Attributes`, `Rules`, or `ObjectTypes`.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/facet` (success 200)
- CLI: `aws clouddirectory update-facet`
- boto3: `update_facet` (client `clouddirectory`)
- IAM actions: `clouddirectory:UpdateFacet`

Request (`UpdateFacetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SchemaArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the Facet. For more information, see arns. |
| `Name` | string | body | yes | length 1..64; pattern `^[a-zA-Z0-9._-]*$` | The name of the facet. |
| `AttributeUpdates` | list<[FacetAttributeUpdate](shapes-1.md#facetattributeupdate)> | body | no |  | List of attributes that need to be updated in a given schema Facet. Each attribute is followed by `AttributeAction`, which specifies the type of update operation to perform. |
| `ObjectType` | [ObjectType](shapes-1.md#objecttype) | body | no |  | The object type that is associated with the facet. See CreateFacetRequest$ObjectType for more details. |

Response (`UpdateFacetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`FacetNotFoundException`](shapes-1.md#facetnotfoundexception), [`FacetValidationException`](shapes-1.md#facetvalidationexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidFacetUpdateException`](shapes-1.md#invalidfacetupdateexception), [`InvalidRuleException`](shapes-1.md#invalidruleexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateLinkAttributes`

- Updates a given typed link’s attributes. Attributes to be updated must not contribute to the typed link’s identity, as defined by its `IdentityAttributeOrder`.
- HTTP: `POST /amazonclouddirectory/2017-01-11/typedlink/attributes/update` (success 200)
- CLI: `aws clouddirectory update-link-attributes`
- boto3: `update_link_attributes` (client `clouddirectory`)
- IAM actions: `clouddirectory:UpdateLinkAttributes`

Request (`UpdateLinkAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the Directory where the updated typed link resides. For more information, see arns or [Typed Links](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_links.html#directory_objects_links_typedlink). |
| `TypedLinkSpecifier` | [TypedLinkSpecifier](shapes-1.md#typedlinkspecifier) | body | yes |  | Allows a typed link specifier to be accepted as input. |
| `AttributeUpdates` | list<[LinkAttributeUpdate](shapes-1.md#linkattributeupdate)> | body | yes |  | The attributes update structure. |

Response (`UpdateLinkAttributesResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`FacetValidationException`](shapes-1.md#facetvalidationexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateObjectAttributes`

- Updates a given object's attributes.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/object/update` (success 200)
- CLI: `aws clouddirectory update-object-attributes`
- boto3: `update_object_attributes` (client `clouddirectory`)
- IAM actions: `clouddirectory:UpdateObjectAttributes`

Request (`UpdateObjectAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the Directory where the object resides. For more information, see arns. |
| `ObjectReference` | [ObjectReference](shapes-1.md#objectreference) | body | yes |  | The reference that identifies the object. |
| `AttributeUpdates` | list<[ObjectAttributeUpdate](shapes-1.md#objectattributeupdate)> | body | yes |  | The attributes update structure. |

Response (`UpdateObjectAttributesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ObjectIdentifier` | string | body |  | The `ObjectIdentifier` of the updated object. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryNotEnabledException`](shapes-1.md#directorynotenabledexception), [`FacetValidationException`](shapes-1.md#facetvalidationexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`LinkNameAlreadyInUseException`](shapes-1.md#linknamealreadyinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateSchema`

- Updates the schema name with a new name. Only development schema names can be updated.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/schema/update` (success 200)
- CLI: `aws clouddirectory update-schema`
- boto3: `update_schema` (client `clouddirectory`)
- IAM actions: `clouddirectory:UpdateSchema`

Request (`UpdateSchemaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SchemaArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) of the development schema. For more information, see arns. |
| `Name` | string | body | yes | length 1..32; pattern `^[a-zA-Z0-9._-]*$` | The name of the schema. |

Response (`UpdateSchemaResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SchemaArn` | string | body |  | The ARN that is associated with the updated schema. For more information, see arns. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateTypedLinkFacet`

- Updates a TypedLinkFacet. For more information, see [Typed Links](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_links.html#directory_objects_links_typedlink).
- HTTP: `PUT /amazonclouddirectory/2017-01-11/typedlink/facet` (success 200)
- CLI: `aws clouddirectory update-typed-link-facet`
- boto3: `update_typed_link_facet` (client `clouddirectory`)
- IAM actions: `clouddirectory:UpdateTypedLinkFacet`

Request (`UpdateTypedLinkFacetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SchemaArn` | string | header `x-amz-data-partition` | yes |  | The Amazon Resource Name (ARN) that is associated with the schema. For more information, see arns. |
| `Name` | string | body | yes | pattern `^[a-zA-Z0-9._-]*$` | The unique name of the typed link facet. |
| `AttributeUpdates` | list<[TypedLinkFacetAttributeUpdate](shapes-2.md#typedlinkfacetattributeupdate)> | body | yes |  | Attributes update structure. |
| `IdentityAttributeOrder` | list<string> | body | yes |  | The order of identity attributes for the facet, from most significant to least significant. The ability to filter typed links considers the order that the attributes are defined on the typed link facet. When providing ranges to a typed link selection, any inexact ranges must be specified at the end. Any attributes that do not have a range specified are presumed to match the entire range. Filters are interpreted in the order of the attributes on the typed link facet, not the order in which they are supplied to any API calls. For more information about identity attributes, see [Typed Links](https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_links.html#directory_objects_links_typedlink). |

Response (`UpdateTypedLinkFacetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`FacetNotFoundException`](shapes-1.md#facetnotfoundexception), [`FacetValidationException`](shapes-1.md#facetvalidationexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidFacetUpdateException`](shapes-1.md#invalidfacetupdateexception), [`InvalidRuleException`](shapes-1.md#invalidruleexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpgradeAppliedSchema`

- Upgrades a single directory in-place using the `PublishedSchemaArn` with schema updates found in `MinorVersion`. Backwards-compatible minor version upgrades are instantaneously available for readers on all objects in the directory. Note: This is a synchronous API call and upgrades only one schema on a given directory per call. To upgrade multiple directories from one schema, you would need to call this API on each directory.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/schema/upgradeapplied` (success 200)
- CLI: `aws clouddirectory upgrade-applied-schema`
- boto3: `upgrade_applied_schema` (client `clouddirectory`)
- IAM actions: `clouddirectory:UpgradeAppliedSchema`

Request (`UpgradeAppliedSchemaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PublishedSchemaArn` | string | body | yes |  | The revision of the published schema to upgrade the directory to. |
| `DirectoryArn` | string | body | yes |  | The ARN for the directory to which the upgraded schema will be applied. |
| `DryRun` | boolean | body | no | model default `false` | Used for testing whether the major version schemas are backward compatible or not. If schema compatibility fails, an exception would be thrown else the call would succeed but no changes will be saved. This parameter is optional. |

Response (`UpgradeAppliedSchemaResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UpgradedSchemaArn` | string | body |  | The ARN of the upgraded schema that is returned as part of the response. |
| `DirectoryArn` | string | body |  | The ARN of the directory that is returned as part of the response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IncompatibleSchemaException`](shapes-1.md#incompatibleschemaexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidAttachmentException`](shapes-1.md#invalidattachmentexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`SchemaAlreadyExistsException`](shapes-1.md#schemaalreadyexistsexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpgradePublishedSchema`

- Upgrades a published schema under a new minor version revision using the current contents of `DevelopmentSchemaArn`.
- HTTP: `PUT /amazonclouddirectory/2017-01-11/schema/upgradepublished` (success 200)
- CLI: `aws clouddirectory upgrade-published-schema`
- boto3: `upgrade_published_schema` (client `clouddirectory`)
- IAM actions: `clouddirectory:UpgradePublishedSchema`

Request (`UpgradePublishedSchemaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DevelopmentSchemaArn` | string | body | yes |  | The ARN of the development schema with the changes used for the upgrade. |
| `PublishedSchemaArn` | string | body | yes |  | The ARN of the published schema to be upgraded. |
| `MinorVersion` | string | body | yes | length 1..10; pattern `^[a-zA-Z0-9._-]*$` | Identifies the minor version of the published schema that will be created. This parameter is NOT optional. |
| `DryRun` | boolean | body | no | model default `false` | Used for testing whether the Development schema provided is backwards compatible, or not, with the publish schema provided by the user to be upgraded. If schema compatibility fails, an exception would be thrown else the call would succeed. This parameter is optional and defaults to false. |

Response (`UpgradePublishedSchemaResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UpgradedSchemaArn` | string | body |  | The ARN of the upgraded schema that is returned as part of the response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IncompatibleSchemaException`](shapes-1.md#incompatibleschemaexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidAttachmentException`](shapes-1.md#invalidattachmentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Availability: the model description of the service `AmazonCloudDirectory_20170111` says "Amazon Cloud Directory is no longer open to new customers and will reach end of support on July 24, 2027. For alternatives to Amazon Cloud Directory, explore [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) and [Amazon Neptune](https://aws.amazon.com/neptune/). If you need help choosing the right alternative for your use case, or for any other questions, contact [AWS Support](https://aws.amazon.com/support/).".
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/clouddirectory/service/2017-01-11/clouddirectory-2017-01-11.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_clouddirectory.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/clouddirectory/2017-01-11/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/clouddirectory/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
