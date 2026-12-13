---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ebs/service/2019-11-02/ebs-2019-11-02.json
---

# Amazon Elastic Block Store operations (ebs)

## Signature / Usage

Operations of `ebs` (sdkId `EBS`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CompleteSnapshot`, built from the `smithy.api#http` trait; no values or body.

```http
POST /snapshots/completion/{SnapshotId} HTTP/1.1
```

## Options / Props

### `CompleteSnapshot`

- Seals and completes the snapshot after all of the required blocks of data have been written to it. Completing the snapshot changes the status to `completed`. You cannot write new blocks to a snapshot after it has been completed.<br>Note:<br>You should always retry requests that receive server (`5xx`) error responses, and `ThrottlingException` and `RequestThrottledException` client error responses. For more information see [Error retries](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/error-retries.html) in the Amazon Elastic Compute Cloud User Guide.
- HTTP: `POST /snapshots/completion/{SnapshotId}` (success 202)
- CLI: `aws ebs complete-snapshot`
- boto3: `complete_snapshot` (client `ebs`)
- IAM actions: `ebs:CompleteSnapshot`

Request (`CompleteSnapshotRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SnapshotId` | string | uri | yes | length 1..64; pattern `^snap-[0-9a-f]+$` | The ID of the snapshot. |
| `ChangedBlocksCount` | integer | header `x-amz-ChangedBlocksCount` | yes | range 0.. | The number of blocks that were written to the snapshot. |
| `Checksum` | string | header `x-amz-Checksum` | no | length 0..64; pattern `^[A-Za-z0-9+/=]+$` | An aggregated Base-64 SHA256 checksum based on the checksums of each written block.<br>To generate the aggregated checksum using the linear aggregation method, arrange the checksums for each written block in ascending order of their block index, concatenate them to form a single string, and then generate the checksum on the entire string using the SHA256 algorithm. |
| `ChecksumAlgorithm` | [ChecksumAlgorithm](shapes-1.md#checksumalgorithm) | header `x-amz-Checksum-Algorithm` | no | length 0..32; pattern `^[A-Za-z0-9]+$` | The algorithm used to generate the checksum. Currently, the only supported algorithm is `SHA256`. |
| `ChecksumAggregationMethod` | [ChecksumAggregationMethod](shapes-1.md#checksumaggregationmethod) | header `x-amz-Checksum-Aggregation-Method` | no | length 0..32; pattern `^[A-Za-z0-9]+$` | The aggregation method used to generate the checksum. Currently, the only supported aggregation method is `LINEAR`. |

Response (`CompleteSnapshotResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [Status](shapes-1.md#status) | body | length 0..32 | The status of the snapshot. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`RequestThrottledException`](shapes-1.md#requestthrottledexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetSnapshotBlock`

- Returns the data in a block in an Amazon Elastic Block Store snapshot.<br>Note:<br>You should always retry requests that receive server (`5xx`) error responses, and `ThrottlingException` and `RequestThrottledException` client error responses. For more information see [Error retries](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/error-retries.html) in the Amazon Elastic Compute Cloud User Guide.
- HTTP: `GET /snapshots/{SnapshotId}/blocks/{BlockIndex}` (success 200)
- CLI: `aws ebs get-snapshot-block`
- boto3: `get_snapshot_block` (client `ebs`)
- IAM actions: `ebs:GetSnapshotBlock`

Request (`GetSnapshotBlockRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SnapshotId` | string | uri | yes | length 1..64; pattern `^snap-[0-9a-f]+$` | The ID of the snapshot containing the block from which to get data.<br>Important:<br>If the specified snapshot is encrypted, you must have permission to use the KMS key that was used to encrypt the snapshot. For more information, see [Using encryption](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebsapis-using-encryption.html) in the Amazon Elastic Compute Cloud User Guide. |
| `BlockIndex` | integer | uri | yes | range 0.. | The block index of the block in which to read the data. A block index is a logical index in units of `512` KiB blocks. To identify the block index, divide the logical offset of the data in the logical volume by the block size (logical offset of data/`524288`). The logical offset of the data must be `512` KiB aligned. |
| `BlockToken` | string | query `blockToken` | yes | length 0..256; pattern `^[A-Za-z0-9+/=]+$` | The block token of the block from which to get data. You can obtain the `BlockToken` by running the `ListChangedBlocks` or `ListSnapshotBlocks` operations. |

Response (`GetSnapshotBlockResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataLength` | integer | header `x-amz-Data-Length` |  | The size of the data in the block. |
| `BlockData` | blob | payload | model default `""`; sensitive | The data content of the block. |
| `Checksum` | string | header `x-amz-Checksum` | length 0..64; pattern `^[A-Za-z0-9+/=]+$` | The checksum generated for the block, which is Base64 encoded. |
| `ChecksumAlgorithm` | [ChecksumAlgorithm](shapes-1.md#checksumalgorithm) | header `x-amz-Checksum-Algorithm` | length 0..32; pattern `^[A-Za-z0-9]+$` | The algorithm used to generate the checksum for the block, such as SHA256. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`RequestThrottledException`](shapes-1.md#requestthrottledexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListChangedBlocks`

- Returns information about the blocks that are different between two Amazon Elastic Block Store snapshots of the same volume/snapshot lineage.<br>Note:<br>You should always retry requests that receive server (`5xx`) error responses, and `ThrottlingException` and `RequestThrottledException` client error responses. For more information see [Error retries](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/error-retries.html) in the Amazon Elastic Compute Cloud User Guide.
- HTTP: `GET /snapshots/{SecondSnapshotId}/changedblocks` (success 200)
- CLI: `aws ebs list-changed-blocks`
- boto3: `list_changed_blocks` (client `ebs`)
- IAM actions: `ebs:ListChangedBlocks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListChangedBlocksRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FirstSnapshotId` | string | query `firstSnapshotId` | no | length 1..64; pattern `^snap-[0-9a-f]+$` | The ID of the first snapshot to use for the comparison.<br>Important:<br>The `FirstSnapshotID` parameter must be specified with a `SecondSnapshotId` parameter; otherwise, an error occurs. |
| `SecondSnapshotId` | string | uri | yes | length 1..64; pattern `^snap-[0-9a-f]+$` | The ID of the second snapshot to use for the comparison.<br>Important:<br>The `SecondSnapshotId` parameter must be specified with a `FirstSnapshotID` parameter; otherwise, an error occurs. |
| `NextToken` | string | query `pageToken` | no | length 0..256; pattern `^[A-Za-z0-9+/=]+$` | The token to request the next page of results.<br>If you specify NextToken, then StartingBlockIndex is ignored. |
| `MaxResults` | integer | query `maxResults` | no | range 100..10000 | The maximum number of blocks to be returned by the request.<br>Even if additional blocks can be retrieved from the snapshot, the request can return less blocks than MaxResults or an empty array of blocks.<br>To retrieve the next set of blocks from the snapshot, make another request with the returned NextToken value. The value of NextToken is `null` when there are no more blocks to return. |
| `StartingBlockIndex` | integer | query `startingBlockIndex` | no | range 0.. | The block index from which the comparison should start.<br>The list in the response will start from this block index or the next valid block index in the snapshots.<br>If you specify NextToken, then StartingBlockIndex is ignored. |

Response (`ListChangedBlocksResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChangedBlocks` | list<[ChangedBlock](shapes-1.md#changedblock)> | body |  | An array of objects containing information about the changed blocks. |
| `ExpiryTime` | timestamp | body |  | The time when the `BlockToken` expires. |
| `VolumeSize` | long | body | range 1.. | The size of the volume in GB. |
| `BlockSize` | integer | body |  | The size of the blocks in the snapshot, in bytes. |
| `NextToken` | string | body | length 0..256; pattern `^[A-Za-z0-9+/=]+$` | The token to use to retrieve the next page of results. This value is null when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`RequestThrottledException`](shapes-1.md#requestthrottledexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSnapshotBlocks`

- Returns information about the blocks in an Amazon Elastic Block Store snapshot.<br>Note:<br>You should always retry requests that receive server (`5xx`) error responses, and `ThrottlingException` and `RequestThrottledException` client error responses. For more information see [Error retries](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/error-retries.html) in the Amazon Elastic Compute Cloud User Guide.
- HTTP: `GET /snapshots/{SnapshotId}/blocks` (success 200)
- CLI: `aws ebs list-snapshot-blocks`
- boto3: `list_snapshot_blocks` (client `ebs`)
- IAM actions: `ebs:ListSnapshotBlocks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListSnapshotBlocksRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SnapshotId` | string | uri | yes | length 1..64; pattern `^snap-[0-9a-f]+$` | The ID of the snapshot from which to get block indexes and block tokens. |
| `NextToken` | string | query `pageToken` | no | length 0..256; pattern `^[A-Za-z0-9+/=]+$` | The token to request the next page of results.<br>If you specify NextToken, then StartingBlockIndex is ignored. |
| `MaxResults` | integer | query `maxResults` | no | range 100..10000 | The maximum number of blocks to be returned by the request.<br>Even if additional blocks can be retrieved from the snapshot, the request can return less blocks than MaxResults or an empty array of blocks.<br>To retrieve the next set of blocks from the snapshot, make another request with the returned NextToken value. The value of NextToken is `null` when there are no more blocks to return. |
| `StartingBlockIndex` | integer | query `startingBlockIndex` | no | range 0.. | The block index from which the list should start. The list in the response will start from this block index or the next valid block index in the snapshot.<br>If you specify NextToken, then StartingBlockIndex is ignored. |

Response (`ListSnapshotBlocksResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Blocks` | list<[Block](shapes-1.md#block)> | body | sensitive | An array of objects containing information about the blocks. |
| `ExpiryTime` | timestamp | body |  | The time when the `BlockToken` expires. |
| `VolumeSize` | long | body | range 1.. | The size of the volume in GB. |
| `BlockSize` | integer | body |  | The size of the blocks in the snapshot, in bytes. |
| `NextToken` | string | body | length 0..256; pattern `^[A-Za-z0-9+/=]+$` | The token to use to retrieve the next page of results. This value is null when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`RequestThrottledException`](shapes-1.md#requestthrottledexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutSnapshotBlock`

- Writes a block of data to a snapshot. If the specified block contains data, the existing data is overwritten. The target snapshot must be in the `pending` state.<br>Data written to a snapshot must be aligned with 512-KiB sectors.<br>Note:<br>You should always retry requests that receive server (`5xx`) error responses, and `ThrottlingException` and `RequestThrottledException` client error responses. For more information see [Error retries](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/error-retries.html) in the Amazon Elastic Compute Cloud User Guide.
- HTTP: `PUT /snapshots/{SnapshotId}/blocks/{BlockIndex}` (success 201)
- CLI: `aws ebs put-snapshot-block`
- boto3: `put_snapshot_block` (client `ebs`)
- IAM actions: `ebs:PutSnapshotBlock`

Request (`PutSnapshotBlockRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SnapshotId` | string | uri | yes | length 1..64; pattern `^snap-[0-9a-f]+$` | The ID of the snapshot.<br>Important:<br>If the specified snapshot is encrypted, you must have permission to use the KMS key that was used to encrypt the snapshot. For more information, see [Using encryption](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebsapis-using-encryption.html) in the Amazon Elastic Compute Cloud User Guide.. |
| `BlockIndex` | integer | uri | yes | range 0.. | The block index of the block in which to write the data. A block index is a logical index in units of `512` KiB blocks. To identify the block index, divide the logical offset of the data in the logical volume by the block size (logical offset of data/`524288`). The logical offset of the data must be `512` KiB aligned. |
| `BlockData` | blob | payload | yes | sensitive | The data to write to the block.<br>The block data is not signed as part of the Signature Version 4 signing process. As a result, you must generate and provide a Base64-encoded SHA256 checksum for the block data using the x-amz-Checksum header. Also, you must specify the checksum algorithm using the x-amz-Checksum-Algorithm header. The checksum that you provide is part of the Signature Version 4 signing process. It is validated against a checksum generated by Amazon EBS to ensure the validity and authenticity of the data. If the checksums do not correspond, the request fails. For more information, see [Using checksums with the EBS direct APIs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebs-accessing-snapshot.html#ebsapis-using-checksums) in the Amazon Elastic Compute Cloud User Guide. |
| `DataLength` | integer | header `x-amz-Data-Length` | yes |  | The size of the data to write to the block, in bytes. Currently, the only supported size is `524288` bytes.<br>Valid values: `524288` |
| `Progress` | integer | header `x-amz-Progress` | no | range 0..100 | The progress of the write process, as a percentage. |
| `Checksum` | string | header `x-amz-Checksum` | yes | length 0..64; pattern `^[A-Za-z0-9+/=]+$` | A Base64-encoded SHA256 checksum of the data. Only SHA256 checksums are supported. |
| `ChecksumAlgorithm` | [ChecksumAlgorithm](shapes-1.md#checksumalgorithm) | header `x-amz-Checksum-Algorithm` | yes | length 0..32; pattern `^[A-Za-z0-9]+$` | The algorithm used to generate the checksum. Currently, the only supported algorithm is `SHA256`. |

Response (`PutSnapshotBlockResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Checksum` | string | header `x-amz-Checksum` | length 0..64; pattern `^[A-Za-z0-9+/=]+$` | The SHA256 checksum generated for the block data by Amazon EBS. |
| `ChecksumAlgorithm` | [ChecksumAlgorithm](shapes-1.md#checksumalgorithm) | header `x-amz-Checksum-Algorithm` | length 0..32; pattern `^[A-Za-z0-9]+$` | The algorithm used by Amazon EBS to generate the checksum. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`RequestThrottledException`](shapes-1.md#requestthrottledexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartSnapshot`

- Creates a new Amazon EBS snapshot. The new snapshot enters the `pending` state after the request completes.<br>After creating the snapshot, use [PutSnapshotBlock](https://docs.aws.amazon.com/ebs/latest/APIReference/API_PutSnapshotBlock.html) to write blocks of data to the snapshot.<br>Note:<br>You should always retry requests that receive server (`5xx`) error responses, and `ThrottlingException` and `RequestThrottledException` client error responses. For more information see [Error retries](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/error-retries.html) in the Amazon Elastic Compute Cloud User Guide.
- HTTP: `POST /snapshots` (success 201)
- CLI: `aws ebs start-snapshot`
- boto3: `start_snapshot` (client `ebs`)
- IAM actions: `ebs:StartSnapshot`, `ec2:CreateTags`

Request (`StartSnapshotRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `VolumeSize` | long | body | yes | range 1.. | The size of the volume, in GiB. The maximum size is `65536` GiB (64 TiB). |
| `ParentSnapshotId` | string | body | no | length 1..64; pattern `^snap-[0-9a-f]+$` | The ID of the parent snapshot. If there is no parent snapshot, or if you are creating the first snapshot for an on-premises volume, omit this parameter.<br>You can't specify ParentSnapshotId and Encrypted in the same request. If you specify both parameters, the request fails with `ValidationException`.<br>The encryption status of the snapshot depends on the values that you specify for Encrypted, KmsKeyArn, and ParentSnapshotId, and whether your Amazon Web Services account is enabled for [encryption by default](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/EBSEncryption.html#encryption-by-default). For more information, see [Using encryption](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebsapis-using-encryption.html) in the Amazon Elastic Compute Cloud User Guide.<br>Important:<br>If you specify an encrypted parent snapshot, you must have permission to use the KMS key that was used to encrypt the parent snapshot. For more information, see [Permissions to use Key Management Service keys](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebsapi-permissions.html#ebsapi-kms-permissions) in the Amazon Elastic Compute Cloud User Guide. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | The tags to apply to the snapshot. |
| `Description` | string | body | no | length 0..255; pattern `^[\S\s]+$` | A description for the snapshot. |
| `ClientToken` | string | body | no | length 0..255; pattern `^[\S]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully. The subsequent retries with the same client token return the result from the original successful request and they have no additional effect.<br>If you do not specify a client token, one is automatically generated by the Amazon Web Services SDK.<br>For more information, see [Idempotency for StartSnapshot API](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebs-direct-api-idempotency.html) in the Amazon Elastic Compute Cloud User Guide. |
| `Encrypted` | boolean | body | no |  | Indicates whether to encrypt the snapshot.<br>You can't specify Encrypted and ParentSnapshotId in the same request. If you specify both parameters, the request fails with `ValidationException`.<br>The encryption status of the snapshot depends on the values that you specify for Encrypted, KmsKeyArn, and ParentSnapshotId, and whether your Amazon Web Services account is enabled for [encryption by default](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/EBSEncryption.html#encryption-by-default). For more information, see [Using encryption](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebsapis-using-encryption.html) in the Amazon Elastic Compute Cloud User Guide.<br>Important:<br>To create an encrypted snapshot, you must have permission to use the KMS key. For more information, see [Permissions to use Key Management Service keys](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebsapi-permissions.html#ebsapi-kms-permissions) in the Amazon Elastic Compute Cloud User Guide. |
| `KmsKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws[a-z\-]*:kms:.*:[0-9]{12}:key/`; sensitive | The Amazon Resource Name (ARN) of the Key Management Service (KMS) key to be used to encrypt the snapshot.<br>The encryption status of the snapshot depends on the values that you specify for Encrypted, KmsKeyArn, and ParentSnapshotId, and whether your Amazon Web Services account is enabled for [encryption by default](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/EBSEncryption.html#encryption-by-default). For more information, see [Using encryption](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebsapis-using-encryption.html) in the Amazon Elastic Compute Cloud User Guide.<br>Important:<br>To create an encrypted snapshot, you must have permission to use the KMS key. For more information, see [Permissions to use Key Management Service keys](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebsapi-permissions.html#ebsapi-kms-permissions) in the Amazon Elastic Compute Cloud User Guide. |
| `Timeout` | integer | body | no | range 10..4320 | The amount of time (in minutes) after which the snapshot is automatically cancelled if:<br>- No blocks are written to the snapshot.<br>- The snapshot is not completed after writing the last block of data.<br>If no value is specified, the timeout defaults to `60` minutes. |

Response (`StartSnapshotResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | body | length 0..255; pattern `^[\S\s]+$` | The description of the snapshot. |
| `SnapshotId` | string | body | length 1..64; pattern `^snap-[0-9a-f]+$` | The ID of the snapshot. |
| `OwnerId` | string | body | length 1..24; pattern `^\S+$` | The Amazon Web Services account ID of the snapshot owner. |
| `Status` | [Status](shapes-1.md#status) | body | length 0..32 | The status of the snapshot. |
| `StartTime` | timestamp | body |  | The timestamp when the snapshot was created. |
| `VolumeSize` | long | body | range 1.. | The size of the volume, in GiB. |
| `BlockSize` | integer | body |  | The size of the blocks in the snapshot, in bytes. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body |  | The tags applied to the snapshot. You can specify up to 50 tags per snapshot. For more information, see [Tagging your Amazon EC2 resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html) in the Amazon Elastic Compute Cloud User Guide. |
| `ParentSnapshotId` | string | body | length 1..64; pattern `^snap-[0-9a-f]+$` | The ID of the parent snapshot. |
| `KmsKeyArn` | string | body | length 1..2048; pattern `^arn:aws[a-z\-]*:kms:.*:[0-9]{12}:key/`; sensitive | The Amazon Resource Name (ARN) of the Key Management Service (KMS) key used to encrypt the snapshot. |
| `SseType` | [SSEType](shapes-1.md#ssetype) | body |  | Reserved for future use. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentLimitExceededException`](shapes-1.md#concurrentlimitexceededexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`RequestThrottledException`](shapes-1.md#requestthrottledexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ebs/service/2019-11-02/ebs-2019-11-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ebs.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ebs/2019-11-02/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ebs/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
