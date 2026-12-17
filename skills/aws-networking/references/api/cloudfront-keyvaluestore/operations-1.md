---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudfront-keyvaluestore/service/2022-07-26/cloudfront-keyvaluestore-2022-07-26.json
---

# Amazon CloudFront KeyValueStore operations (cloudfront-keyvaluestore)

## Signature / Usage

Operations of `cloudfront-keyvaluestore` (sdkId `CloudFront KeyValueStore`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DeleteKey`

- Deletes the key-value pair specified by the key.
- HTTP: `DELETE /key-value-stores/{KvsARN}/keys/{Key}` (success 200)
- CLI: `aws cloudfront-keyvaluestore delete-key`
- boto3: `delete_key` (client `cloudfront-keyvaluestore`)
- IAM actions: `cloudfront-keyvaluestore:DeleteKey`
- Idempotent

Request (`DeleteKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `KvsARN` | string | uri | yes | length 1..2048 | The Amazon Resource Name (ARN) of the key value store. |
| `Key` | string | uri | yes | length 1..1024 | The key to delete. |
| `IfMatch` | string | header `If-Match` | yes |  | The current version (`ETag`) of the key value store that you are deleting keys from, which you can get by using the `DescribeKeyValueStore` API operation. |

Response (`DeleteKeyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ItemCount` | integer | body |  | Number of key-value pairs in the key value store after the successful delete. |
| `TotalSizeInBytes` | long | body |  | Total size of the key value store after the successful delete, in bytes. |
| `ETag` | string | header `ETag` |  | The current version identifier of the key value store after the successful delete. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteKey`, lines 1675-1687 of the model file, verbatim): Delete 'key1' from the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58'

```json
          {
            "title": "Delete 'key1' from the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58'",
            "input": {
              "Key": "key1",
              "KvsARN": "arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58",
              "IfMatch": "KV0AB12C3DEF456"
            },
            "output": {
              "ETag": "KV7XY89Z0ABC012",
              "ItemCount": 3,
              "TotalSizeInBytes": 5
            }
          }
```

### `DescribeKeyValueStore`

- Returns metadata information about the key value store.
- HTTP: `GET /key-value-stores/{KvsARN}` (success 200)
- CLI: `aws cloudfront-keyvaluestore describe-key-value-store`
- boto3: `describe_key_value_store` (client `cloudfront-keyvaluestore`)
- IAM actions: `cloudfront-keyvaluestore:DescribeKeyValueStore`
- Read-only

Request (`DescribeKeyValueStoreRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `KvsARN` | string | uri | yes | length 1..2048 | The Amazon Resource Name (ARN) of the key value store. |

Response (`DescribeKeyValueStoreResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ItemCount` | integer | body |  | Number of key-value pairs in the key value store. |
| `TotalSizeInBytes` | long | body |  | Total size of the key value store in bytes. |
| `KvsARN` | string | body | length 1..2048 | The Amazon Resource Name (ARN) of the key value store. |
| `Created` | timestamp | body |  | Date and time when the key value store was created. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the key value store. |
| `LastModified` | timestamp | body |  | Date and time when the key-value pairs in the key value store was last modified. |
| `Status` | string | body |  | The current status of the key value store. |
| `FailureReason` | string | body |  | The reason why the key value store wasn't created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DescribeKeyValueStore`, lines 1812-1827 of the model file, verbatim): Describe the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58'

```json
          {
            "title": "Describe the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58'",
            "input": {
              "KvsARN": "arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58"
            },
            "output": {
              "ETag": "KV7XY89Z0ABC012",
              "ItemCount": 0,
              "TotalSizeInBytes": 0,
              "KvsARN": "arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58",
              "Created": "2023-11-01T22:18:46Z",
              "LastModified": "2023-11-01T14:28:17Z",
              "Status": "IMPORT_FAILURE",
              "FailureReason": "Datasource size exceeds the allowed limit"
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeKeyValueStore`, lines 1828-1842 of the model file, verbatim): Describe the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-1234a9d35678'

```json
          {
            "title": "Describe the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-1234a9d35678'",
            "input": {
              "KvsARN": "arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-1234a9d35678"
            },
            "output": {
              "ETag": "KV7XY89Z0ABC012",
              "ItemCount": 4,
              "TotalSizeInBytes": 15,
              "KvsARN": "arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-1234a9d35678",
              "Created": "2023-11-01T22:18:46Z",
              "LastModified": "2023-11-01T14:28:17Z",
              "Status": "READY"
            }
          }
```

### `GetKey`

- Returns a key-value pair.
- HTTP: `GET /key-value-stores/{KvsARN}/keys/{Key}` (success 200)
- CLI: `aws cloudfront-keyvaluestore get-key`
- boto3: `get_key` (client `cloudfront-keyvaluestore`)
- IAM actions: `cloudfront-keyvaluestore:GetKey`
- Read-only

Request (`GetKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `KvsARN` | string | uri | yes | length 1..2048 | The Amazon Resource Name (ARN) of the key value store. |
| `Key` | string | uri | yes | length 1..1024 | The key to get. |

Response (`GetKeyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | body | length 1..1024 | The key of the key-value pair. |
| `Value` | string | body | sensitive | The value of the key-value pair. |
| `ItemCount` | integer | body |  | Number of key-value pairs in the key value store. |
| `TotalSizeInBytes` | long | body |  | Total size of the key value store in bytes. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetKey`, lines 1962-1974 of the model file, verbatim): Get 'key1' from the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58'

```json
          {
            "title": "Get 'key1' from the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58'",
            "input": {
              "Key": "key1",
              "KvsARN": "arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58"
            },
            "output": {
              "Key": "key1",
              "Value": "value1",
              "ItemCount": 4,
              "TotalSizeInBytes": 15
            }
          }
```

### `ListKeys`

- Returns a list of key-value pairs.
- HTTP: `GET /key-value-stores/{KvsARN}/keys` (success 200)
- CLI: `aws cloudfront-keyvaluestore list-keys`
- boto3: `list_keys` (client `cloudfront-keyvaluestore`)
- IAM actions: `cloudfront-keyvaluestore:ListKeys`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Items`
- Read-only

Request (`ListKeysRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `KvsARN` | string | uri | yes | length 1..2048 | The Amazon Resource Name (ARN) of the key value store. |
| `NextToken` | string | query `NextToken` | no |  | If `nextToken` is returned in the response, there are more results available. Make the next call using the returned token to retrieve the next page. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..50; model default `10` | Maximum number of results that are returned per call. The default is 10 and maximum allowed page is 50. |

Response (`ListKeysResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | If `nextToken` is returned in the response, there are more results available. Make the next call using the returned token to retrieve the next page. |
| `Items` | list<[ListKeysResponseListItem](shapes-1.md#listkeysresponselistitem)> | body |  | The key-value pairs. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutKey`

- Creates a new key-value pair or replaces the value of an existing key.
- HTTP: `PUT /key-value-stores/{KvsARN}/keys/{Key}` (success 200)
- CLI: `aws cloudfront-keyvaluestore put-key`
- boto3: `put_key` (client `cloudfront-keyvaluestore`)
- IAM actions: `cloudfront-keyvaluestore:PutKey`
- Idempotent

Request (`PutKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Key` | string | uri | yes | length 1..1024 | The key to put. |
| `Value` | string | body | yes | sensitive | The value to put. |
| `KvsARN` | string | uri | yes | length 1..2048 | The Amazon Resource Name (ARN) of the key value store. |
| `IfMatch` | string | header `If-Match` | yes |  | The current version (`ETag`) of the key value store that you are putting keys into, which you can get by using the `DescribeKeyValueStore` API operation. |

Response (`PutKeyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ItemCount` | integer | body |  | Number of key-value pairs in the key value store after the successful put. |
| `TotalSizeInBytes` | long | body |  | Total size of the key value store after the successful put, in bytes. |
| `ETag` | string | header `ETag` |  | The current version identifier of the key value store after the successful put. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `PutKey`, lines 2288-2301 of the model file, verbatim): Put 'key1' with 'value1' into the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58'

```json
          {
            "title": "Put 'key1' with 'value1' into the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58'",
            "input": {
              "Key": "key1",
              "Value": "value1",
              "KvsARN": "arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58",
              "IfMatch": "KV0AB12C3DEF456"
            },
            "output": {
              "ETag": "KV7XY89Z0ABC012",
              "ItemCount": 4,
              "TotalSizeInBytes": 15
            }
          }
```

### `UpdateKeys`

- Puts or deletes multiple key-value pairs in a single, all-or-nothing operation.
- HTTP: `POST /key-value-stores/{KvsARN}/keys` (success 200)
- CLI: `aws cloudfront-keyvaluestore update-keys`
- boto3: `update_keys` (client `cloudfront-keyvaluestore`)
- IAM actions: `cloudfront-keyvaluestore:UpdateKeys`
- Idempotent

Request (`UpdateKeysRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `KvsARN` | string | uri | yes | length 1..2048 | The Amazon Resource Name (ARN) of the key value store. |
| `IfMatch` | string | header `If-Match` | yes |  | The current version (`ETag`) of the key value store that you are updating keys of, which you can get by using the `DescribeKeyValueStore` API operation. |
| `Puts` | list<[PutKeyRequestListItem](shapes-1.md#putkeyrequestlistitem)> | body | no |  | List of key-value pairs to put. |
| `Deletes` | list<[DeleteKeyRequestListItem](shapes-1.md#deletekeyrequestlistitem)> | body | no |  | List of keys to delete. |

Response (`UpdateKeysResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ItemCount` | integer | body |  | Number of key-value pairs in the key value store after the successful update. |
| `TotalSizeInBytes` | long | body |  | Total size of the key value store after the successful update, in bytes. |
| `ETag` | string | header `ETag` |  | The current version identifier of the key value store after the successful update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateKeys`, lines 2473-2494 of the model file, verbatim): Put 2 keys into the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58'

```json
          {
            "title": "Put 2 keys into the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58'",
            "input": {
              "KvsARN": "arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58",
              "IfMatch": "KV0AB12C3DEF456",
              "Puts": [
                {
                  "Key": "key1",
                  "Value": "value1"
                },
                {
                  "Key": "key2",
                  "Value": "value2"
                }
              ]
            },
            "output": {
              "ETag": "KV7XY89Z0ABC012",
              "ItemCount": 4,
              "TotalSizeInBytes": 15
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdateKeys`, lines 2495-2514 of the model file, verbatim): Delete 2 keys from the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58'

```json
          {
            "title": "Delete 2 keys from the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58'",
            "input": {
              "KvsARN": "arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58",
              "IfMatch": "KV0AB12C3DEF456",
              "Deletes": [
                {
                  "Key": "key1"
                },
                {
                  "Key": "key2"
                }
              ]
            },
            "output": {
              "ETag": "KV7XY89Z0ABC012",
              "ItemCount": 4,
              "TotalSizeInBytes": 15
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdateKeys`, lines 2515-2544 of the model file, verbatim): Put 2 keys into and delete 1 key from the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58'

```json
          {
            "title": "Put 2 keys into and delete 1 key from the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58'",
            "input": {
              "KvsARN": "arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58",
              "IfMatch": "KV0AB12C3DEF456",
              "Puts": [
                {
                  "Key": "key1",
                  "Value": "value1"
                },
                {
                  "Key": "key2",
                  "Value": "value2"
                }
              ],
              "Deletes": [
                {
                  "Key": "key3"
                },
                {
                  "Key": "key4"
                }
              ]
            },
            "output": {
              "ETag": "KV7XY89Z0ABC012",
              "ItemCount": 4,
              "TotalSizeInBytes": 15
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudfront-keyvaluestore/service/2022-07-26/cloudfront-keyvaluestore-2022-07-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudfront-keyvaluestore.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cloudfront-keyvaluestore/2022-07-26/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 2 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudfront-keyvaluestore/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
