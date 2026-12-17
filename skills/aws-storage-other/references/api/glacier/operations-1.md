---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/glacier/service/2012-06-01/glacier-2012-06-01.json
---

# Amazon Glacier operations (glacier)

## Signature / Usage

Operations of `glacier` (sdkId `Glacier`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AbortMultipartUpload`

- This operation aborts a multipart upload identified by the upload ID.<br>After the Abort Multipart Upload request succeeds, you cannot upload any more parts to the multipart upload or complete the multipart upload. Aborting a completed upload fails. However, aborting an already-aborted upload will succeed, for a short time. For more information about uploading a part and completing a multipart upload, see UploadMultipartPart and CompleteMultipartUpload.<br>This operation is idempotent.<br>An AWS account has full permission to perform all operations (actions). However, AWS Identity and Access Management (IAM) users don't have any permissions by default. You must grant them explicit permission to perform specific actions. For more information, see [Access Control Using AWS Identity and Access Management (IAM)](https://docs.aws.amazon.com/amazonglacier/latest/dev/using-iam-with-amazon-glacier.html).<br>For conceptual information and underlying REST API, see [Working with Archives in Amazon Glacier](https://docs.aws.amazon.com/amazonglacier/latest/dev/working-with-archives.html) and [Abort Multipart Upload](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-multipart-abort-upload.html) in the Amazon Glacier Developer Guide.
- HTTP: `DELETE /{accountId}/vaults/{vaultName}/multipart-uploads/{uploadId}` (success 204)
- CLI: `aws glacier abort-multipart-upload`
- boto3: `abort_multipart_upload` (client `glacier`)
- IAM actions: `glacier:AbortMultipartUpload`

Request (`AbortMultipartUploadInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |
| `uploadId` | string | uri | yes |  | The upload ID of the multipart upload to delete. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `AbortMultipartUpload`, lines 60-68 of the model file, verbatim): To abort a multipart upload identified by the upload ID

```json
          {
            "title": "To abort a multipart upload identified by the upload ID",
            "documentation": "The example deletes an in-progress multipart upload to a vault named my-vault:",
            "input": {
              "accountId": "-",
              "vaultName": "my-vault",
              "uploadId": "19gaRezEXAMPLES6Ry5YYdqthHOC_kGRCT03L9yetr220UmPtBYKk-OssZtLqyFu7sY1_lR7vgFuJV6NtcV5zpsJ"
            }
          }
```

### `AbortVaultLock`

- This operation aborts the vault locking process if the vault lock is not in the `Locked` state. If the vault lock is in the `Locked` state when this operation is requested, the operation returns an `AccessDeniedException` error. Aborting the vault locking process removes the vault lock policy from the specified vault.<br>A vault lock is put into the `InProgress` state by calling InitiateVaultLock. A vault lock is put into the `Locked` state by calling CompleteVaultLock. You can get the state of a vault lock by calling GetVaultLock. For more information about the vault locking process, see [Amazon Glacier Vault Lock](https://docs.aws.amazon.com/amazonglacier/latest/dev/vault-lock.html). For more information about vault lock policies, see [Amazon Glacier Access Control with Vault Lock Policies](https://docs.aws.amazon.com/amazonglacier/latest/dev/vault-lock-policy.html).<br>This operation is idempotent. You can successfully invoke this operation multiple times, if the vault lock is in the `InProgress` state or if there is no policy associated with the vault.
- HTTP: `DELETE /{accountId}/vaults/{vaultName}/lock-policy` (success 204)
- CLI: `aws glacier abort-vault-lock`
- boto3: `abort_vault_lock` (client `glacier`)
- IAM actions: `glacier:AbortVaultLock`

Request (`AbortVaultLockInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID. This value must match the AWS account ID associated with the credentials used to sign the request. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you specify your account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `AbortVaultLock`, lines 138-145 of the model file, verbatim): To abort a vault lock

```json
          {
            "title": "To abort a vault lock",
            "documentation": "The example aborts the vault locking process if the vault lock is not in the Locked state for the vault named examplevault.",
            "input": {
              "accountId": "-",
              "vaultName": "examplevault"
            }
          }
```

### `AddTagsToVault`

- This operation adds the specified tags to a vault. Each tag is composed of a key and a value. Each vault can have up to 10 tags. If your request would cause the tag limit for the vault to be exceeded, the operation throws the `LimitExceededException` error. If a tag already exists on the vault under a specified key, the existing key value will be overwritten. For more information about tags, see [Tagging Amazon Glacier Resources](https://docs.aws.amazon.com/amazonglacier/latest/dev/tagging.html).
- HTTP: `POST /{accountId}/vaults/{vaultName}/tags?operation=add` (success 204)
- CLI: `aws glacier add-tags-to-vault`
- boto3: `add_tags_to_vault` (client `glacier`)
- IAM actions: `glacier:AddTagsToVault`

Request (`AddTagsToVaultInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |
| `Tags` | map<string, string> | body | no |  | The tags to add to the vault. Each tag is composed of a key and a value. The value can be an empty string. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `AddTagsToVault`, lines 239-250 of the model file, verbatim): To add tags to a vault

```json
          {
            "title": "To add tags to a vault",
            "documentation": "The example adds two tags to a my-vault.",
            "input": {
              "accountId": "-",
              "vaultName": "my-vault",
              "Tags": {
                "examplekey1": "examplevalue1",
                "examplekey2": "examplevalue2"
              }
            }
          }
```

### `CompleteMultipartUpload`

- You call this operation to inform Amazon Glacier (Glacier) that all the archive parts have been uploaded and that Glacier can now assemble the archive from the uploaded parts. After assembling and saving the archive to the vault, Glacier returns the URI path of the newly created archive resource. Using the URI path, you can then access the archive. After you upload an archive, you should save the archive ID returned to retrieve the archive at a later point. You can also get the vault inventory to obtain a list of archive IDs in a vault. For more information, see InitiateJob.<br>In the request, you must include the computed SHA256 tree hash of the entire archive you have uploaded. For information about computing a SHA256 tree hash, see [Computing Checksums](https://docs.aws.amazon.com/amazonglacier/latest/dev/checksum-calculations.html). On the server side, Glacier also constructs the SHA256 tree hash of the assembled archive. If the values match, Glacier saves the archive to the vault; otherwise, it returns an error, and the operation fails. The ListParts operation returns a list of parts uploaded for a specific multipart upload. It includes checksum information for each uploaded part that can be used to debug a bad checksum issue.<br>Additionally, Glacier also checks for any missing content ranges when assembling the archive, if missing content ranges are found, Glacier returns an error and the operation fails.<br>Complete Multipart Upload is an idempotent operation. After your first successful complete multipart upload, if you call the operation again within a short period, the operation will succeed and return the same archive ID. This is useful in the event you experience a network issue that causes an aborted connection or receive a 500 server error, in which case you can repeat your Complete Multipart Upload request and get the same archive ID without creating duplicate archives. Note, however, that after the multipart upload completes, you cannot call the List Parts operation and the multipart upload will not appear in List Multipart Uploads response, even if idempotent complete is possible.<br>An AWS account has full permission to perform all operations (actions). However, AWS Identity and Access Management (IAM) users don't have any permissions by default. You must grant them explicit permission to perform specific actions. For more information, see [Access Control Using AWS Identity and Access Management (IAM)](https://docs.aws.amazon.com/amazonglacier/latest/dev/using-iam-with-amazon-glacier.html).<br>For conceptual information and underlying REST API, see [Uploading Large Archives in Parts (Multipart Upload)](https://docs.aws.amazon.com/amazonglacier/latest/dev/uploading-archive-mpu.html) and [Complete Multipart Upload](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-multipart-complete-upload.html) in the Amazon Glacier Developer Guide.
- HTTP: `POST /{accountId}/vaults/{vaultName}/multipart-uploads/{uploadId}` (success 201)
- CLI: `aws glacier complete-multipart-upload`
- boto3: `complete_multipart_upload` (client `glacier`)
- IAM actions: `glacier:CompleteMultipartUpload`

Request (`CompleteMultipartUploadInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |
| `uploadId` | string | uri | yes |  | The upload ID of the multipart upload. |
| `archiveSize` | string | header `x-amz-archive-size` | no |  | The total size, in bytes, of the entire archive. This value should be the sum of all the sizes of the individual parts that you uploaded. |
| `checksum` | string | header `x-amz-sha256-tree-hash` | no |  | The SHA256 tree hash of the entire archive. It is the tree hash of SHA256 tree hash of the individual parts. If the value you specify in the request does not match the SHA256 tree hash of the final assembled archive as computed by Amazon Glacier (Glacier), Glacier returns an error and the request fails. |

Response (`ArchiveCreationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `location` | string | header `Location` |  | The relative URI path of the newly added archive resource. |
| `checksum` | string | header `x-amz-sha256-tree-hash` |  | The checksum of the archive computed by Amazon Glacier. |
| `archiveId` | string | header `x-amz-archive-id` |  | The ID of the archive. This value is also included as part of the location. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `CompleteMultipartUpload`, lines 476-491 of the model file, verbatim): To complete a multipart upload

```json
          {
            "title": "To complete a multipart upload",
            "documentation": "The example completes a multipart upload for a 3 MiB archive.",
            "input": {
              "checksum": "9628195fcdbcbbe76cdde456d4646fa7de5f219fb39823836d81f0cc0e18aa67",
              "vaultName": "my-vault",
              "uploadId": "19gaRezEXAMPLES6Ry5YYdqthHOC_kGRCT03L9yetr220UmPtBYKk-OssZtLqyFu7sY1_lR7vgFuJV6NtcV5zpsJ",
              "archiveSize": "3145728",
              "accountId": "-"
            },
            "output": {
              "location": "/111122223333/vaults/my-vault/archives/NkbByEejwEggmBz2fTHgJrg0XBoDfjP4q6iu87-TjhqG6eGoOY9Z8i1_AUyUsuhPAdTqLHy8pTl5nfCFJmDl2yEZONi5L26Omw12vcs01MNGntHEQL8MBfGlqrEXAMPLEArchiveId",
              "checksum": "9628195fcdbcbbe76cdde456d4646fa7de5f219fb39823836d81f0cc0e18aa67",
              "archiveId": "NkbByEejwEggmBz2fTHgJrg0XBoDfjP4q6iu87-TjhqG6eGoOY9Z8i1_AUyUsuhPAdTqLHy8pTl5nfCFJmDl2yEZONi5L26Omw12vcs01MNGntHEQL8MBfGlqrEXAMPLEArchiveId"
            }
          }
```

### `CompleteVaultLock`

- This operation completes the vault locking process by transitioning the vault lock from the `InProgress` state to the `Locked` state, which causes the vault lock policy to become unchangeable. A vault lock is put into the `InProgress` state by calling InitiateVaultLock. You can obtain the state of the vault lock by calling GetVaultLock. For more information about the vault locking process, [Amazon Glacier Vault Lock](https://docs.aws.amazon.com/amazonglacier/latest/dev/vault-lock.html).<br>This operation is idempotent. This request is always successful if the vault lock is in the `Locked` state and the provided lock ID matches the lock ID originally used to lock the vault.<br>If an invalid lock ID is passed in the request when the vault lock is in the `Locked` state, the operation returns an `AccessDeniedException` error. If an invalid lock ID is passed in the request when the vault lock is in the `InProgress` state, the operation throws an `InvalidParameter` error.
- HTTP: `POST /{accountId}/vaults/{vaultName}/lock-policy/{lockId}` (success 204)
- CLI: `aws glacier complete-vault-lock`
- boto3: `complete_vault_lock` (client `glacier`)
- IAM actions: `glacier:CompleteVaultLock`

Request (`CompleteVaultLockInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID. This value must match the AWS account ID associated with the credentials used to sign the request. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you specify your account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |
| `lockId` | string | uri | yes |  | The `lockId` value is the lock ID obtained from a InitiateVaultLock request. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `CompleteVaultLock`, lines 575-583 of the model file, verbatim): To complete a vault lock

```json
          {
            "title": "To complete a vault lock",
            "documentation": "The example completes the vault locking process by transitioning the vault lock from the InProgress state to the Locked state.",
            "input": {
              "accountId": "-",
              "vaultName": "example-vault",
              "lockId": "AE863rKkWZU53SLW5be4DUcW"
            }
          }
```

### `CreateVault`

- This operation creates a new vault with the specified name. The name of the vault must be unique within a region for an AWS account. You can create up to 1,000 vaults per account. If you need to create more vaults, contact Amazon Glacier.<br>You must use the following guidelines when naming a vault.<br>- Names can be between 1 and 255 characters long.<br>- Allowed characters are a-z, A-Z, 0-9, '\_' (underscore), '-' (hyphen), and '.' (period).<br>This operation is idempotent.<br>An AWS account has full permission to perform all operations (actions). However, AWS Identity and Access Management (IAM) users don't have any permissions by default. You must grant them explicit permission to perform specific actions. For more information, see [Access Control Using AWS Identity and Access Management (IAM)](https://docs.aws.amazon.com/amazonglacier/latest/dev/using-iam-with-amazon-glacier.html).<br>For conceptual information and underlying REST API, see [Creating a Vault in Amazon Glacier](https://docs.aws.amazon.com/amazonglacier/latest/dev/creating-vaults.html) and [Create Vault](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-vault-put.html) in the Amazon Glacier Developer Guide.
- HTTP: `PUT /{accountId}/vaults/{vaultName}` (success 201)
- CLI: `aws glacier create-vault`
- boto3: `create_vault` (client `glacier`)
- IAM actions: `glacier:CreateVault`

Request (`CreateVaultInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID. This value must match the AWS account ID associated with the credentials used to sign the request. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon S3 Glacier uses the AWS account ID associated with the credentials used to sign the request. If you specify your account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |

Response (`CreateVaultOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `location` | string | header `Location` |  | The URI of the vault that was created. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `CreateVault`, lines 653-663 of the model file, verbatim): To create a new vault

```json
          {
            "title": "To create a new vault",
            "documentation": "The following example creates a new vault named my-vault.",
            "input": {
              "vaultName": "my-vault",
              "accountId": "-"
            },
            "output": {
              "location": "/111122223333/vaults/my-vault"
            }
          }
```

### `DeleteArchive`

- This operation deletes an archive from a vault. Subsequent requests to initiate a retrieval of this archive will fail. Archive retrievals that are in progress for this archive ID may or may not succeed according to the following scenarios:<br>- If the archive retrieval job is actively preparing the data for download when Amazon Glacier receives the delete archive request, the archival retrieval operation might fail.<br>- If the archive retrieval job has successfully prepared the archive for download when Amazon Glacier receives the delete archive request, you will be able to download the output.<br>This operation is idempotent. Attempting to delete an already-deleted archive does not result in an error.<br>An AWS account has full permission to perform all operations (actions). However, AWS Identity and Access Management (IAM) users don't have any permissions by default. You must grant them explicit permission to perform specific actions. For more information, see [Access Control Using AWS Identity and Access Management (IAM)](https://docs.aws.amazon.com/amazonglacier/latest/dev/using-iam-with-amazon-glacier.html).<br>For conceptual information and underlying REST API, see [Deleting an Archive in Amazon Glacier](https://docs.aws.amazon.com/amazonglacier/latest/dev/deleting-an-archive.html) and [Delete Archive](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-archive-delete.html) in the Amazon Glacier Developer Guide.
- HTTP: `DELETE /{accountId}/vaults/{vaultName}/archives/{archiveId}` (success 204)
- CLI: `aws glacier delete-archive`
- boto3: `delete_archive` (client `glacier`)
- IAM actions: `glacier:DeleteArchive`

Request (`DeleteArchiveInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |
| `archiveId` | string | uri | yes |  | The ID of the archive to delete. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `DeleteArchive`, lines 784-792 of the model file, verbatim): To delete an archive

```json
          {
            "title": "To delete an archive",
            "documentation": "The example deletes the archive specified by the archive ID.",
            "input": {
              "accountId": "-",
              "vaultName": "examplevault",
              "archiveId": "NkbByEejwEggmBz2fTHgJrg0XBoDfjP4q6iu87-TjhqG6eGoOY9Z8i1_AUyUsuhPAdTqLHy8pTl5nfCFJmDl2yEZONi5L26Omw12vcs01MNGntHEQL8MBfGlqrEXAMPLEArchiveId"
            }
          }
```

### `DeleteVault`

- This operation deletes a vault. Amazon Glacier will delete a vault only if there are no archives in the vault as of the last inventory and there have been no writes to the vault since the last inventory. If either of these conditions is not satisfied, the vault deletion fails (that is, the vault is not removed) and Amazon Glacier returns an error. You can use DescribeVault to return the number of archives in a vault, and you can use [Initiate a Job (POST jobs)](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-initiate-job-post.html) to initiate a new inventory retrieval for a vault. The inventory contains the archive IDs you use to delete archives using [Delete Archive (DELETE archive)](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-archive-delete.html).<br>This operation is idempotent.<br>An AWS account has full permission to perform all operations (actions). However, AWS Identity and Access Management (IAM) users don't have any permissions by default. You must grant them explicit permission to perform specific actions. For more information, see [Access Control Using AWS Identity and Access Management (IAM)](https://docs.aws.amazon.com/amazonglacier/latest/dev/using-iam-with-amazon-glacier.html).<br>For conceptual information and underlying REST API, see [Deleting a Vault in Amazon Glacier](https://docs.aws.amazon.com/amazonglacier/latest/dev/deleting-vaults.html) and [Delete Vault](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-vault-delete.html) in the Amazon Glacier Developer Guide.
- HTTP: `DELETE /{accountId}/vaults/{vaultName}` (success 204)
- CLI: `aws glacier delete-vault`
- boto3: `delete_vault` (client `glacier`)
- IAM actions: `glacier:DeleteVault`

Request (`DeleteVaultInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `DeleteVault`, lines 862-869 of the model file, verbatim): To delete a vault

```json
          {
            "title": "To delete a vault",
            "documentation": "The example deletes a vault named my-vault:",
            "input": {
              "vaultName": "my-vault",
              "accountId": "-"
            }
          }
```

### `DeleteVaultAccessPolicy`

- This operation deletes the access policy associated with the specified vault. The operation is eventually consistent; that is, it might take some time for Amazon Glacier to completely remove the access policy, and you might still see the effect of the policy for a short time after you send the delete request.<br>This operation is idempotent. You can invoke delete multiple times, even if there is no policy associated with the vault. For more information about vault access policies, see [Amazon Glacier Access Control with Vault Access Policies](https://docs.aws.amazon.com/amazonglacier/latest/dev/vault-access-policy.html).
- HTTP: `DELETE /{accountId}/vaults/{vaultName}/access-policy` (success 204)
- CLI: `aws glacier delete-vault-access-policy`
- boto3: `delete_vault_access_policy` (client `glacier`)
- IAM actions: `glacier:DeleteVaultAccessPolicy`

Request (`DeleteVaultAccessPolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `DeleteVaultAccessPolicy`, lines 906-913 of the model file, verbatim): To delete the vault access policy

```json
          {
            "title": "To delete the vault access policy",
            "documentation": "The example deletes the access policy associated with the vault named examplevault.",
            "input": {
              "accountId": "-",
              "vaultName": "examplevault"
            }
          }
```

### `DeleteVaultNotifications`

- This operation deletes the notification configuration set for a vault. The operation is eventually consistent; that is, it might take some time for Amazon Glacier to completely disable the notifications and you might still receive some notifications for a short time after you send the delete request.<br>An AWS account has full permission to perform all operations (actions). However, AWS Identity and Access Management (IAM) users don't have any permissions by default. You must grant them explicit permission to perform specific actions. For more information, see [Access Control Using AWS Identity and Access Management (IAM)](https://docs.aws.amazon.com/amazonglacier/latest/dev/using-iam-with-amazon-glacier.html).<br>For conceptual information and underlying REST API, see [Configuring Vault Notifications in Amazon Glacier](https://docs.aws.amazon.com/amazonglacier/latest/dev/configuring-notifications.html) and [Delete Vault Notification Configuration](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-vault-notifications-delete.html) in the Amazon Glacier Developer Guide.
- HTTP: `DELETE /{accountId}/vaults/{vaultName}/notification-configuration` (success 204)
- CLI: `aws glacier delete-vault-notifications`
- boto3: `delete_vault_notifications` (client `glacier`)
- IAM actions: `glacier:DeleteVaultNotifications`

Request (`DeleteVaultNotificationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `DeleteVaultNotifications`, lines 1000-1007 of the model file, verbatim): To delete the notification configuration set for a vault

```json
          {
            "title": "To delete the notification configuration set for a vault",
            "documentation": "The example deletes the notification configuration set for the vault named examplevault.",
            "input": {
              "accountId": "-",
              "vaultName": "examplevault"
            }
          }
```

### `DescribeJob`

- This operation returns information about a job you previously initiated, including the job initiation date, the user who initiated the job, the job status code/message and the Amazon SNS topic to notify after Amazon Glacier (Glacier) completes the job. For more information about initiating a job, see InitiateJob.<br>Note:<br>This operation enables you to check the status of your job. However, it is strongly recommended that you set up an Amazon SNS topic and specify it in your initiate job request so that Glacier can notify the topic after it completes the job.<br>A job ID will not expire for at least 24 hours after Glacier completes the job.<br>An AWS account has full permission to perform all operations (actions). However, AWS Identity and Access Management (IAM) users don't have any permissions by default. You must grant them explicit permission to perform specific actions. For more information, see [Access Control Using AWS Identity and Access Management (IAM)](https://docs.aws.amazon.com/amazonglacier/latest/dev/using-iam-with-amazon-glacier.html).<br>For more information about using this operation, see the documentation for the underlying REST API [Describe Job](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-describe-job-get.html) in the Amazon Glacier Developer Guide.
- HTTP: `GET /{accountId}/vaults/{vaultName}/jobs/{jobId}` (success 200)
- CLI: `aws glacier describe-job`
- boto3: `describe_job` (client `glacier`)
- IAM actions: `glacier:DescribeJob`

Request (`DescribeJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |
| `jobId` | string | uri | yes |  | The ID of the job to describe. |

Response (`GlacierJobDescription`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | body |  | An opaque string that identifies an Amazon S3 Glacier job. |
| `JobDescription` | string | body |  | The job description provided when initiating the job. |
| `Action` | [ActionCode](shapes-1.md#actioncode) | body |  | The job type. This value is either `ArchiveRetrieval`, `InventoryRetrieval`, or `Select`. |
| `ArchiveId` | string | body |  | The archive ID requested for a select job or archive retrieval. Otherwise, this field is null. |
| `VaultARN` | string | body |  | The Amazon Resource Name (ARN) of the vault from which an archive retrieval was requested. |
| `CreationDate` | string | body |  | The UTC date when the job was created. This value is a string representation of ISO 8601 date format, for example `"2012-03-20T17:03:43.221Z"`. |
| `Completed` | boolean | body | model default `false` | The job status. When a job is completed, you get the job's output using Get Job Output (GET output). |
| `StatusCode` | [StatusCode](shapes-1.md#statuscode) | body |  | The status code can be `InProgress`, `Succeeded`, or `Failed`, and indicates the status of the job. |
| `StatusMessage` | string | body |  | A friendly message that describes the job status. |
| `ArchiveSizeInBytes` | long | body |  | For an archive retrieval job, this value is the size in bytes of the archive being requested for download. For an inventory retrieval or select job, this value is null. |
| `InventorySizeInBytes` | long | body |  | For an inventory retrieval job, this value is the size in bytes of the inventory requested for download. For an archive retrieval or select job, this value is null. |
| `SNSTopic` | string | body |  | An Amazon SNS topic that receives notification. |
| `CompletionDate` | string | body |  | The UTC time that the job request completed. While the job is in progress, the value is null. |
| `SHA256TreeHash` | string | body |  | For an archive retrieval job, this value is the checksum of the archive. Otherwise, this value is null.<br>The SHA256 tree hash value for the requested range of an archive. If the InitiateJob request for an archive specified a tree-hash aligned range, then this field returns a value.<br>If the whole archive is retrieved, this value is the same as the ArchiveSHA256TreeHash value.<br>This field is null for the following:<br>- Archive retrieval jobs that specify a range that is not tree-hash aligned<br>- Archival jobs that specify a range that is equal to the whole archive, when the job status is `InProgress`<br>- Inventory jobs<br>- Select jobs |
| `ArchiveSHA256TreeHash` | string | body |  | The SHA256 tree hash of the entire archive for an archive retrieval. For inventory retrieval or select jobs, this field is null. |
| `RetrievalByteRange` | string | body |  | The retrieved byte range for archive retrieval jobs in the form StartByteValue-EndByteValue. If no range was specified in the archive retrieval, then the whole archive is retrieved. In this case, StartByteValue equals 0 and EndByteValue equals the size of the archive minus 1. For inventory retrieval or select jobs, this field is null. |
| `Tier` | string | body |  | The tier to use for a select or an archive retrieval. Valid values are `Expedited`, `Standard`, or `Bulk`. `Standard` is the default. |
| `InventoryRetrievalParameters` | [InventoryRetrievalJobDescription](shapes-1.md#inventoryretrievaljobdescription) | body |  | Parameters used for range inventory retrieval. |
| `JobOutputPath` | string | body |  | Contains the job output location. |
| `SelectParameters` | [SelectParameters](shapes-1.md#selectparameters) | body |  | Contains the parameters used for a select. |
| `OutputLocation` | [OutputLocation](shapes-1.md#outputlocation) | body |  | Contains the location where the data from the select job is stored. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `DescribeJob`, lines 1069-1088 of the model file, verbatim): To get information about a previously initiated job

```json
          {
            "title": "To get information about a previously initiated job",
            "documentation": "The example returns information about the previously initiated job specified by the job ID.",
            "input": {
              "accountId": "-",
              "vaultName": "my-vault",
              "jobId": "zbxcm3Z_3z5UkoroF7SuZKrxgGoDc3RloGduS7Eg-RO47Yc6FxsdGBgf_Q2DK5Ejh18CnTS5XW4_XqlNHS61dsO4Cn"
            },
            "output": {
              "InventoryRetrievalParameters": {
                "Format": "JSON"
              },
              "VaultARN": "arn:aws:glacier:us-west-2:0123456789012:vaults/my-vault",
              "Completed": false,
              "JobId": "zbxcm3Z_3z5UkoroF7SuZKrxgGoDc3RloGduS7Eg-RO47Yc6FxsdGBgf_Q2DK5Ejh18CnTS5XW4_XqlNHS61dsO4CnMW",
              "Action": "InventoryRetrieval",
              "CreationDate": "2015-07-17T20:23:41.616Z",
              "StatusCode": "InProgress"
            }
          }
```

### `DescribeVault`

- This operation returns information about a vault, including the vault's Amazon Resource Name (ARN), the date the vault was created, the number of archives it contains, and the total size of all the archives in the vault. The number of archives and their total size are as of the last inventory generation. This means that if you add or remove an archive from a vault, and then immediately use Describe Vault, the change in contents will not be immediately reflected. If you want to retrieve the latest inventory of the vault, use InitiateJob. Amazon Glacier generates vault inventories approximately daily. For more information, see [Downloading a Vault Inventory in Amazon Glacier](https://docs.aws.amazon.com/amazonglacier/latest/dev/vault-inventory.html).<br>An AWS account has full permission to perform all operations (actions). However, AWS Identity and Access Management (IAM) users don't have any permissions by default. You must grant them explicit permission to perform specific actions. For more information, see [Access Control Using AWS Identity and Access Management (IAM)](https://docs.aws.amazon.com/amazonglacier/latest/dev/using-iam-with-amazon-glacier.html).<br>For conceptual information and underlying REST API, see [Retrieving Vault Metadata in Amazon Glacier](https://docs.aws.amazon.com/amazonglacier/latest/dev/retrieving-vault-info.html) and [Describe Vault](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-vault-get.html) in the Amazon Glacier Developer Guide.
- HTTP: `GET /{accountId}/vaults/{vaultName}` (success 200)
- CLI: `aws glacier describe-vault`
- boto3: `describe_vault` (client `glacier`)
- IAM actions: `glacier:DescribeVault`

Request (`DescribeVaultInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |

Response (`DescribeVaultOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VaultARN` | string | body |  | The Amazon Resource Name (ARN) of the vault. |
| `VaultName` | string | body |  | The name of the vault. |
| `CreationDate` | string | body |  | The Universal Coordinated Time (UTC) date when the vault was created. This value should be a string in the ISO 8601 date format, for example `2012-03-20T17:03:43.221Z`. |
| `LastInventoryDate` | string | body |  | The Universal Coordinated Time (UTC) date when Amazon Glacier completed the last vault inventory. This value should be a string in the ISO 8601 date format, for example `2012-03-20T17:03:43.221Z`. |
| `NumberOfArchives` | long | body | model default `0` | The number of archives in the vault as of the last inventory date. This field will return `null` if an inventory has not yet run on the vault, for example if you just created the vault. |
| `SizeInBytes` | long | body | model default `0` | Total size, in bytes, of the archives in the vault as of the last inventory date. This field will return null if an inventory has not yet run on the vault, for example if you just created the vault. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `DescribeVault`, lines 1158-1172 of the model file, verbatim): To retrieve information about a vault

```json
          {
            "title": "To retrieve information about a vault",
            "documentation": "The example retrieves data about a vault named my-vault.",
            "input": {
              "vaultName": "my-vault",
              "accountId": "-"
            },
            "output": {
              "SizeInBytes": 0,
              "VaultARN": "arn:aws:glacier:us-west-2:111122223333:vaults/my-vault",
              "NumberOfArchives": 0,
              "CreationDate": "2016-09-23T19:27:18.665Z",
              "VaultName": "my-vault"
            }
          }
```

### `GetDataRetrievalPolicy`

- This operation returns the current data retrieval policy for the account and region specified in the GET request. For more information about data retrieval policies, see [Amazon Glacier Data Retrieval Policies](https://docs.aws.amazon.com/amazonglacier/latest/dev/data-retrieval-policy.html).
- HTTP: `GET /{accountId}/policies/data-retrieval` (success 200)
- CLI: `aws glacier get-data-retrieval-policy`
- boto3: `get_data_retrieval_policy` (client `glacier`)
- IAM actions: `glacier:GetDataRetrievalPolicy`

Request (`GetDataRetrievalPolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID. This value must match the AWS account ID associated with the credentials used to sign the request. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you specify your account ID, do not include any hyphens ('-') in the ID. |

Response (`GetDataRetrievalPolicyOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Policy` | [DataRetrievalPolicy](shapes-1.md#dataretrievalpolicy) | body |  | Contains the returned data retrieval policy in JSON format. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `GetDataRetrievalPolicy`, lines 1390-1406 of the model file, verbatim): To get the current data retrieval policy for an account

```json
          {
            "title": "To get the current data retrieval policy for an account",
            "documentation": "The example returns the current data retrieval policy for the account.",
            "input": {
              "accountId": "-"
            },
            "output": {
              "Policy": {
                "Rules": [
                  {
                    "BytesPerHour": 10737418240,
                    "Strategy": "BytesPerHour"
                  }
                ]
              }
            }
          }
```

### `GetJobOutput`

- This operation downloads the output of the job you initiated using InitiateJob. Depending on the job type you specified when you initiated the job, the output will be either the content of an archive or a vault inventory.<br>You can download all the job output or download a portion of the output by specifying a byte range. In the case of an archive retrieval job, depending on the byte range you specify, Amazon Glacier (Glacier) returns the checksum for the portion of the data. You can compute the checksum on the client and verify that the values match to ensure the portion you downloaded is the correct data.<br>A job ID will not expire for at least 24 hours after Glacier completes the job. That a byte range. For both archive and inventory retrieval jobs, you should verify the downloaded size against the size returned in the headers from the Get Job Output response.<br>For archive retrieval jobs, you should also verify that the size is what you expected. If you download a portion of the output, the expected size is based on the range of bytes you specified. For example, if you specify a range of `bytes=0-1048575`, you should verify your download size is 1,048,576 bytes. If you download an entire archive, the expected size is the size of the archive when you uploaded it to Amazon Glacier The expected size is also returned in the headers from the Get Job Output response.<br>In the case of an archive retrieval job, depending on the byte range you specify, Glacier returns the checksum for the portion of the data. To ensure the portion you downloaded is the correct data, compute the checksum on the client, verify that the values match, and verify that the size is what you expected.<br>A job ID does not expire for at least 24 hours after Glacier completes the job. That is, you can download the job output within the 24 hours period after Amazon Glacier completes the job.<br>An AWS account has full permission to perform all operations (actions). However, AWS Identity and Access Management (IAM) users don't have any permissions by default. You must grant them explicit permission to perform specific actions. For more information, see [Access Control Using AWS Identity and Access Management (IAM)](https://docs.aws.amazon.com/amazonglacier/latest/dev/using-iam-with-amazon-glacier.html).<br>For conceptual information and the underlying REST API, see [Downloading a Vault Inventory](https://docs.aws.amazon.com/amazonglacier/latest/dev/vault-inventory.html), [Downloading an Archive](https://docs.aws.amazon.com/amazonglacier/latest/dev/downloading-an-archive.html), and [Get Job Output](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-job-output-get.html)
- HTTP: `GET /{accountId}/vaults/{vaultName}/jobs/{jobId}/output` (success 200)
- CLI: `aws glacier get-job-output`
- boto3: `get_job_output` (client `glacier`)
- IAM actions: `glacier:GetJobOutput`

Request (`GetJobOutputInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |
| `jobId` | string | uri | yes |  | The job ID whose data is downloaded. |
| `range` | string | header `Range` | no |  | The range of bytes to retrieve from the output. For example, if you want to download the first 1,048,576 bytes, specify the range as `bytes=0-1048575`. By default, this operation downloads the entire output.<br>If the job output is large, then you can use a range to retrieve a portion of the output. This allows you to download the entire output in smaller chunks of bytes. For example, suppose you have 1 GB of job output you want to download and you decide to download 128 MB chunks of data at a time, which is a total of eight Get Job Output requests. You use the following process to download the job output:<br>- Download a 128 MB chunk of output by specifying the appropriate byte range. Verify that all 128 MB of data was received.<br>- Along with the data, the response includes a SHA256 tree hash of the payload. You compute the checksum of the payload on the client and compare it with the checksum you received in the response to ensure you received all the expected data.<br>- Repeat steps 1 and 2 for all the eight 128 MB chunks of output data, each time specifying the appropriate byte range.<br>- After downloading all the parts of the job output, you have a list of eight checksum values. Compute the tree hash of these values to find the checksum of the entire output. Using the DescribeJob API, obtain job information of the job that provided you the output. The response includes the checksum of the entire archive stored in Amazon Glacier. You compare this value with the checksum you computed to ensure you have downloaded the entire archive content with no errors. |

Response (`GetJobOutputOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `body` | blob | payload | model default `""` | The job data, either archive data or inventory data. |
| `checksum` | string | header `x-amz-sha256-tree-hash` |  | The checksum of the data in the response. This header is returned only when retrieving the output for an archive retrieval job. Furthermore, this header appears only under the following conditions:<br>- You get the entire range of the archive.<br>- You request a range to return of the archive that starts and ends on a multiple of 1 MB. For example, if you have an 3.1 MB archive and you specify a range to return that starts at 1 MB and ends at 2 MB, then the x-amz-sha256-tree-hash is returned as a response header.<br>- You request a range of the archive to return that starts on a multiple of 1 MB and goes to the end of the archive. For example, if you have a 3.1 MB archive and you specify a range that starts at 2 MB and ends at 3.1 MB (the end of the archive), then the x-amz-sha256-tree-hash is returned as a response header. |
| `status` | integer | status code | model default `0` | The HTTP response code for a job output request. The value depends on whether a range was specified in the request. |
| `contentRange` | string | header `Content-Range` |  | The range of bytes returned by Amazon Glacier. If only partial output is downloaded, the response provides the range of bytes Amazon Glacier returned. For example, bytes 0-1048575/8388608 returns the first 1 MB from 8 MB. |
| `acceptRanges` | string | header `Accept-Ranges` |  | Indicates the range units accepted. For more information, see [RFC2616](http://www.w3.org/Protocols/rfc2616/rfc2616-sec14.html). |
| `contentType` | string | header `Content-Type` |  | The Content-Type depends on whether the job output is an archive or a vault inventory. For archive data, the Content-Type is application/octet-stream. For vault inventory, if you requested CSV format when you initiated the job, the Content-Type is text/csv. Otherwise, by default, vault inventory is returned as JSON, and the Content-Type is application/json. |
| `archiveDescription` | string | header `x-amz-archive-description` |  | The description of an archive. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `GetJobOutput`, lines 1475-1490 of the model file, verbatim): To get the output of a previously initiated job

```json
          {
            "title": "To get the output of a previously initiated job",
            "documentation": "The example downloads the output of a previously initiated inventory retrieval job that is identified by the job ID.",
            "input": {
              "accountId": "-",
              "vaultName": "my-vaul",
              "jobId": "zbxcm3Z_3z5UkoroF7SuZKrxgGoDc3RloGduS7Eg-RO47Yc6FxsdGBgf_Q2DK5Ejh18CnTS5XW4_XqlNHS61dsO4CnMW",
              "range": ""
            },
            "output": {
              "status": 200,
              "acceptRanges": "bytes",
              "contentType": "application/json",
              "body": "inventory-data"
            }
          }
```

### `GetVaultAccessPolicy`

- This operation retrieves the `access-policy` subresource set on the vault; for more information on setting this subresource, see [Set Vault Access Policy (PUT access-policy)](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-SetVaultAccessPolicy.html). If there is no access policy set on the vault, the operation returns a `404 Not found` error. For more information about vault access policies, see [Amazon Glacier Access Control with Vault Access Policies](https://docs.aws.amazon.com/amazonglacier/latest/dev/vault-access-policy.html).
- HTTP: `GET /{accountId}/vaults/{vaultName}/access-policy` (success 200)
- CLI: `aws glacier get-vault-access-policy`
- boto3: `get_vault_access_policy` (client `glacier`)
- IAM actions: `glacier:GetVaultAccessPolicy`

Request (`GetVaultAccessPolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |

Response (`GetVaultAccessPolicyOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | [VaultAccessPolicy](shapes-1.md#vaultaccesspolicy) | payload |  | Contains the returned vault access policy as a JSON string. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `GetVaultAccessPolicy`, lines 1627-1639 of the model file, verbatim): To  get the access-policy set on the vault

```json
          {
            "title": "To  get the access-policy set on the vault",
            "documentation": "The example retrieves the access-policy set on the vault named example-vault.",
            "input": {
              "accountId": "-",
              "vaultName": "example-vault"
            },
            "output": {
              "policy": {
                "Policy": "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Sid\":\"Define-owner-access-rights\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::999999999999:root\"},\"Action\":\"glacier:DeleteArchive\",\"Resource\":\"arn:aws:glacier:us-west-2:999999999999:vaults/examplevault\"}]}"
              }
            }
          }
```

### `GetVaultLock`

- This operation retrieves the following attributes from the `lock-policy` subresource set on the specified vault:<br>- The vault lock policy set on the vault.<br>- The state of the vault lock, which is either `InProgess` or `Locked`.<br>- When the lock ID expires. The lock ID is used to complete the vault locking process.<br>- When the vault lock was initiated and put into the `InProgress` state.<br>A vault lock is put into the `InProgress` state by calling InitiateVaultLock. A vault lock is put into the `Locked` state by calling CompleteVaultLock. You can abort the vault locking process by calling AbortVaultLock. For more information about the vault locking process, [Amazon Glacier Vault Lock](https://docs.aws.amazon.com/amazonglacier/latest/dev/vault-lock.html).<br>If there is no vault lock policy set on the vault, the operation returns a `404 Not found` error. For more information about vault lock policies, [Amazon Glacier Access Control with Vault Lock Policies](https://docs.aws.amazon.com/amazonglacier/latest/dev/vault-lock-policy.html).
- HTTP: `GET /{accountId}/vaults/{vaultName}/lock-policy` (success 200)
- CLI: `aws glacier get-vault-lock`
- boto3: `get_vault_lock` (client `glacier`)
- IAM actions: `glacier:GetVaultLock`

Request (`GetVaultLockInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |

Response (`GetVaultLockOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Policy` | string | body |  | The vault lock policy as a JSON string, which uses "\" as an escape character. |
| `State` | string | body |  | The state of the vault lock. `InProgress` or `Locked`. |
| `ExpirationDate` | string | body |  | The UTC date and time at which the lock ID expires. This value can be `null` if the vault lock is in a `Locked` state. |
| `CreationDate` | string | body |  | The UTC date and time at which the vault lock was put into the `InProgress` state. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `GetVaultLock`, lines 1717-1730 of the model file, verbatim): To retrieve vault lock-policy related attributes that are set on a vault

```json
          {
            "title": "To retrieve vault lock-policy related attributes that are set on a vault",
            "documentation": "The example retrieves the attributes from the lock-policy subresource set on the vault named examplevault.",
            "input": {
              "accountId": "-",
              "vaultName": "examplevault"
            },
            "output": {
              "Policy": "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Sid\":\"Define-vault-lock\",\"Effect\":\"Deny\",\"Principal\":{\"AWS\":\"arn:aws:iam::999999999999:root\"},\"Action\":\"glacier:DeleteArchive\",\"Resource\":\"arn:aws:glacier:us-west-2:999999999999:vaults/examplevault\",\"Condition\":{\"NumericLessThanEquals\":{\"glacier:ArchiveAgeinDays\":\"365\"}}}]}",
              "State": "InProgress",
              "ExpirationDate": "exampledate",
              "CreationDate": "exampledate"
            }
          }
```

### `GetVaultNotifications`

- This operation retrieves the `notification-configuration` subresource of the specified vault.<br>For information about setting a notification configuration on a vault, see SetVaultNotifications. If a notification configuration for a vault is not set, the operation returns a `404 Not Found` error. For more information about vault notifications, see [Configuring Vault Notifications in Amazon Glacier](https://docs.aws.amazon.com/amazonglacier/latest/dev/configuring-notifications.html).<br>An AWS account has full permission to perform all operations (actions). However, AWS Identity and Access Management (IAM) users don't have any permissions by default. You must grant them explicit permission to perform specific actions. For more information, see [Access Control Using AWS Identity and Access Management (IAM)](https://docs.aws.amazon.com/amazonglacier/latest/dev/using-iam-with-amazon-glacier.html).<br>For conceptual information and underlying REST API, see [Configuring Vault Notifications in Amazon Glacier](https://docs.aws.amazon.com/amazonglacier/latest/dev/configuring-notifications.html) and [Get Vault Notification Configuration](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-vault-notifications-get.html) in the Amazon Glacier Developer Guide.
- HTTP: `GET /{accountId}/vaults/{vaultName}/notification-configuration` (success 200)
- CLI: `aws glacier get-vault-notifications`
- boto3: `get_vault_notifications` (client `glacier`)
- IAM actions: `glacier:GetVaultNotifications`

Request (`GetVaultNotificationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |

Response (`GetVaultNotificationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `vaultNotificationConfig` | [VaultNotificationConfig](shapes-1.md#vaultnotificationconfig) | payload |  | Returns the notification configuration set on the vault. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `GetVaultNotifications`, lines 1825-1841 of the model file, verbatim): To get the notification-configuration for the specified vault

```json
          {
            "title": "To get the notification-configuration for the specified vault",
            "documentation": "The example retrieves the notification-configuration for the vault named my-vault.",
            "input": {
              "accountId": "-",
              "vaultName": "my-vault"
            },
            "output": {
              "vaultNotificationConfig": {
                "Events": [
                  "InventoryRetrievalCompleted",
                  "ArchiveRetrievalCompleted"
                ],
                "SNSTopic": "arn:aws:sns:us-west-2:0123456789012:my-vault"
              }
            }
          }
```

### `InitiateJob`

- This operation initiates a job of the specified type, which can be a select, an archival retrieval, or a vault retrieval. For more information about using this operation, see the documentation for the underlying REST API [Initiate a Job](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-initiate-job-post.html).
- HTTP: `POST /{accountId}/vaults/{vaultName}/jobs` (success 202)
- CLI: `aws glacier initiate-job`
- boto3: `initiate_job` (client `glacier`)
- IAM actions: `glacier:GetJobOutput`, `glacier:InitiateJob`

Request (`InitiateJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |
| `jobParameters` | [JobParameters](shapes-1.md#jobparameters) | payload | no |  | Provides options for specifying job information. |

Response (`InitiateJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `location` | string | header `Location` |  | The relative URI path of the job. |
| `jobId` | string | header `x-amz-job-id` |  | The ID of the job. |
| `jobOutputPath` | string | header `x-amz-job-output-path` |  | The path to the location of where the select results are stored. |

Errors: [`InsufficientCapacityException`](shapes-1.md#insufficientcapacityexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`PolicyEnforcedException`](shapes-1.md#policyenforcedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `InitiateJob`, lines 3440-3457 of the model file, verbatim): To initiate an inventory-retrieval job

```json
          {
            "title": "To initiate an inventory-retrieval job",
            "documentation": "The example initiates an inventory-retrieval job for the vault named examplevault.",
            "input": {
              "accountId": "-",
              "vaultName": "examplevault",
              "jobParameters": {
                "Type": "inventory-retrieval",
                "Description": "My inventory job",
                "Format": "CSV",
                "SNSTopic": "arn:aws:sns:us-west-2:111111111111:Glacier-InventoryRetrieval-topic-Example"
              }
            },
            "output": {
              "location": "/111122223333/vaults/examplevault/jobs/HkF9p6o7yjhFx-K3CGl6fuSm6VzW9T7esGQfco8nUXVYwS0jlb5gq1JZ55yHgt5vP54ZShjoQzQVVh7vEXAMPLEjobID",
              "jobId": " HkF9p6o7yjhFx-K3CGl6fuSm6VzW9T7esGQfco8nUXVYwS0jlb5gq1JZ55yHgt5vP54ZShjoQzQVVh7vEXAMPLEjobID"
            }
          }
```

### `InitiateMultipartUpload`

- This operation initiates a multipart upload. Amazon Glacier creates a multipart upload resource and returns its ID in the response. The multipart upload ID is used in subsequent requests to upload parts of an archive (see UploadMultipartPart).<br>When you initiate a multipart upload, you specify the part size in number of bytes. The part size must be a megabyte (1024 KB) multiplied by a power of 2-for example, 1048576 (1 MB), 2097152 (2 MB), 4194304 (4 MB), 8388608 (8 MB), and so on. The minimum allowable part size is 1 MB, and the maximum is 4 GB.<br>Every part you upload to this resource (see UploadMultipartPart), except the last one, must have the same size. The last one can be the same size or smaller. For example, suppose you want to upload a 16.2 MB file. If you initiate the multipart upload with a part size of 4 MB, you will upload four parts of 4 MB each and one part of 0.2 MB.<br>Note:<br>You don't need to know the size of the archive when you start a multipart upload because Amazon Glacier does not require you to specify the overall archive size.<br>After you complete the multipart upload, Amazon Glacier (Glacier) removes the multipart upload resource referenced by the ID. Glacier also removes the multipart upload resource if you cancel the multipart upload or it may be removed if there is no activity for a period of 24 hours.<br>An AWS account has full permission to perform all operations (actions). However, AWS Identity and Access Management (IAM) users don't have any permissions by default. You must grant them explicit permission to perform specific actions. For more information, see [Access Control Using AWS Identity and Access Management (IAM)](https://docs.aws.amazon.com/amazonglacier/latest/dev/using-iam-with-amazon-glacier.html).<br>For conceptual information and underlying REST API, see [Uploading Large Archives in Parts (Multipart Upload)](https://docs.aws.amazon.com/amazonglacier/latest/dev/uploading-archive-mpu.html) and [Initiate Multipart Upload](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-multipart-initiate-upload.html) in the Amazon Glacier Developer Guide.
- HTTP: `POST /{accountId}/vaults/{vaultName}/multipart-uploads` (success 201)
- CLI: `aws glacier initiate-multipart-upload`
- boto3: `initiate_multipart_upload` (client `glacier`)
- IAM actions: `glacier:InitiateMultipartUpload`

Request (`InitiateMultipartUploadInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |
| `archiveDescription` | string | header `x-amz-archive-description` | no |  | The archive description that you are uploading in parts.<br>The part size must be a megabyte (1024 KB) multiplied by a power of 2, for example 1048576 (1 MB), 2097152 (2 MB), 4194304 (4 MB), 8388608 (8 MB), and so on. The minimum allowable part size is 1 MB, and the maximum is 4 GB (4096 MB). |
| `partSize` | string | header `x-amz-part-size` | no |  | The size of each part except the last, in bytes. The last part can be smaller than this part size. |

Response (`InitiateMultipartUploadOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `location` | string | header `Location` |  | The relative URI path of the multipart upload ID Amazon Glacier created. |
| `uploadId` | string | header `x-amz-multipart-upload-id` |  | The ID of the multipart upload. This value is also included as part of the location. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `InitiateMultipartUpload`, lines 3556-3568 of the model file, verbatim): To initiate a multipart upload

```json
          {
            "title": "To initiate a multipart upload",
            "documentation": "The example initiates a multipart upload to a vault named my-vault with a part size of 1 MiB (1024 x 1024 bytes) per file.",
            "input": {
              "accountId": "-",
              "partSize": "1048576",
              "vaultName": "my-vault"
            },
            "output": {
              "location": "/111122223333/vaults/my-vault/multipart-uploads/19gaRezEXAMPLES6Ry5YYdqthHOC_kGRCT03L9yetr220UmPtBYKk-OssZtLqyFu7sY1_lR7vgFuJV6NtcV5zpsJ",
              "uploadId": "19gaRezEXAMPLES6Ry5YYdqthHOC_kGRCT03L9yetr220UmPtBYKk-OssZtLqyFu7sY1_lR7vgFuJV6NtcV5zpsJ"
            }
          }
```

### `InitiateVaultLock`

- This operation initiates the vault locking process by doing the following:<br>- Installing a vault lock policy on the specified vault.<br>- Setting the lock state of vault lock to `InProgress`.<br>- Returning a lock ID, which is used to complete the vault locking process.<br>You can set one vault lock policy for each vault and this policy can be up to 20 KB in size. For more information about vault lock policies, see [Amazon Glacier Access Control with Vault Lock Policies](https://docs.aws.amazon.com/amazonglacier/latest/dev/vault-lock-policy.html).<br>You must complete the vault locking process within 24 hours after the vault lock enters the `InProgress` state. After the 24 hour window ends, the lock ID expires, the vault automatically exits the `InProgress` state, and the vault lock policy is removed from the vault. You call CompleteVaultLock to complete the vault locking process by setting the state of the vault lock to `Locked`.<br>After a vault lock is in the `Locked` state, you cannot initiate a new vault lock for the vault.<br>You can abort the vault locking process by calling AbortVaultLock. You can get the state of the vault lock by calling GetVaultLock. For more information about the vault locking process, [Amazon Glacier Vault Lock](https://docs.aws.amazon.com/amazonglacier/latest/dev/vault-lock.html).<br>If this operation is called when the vault lock is in the `InProgress` state, the operation returns an `AccessDeniedException` error. When the vault lock is in the `InProgress` state you must call AbortVaultLock before you can initiate a new vault lock policy.
- HTTP: `POST /{accountId}/vaults/{vaultName}/lock-policy` (success 201)
- CLI: `aws glacier initiate-vault-lock`
- boto3: `initiate_vault_lock` (client `glacier`)
- IAM actions: `glacier:InitiateVaultLock`

Request (`InitiateVaultLockInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID. This value must match the AWS account ID associated with the credentials used to sign the request. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you specify your account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |
| `policy` | [VaultLockPolicy](shapes-1.md#vaultlockpolicy) | payload | no |  | The vault lock policy as a JSON string, which uses "\" as an escape character. |

Response (`InitiateVaultLockOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `lockId` | string | header `x-amz-lock-id` |  | The lock ID, which is used to complete the vault locking process. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `InitiateVaultLock`, lines 3667-3680 of the model file, verbatim): To initiate the vault locking process

```json
          {
            "title": "To initiate the vault locking process",
            "documentation": "The example initiates the vault locking process for the vault named my-vault.",
            "input": {
              "accountId": "-",
              "vaultName": "my-vault",
              "policy": {
                "Policy": "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Sid\":\"Define-vault-lock\",\"Effect\":\"Deny\",\"Principal\":{\"AWS\":\"arn:aws:iam::999999999999:root\"},\"Action\":\"glacier:DeleteArchive\",\"Resource\":\"arn:aws:glacier:us-west-2:999999999999:vaults/examplevault\",\"Condition\":{\"NumericLessThanEquals\":{\"glacier:ArchiveAgeinDays\":\"365\"}}}]}"
              }
            },
            "output": {
              "lockId": "AE863rKkWZU53SLW5be4DUcW"
            }
          }
```

### `ListJobs`

- This operation lists jobs for a vault, including jobs that are in-progress and jobs that have recently finished. The List Job operation returns a list of these jobs sorted by job initiation time.<br>Note:<br>Amazon Glacier retains recently completed jobs for a period before deleting them; however, it eventually removes completed jobs. The output of completed jobs can be retrieved. Retaining completed jobs for a period of time after they have completed enables you to get a job output in the event you miss the job completion notification or your first attempt to download it fails. For example, suppose you start an archive retrieval job to download an archive. After the job completes, you start to download the archive but encounter a network error. In this scenario, you can retry and download the archive while the job exists.<br>The List Jobs operation supports pagination. You should always check the response `Marker` field. If there are no more jobs to list, the `Marker` field is set to `null`. If there are more jobs to list, the `Marker` field is set to a non-null value, which you can use to continue the pagination of the list. To return a list of jobs that begins at a specific job, set the marker request parameter to the `Marker` value for that job that you obtained from a previous List Jobs request.<br>You can set a maximum limit for the number of jobs returned in the response by specifying the `limit` parameter in the request. The default limit is 50. The number of jobs returned might be fewer than the limit, but the number of returned jobs never exceeds the limit.<br>Additionally, you can filter the jobs list returned by specifying the optional `statuscode` parameter or `completed` parameter, or both. Using the `statuscode` parameter, you can specify to return only jobs that match either the `InProgress`, `Succeeded`, or `Failed` status. Using the `completed` parameter, you can specify to return only jobs that were completed (`true`) or jobs that were not completed (`false`).<br>For more information about using this operation, see the documentation for the underlying REST API [List Jobs](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-jobs-get.html).
- HTTP: `GET /{accountId}/vaults/{vaultName}/jobs` (success 200)
- CLI: `aws glacier list-jobs`
- boto3: `list_jobs` (client `glacier`)
- IAM actions: `glacier:ListJobs`
- Paginated: inputToken `marker`, outputToken `Marker`, items `JobList`, pageSize `limit`

Request (`ListJobsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |
| `limit` | integer | query `limit` | no |  | The maximum number of jobs to be returned. The default limit is 50. The number of jobs returned might be fewer than the specified limit, but the number of returned jobs never exceeds the limit. |
| `marker` | string | query `marker` | no |  | An opaque string used for pagination. This value specifies the job at which the listing of jobs should begin. Get the marker value from a previous List Jobs response. You only need to include the marker if you are continuing the pagination of results started in a previous List Jobs request. |
| `statuscode` | string | query `statuscode` | no |  | The type of job status to return. You can specify the following values: `InProgress`, `Succeeded`, or `Failed`. |
| `completed` | string | query `completed` | no |  | The state of the jobs to return. You can specify `true` or `false`. |

Response (`ListJobsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `JobList` | list<[GlacierJobDescription](shapes-1.md#glacierjobdescription)> | body |  | A list of job objects. Each job object contains metadata describing the job. |
| `Marker` | string | body |  | An opaque string used for pagination that specifies the job at which the listing of jobs should begin. You get the `marker` value from a previous List Jobs response. You only need to include the marker if you are continuing the pagination of the results started in a previous List Jobs request. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListMultipartUploads`

- This operation lists in-progress multipart uploads for the specified vault. An in-progress multipart upload is a multipart upload that has been initiated by an InitiateMultipartUpload request, but has not yet been completed or aborted. The list returned in the List Multipart Upload response has no guaranteed order.<br>The List Multipart Uploads operation supports pagination. By default, this operation returns up to 50 multipart uploads in the response. You should always check the response for a `marker` at which to continue the list; if there are no more items the `marker` is `null`. To return a list of multipart uploads that begins at a specific upload, set the `marker` request parameter to the value you obtained from a previous List Multipart Upload request. You can also limit the number of uploads returned in the response by specifying the `limit` parameter in the request.<br>Note the difference between this operation and listing parts (ListParts). The List Multipart Uploads operation lists all multipart uploads for a vault and does not require a multipart upload ID. The List Parts operation requires a multipart upload ID since parts are associated with a single upload.<br>An AWS account has full permission to perform all operations (actions). However, AWS Identity and Access Management (IAM) users don't have any permissions by default. You must grant them explicit permission to perform specific actions. For more information, see [Access Control Using AWS Identity and Access Management (IAM)](https://docs.aws.amazon.com/amazonglacier/latest/dev/using-iam-with-amazon-glacier.html).<br>For conceptual information and the underlying REST API, see [Working with Archives in Amazon Glacier](https://docs.aws.amazon.com/amazonglacier/latest/dev/working-with-archives.html) and [List Multipart Uploads](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-multipart-list-uploads.html) in the Amazon Glacier Developer Guide.
- HTTP: `GET /{accountId}/vaults/{vaultName}/multipart-uploads` (success 200)
- CLI: `aws glacier list-multipart-uploads`
- boto3: `list_multipart_uploads` (client `glacier`)
- IAM actions: `glacier:ListMultipartUploads`
- Paginated: inputToken `marker`, outputToken `Marker`, items `UploadsList`, pageSize `limit`

Request (`ListMultipartUploadsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |
| `limit` | integer | query `limit` | no |  | Specifies the maximum number of uploads returned in the response body. If this value is not specified, the List Uploads operation returns up to 50 uploads. |
| `marker` | string | query `marker` | no |  | An opaque string used for pagination. This value specifies the upload at which the listing of uploads should begin. Get the marker value from a previous List Uploads response. You need only include the marker if you are continuing the pagination of results started in a previous List Uploads request. |

Response (`ListMultipartUploadsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UploadsList` | list<[UploadListElement](shapes-1.md#uploadlistelement)> | body |  | A list of in-progress multipart uploads. |
| `Marker` | string | body |  | An opaque string that represents where to continue pagination of the results. You use the marker in a new List Multipart Uploads request to obtain more uploads in the list. If there are no more uploads, this value is `null`. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListMultipartUploads`, lines 4152-4185 of the model file, verbatim): To list all the in-progress multipart uploads for a vault

```json
          {
            "title": "To list all the in-progress multipart uploads for a vault",
            "documentation": "The example lists all the in-progress multipart uploads for the vault named examplevault.",
            "input": {
              "accountId": "-",
              "vaultName": "examplevault"
            },
            "output": {
              "Marker": "null",
              "UploadsList": [
                {
                  "ArchiveDescription": "archive 1",
                  "CreationDate": "2012-03-19T23:20:59.130Z",
                  "MultipartUploadId": "xsQdFIRsfJr20CW2AbZBKpRZAFTZSJIMtL2hYf8mvp8dM0m4RUzlaqoEye6g3h3ecqB_zqwB7zLDMeSWhwo65re4C4Ev",
                  "PartSizeInBytes": 4194304,
                  "VaultARN": "arn:aws:glacier:us-west-2:012345678901:vaults/examplevault"
                },
                {
                  "ArchiveDescription": "archive 2",
                  "CreationDate": "2012-04-01T15:00:00.000Z",
                  "MultipartUploadId": "nPyGOnyFcx67qqX7E-0tSGiRi88hHMOwOxR-_jNyM6RjVMFfV29lFqZ3rNsSaWBugg6OP92pRtufeHdQH7ClIpSF6uJc",
                  "PartSizeInBytes": 4194304,
                  "VaultARN": "arn:aws:glacier:us-west-2:012345678901:vaults/examplevault"
                },
                {
                  "ArchiveDescription": "archive 3",
                  "CreationDate": "2012-03-20T17:03:43.221Z",
                  "MultipartUploadId": "qt-RBst_7yO8gVIonIBsAxr2t-db0pE4s8MNeGjKjGdNpuU-cdSAcqG62guwV9r5jh5mLyFPzFEitTpNE7iQfHiu1XoV",
                  "PartSizeInBytes": 4194304,
                  "VaultARN": "arn:aws:glacier:us-west-2:012345678901:vaults/examplevault"
                }
              ]
            }
          }
```

### `ListParts`

- This operation lists the parts of an archive that have been uploaded in a specific multipart upload. You can make this request at any time during an in-progress multipart upload before you complete the upload (see CompleteMultipartUpload. List Parts returns an error for completed uploads. The list returned in the List Parts response is sorted by part range.<br>The List Parts operation supports pagination. By default, this operation returns up to 50 uploaded parts in the response. You should always check the response for a `marker` at which to continue the list; if there are no more items the `marker` is `null`. To return a list of parts that begins at a specific part, set the `marker` request parameter to the value you obtained from a previous List Parts request. You can also limit the number of parts returned in the response by specifying the `limit` parameter in the request.<br>An AWS account has full permission to perform all operations (actions). However, AWS Identity and Access Management (IAM) users don't have any permissions by default. You must grant them explicit permission to perform specific actions. For more information, see [Access Control Using AWS Identity and Access Management (IAM)](https://docs.aws.amazon.com/amazonglacier/latest/dev/using-iam-with-amazon-glacier.html).<br>For conceptual information and the underlying REST API, see [Working with Archives in Amazon Glacier](https://docs.aws.amazon.com/amazonglacier/latest/dev/working-with-archives.html) and [List Parts](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-multipart-list-parts.html) in the Amazon Glacier Developer Guide.
- HTTP: `GET /{accountId}/vaults/{vaultName}/multipart-uploads/{uploadId}` (success 200)
- CLI: `aws glacier list-parts`
- boto3: `list_parts` (client `glacier`)
- IAM actions: `glacier:ListParts`
- Paginated: inputToken `marker`, outputToken `Marker`, items `Parts`, pageSize `limit`

Request (`ListPartsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |
| `uploadId` | string | uri | yes |  | The upload ID of the multipart upload. |
| `marker` | string | query `marker` | no |  | An opaque string used for pagination. This value specifies the part at which the listing of parts should begin. Get the marker value from the response of a previous List Parts response. You need only include the marker if you are continuing the pagination of results started in a previous List Parts request. |
| `limit` | integer | query `limit` | no |  | The maximum number of parts to be returned. The default limit is 50. The number of parts returned might be fewer than the specified limit, but the number of returned parts never exceeds the limit. |

Response (`ListPartsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MultipartUploadId` | string | body |  | The ID of the upload to which the parts are associated. |
| `VaultARN` | string | body |  | The Amazon Resource Name (ARN) of the vault to which the multipart upload was initiated. |
| `ArchiveDescription` | string | body |  | The description of the archive that was specified in the Initiate Multipart Upload request. |
| `PartSizeInBytes` | long | body | model default `0` | The part size in bytes. This is the same value that you specified in the Initiate Multipart Upload request. |
| `CreationDate` | string | body |  | The UTC time at which the multipart upload was initiated. |
| `Parts` | list<[PartListElement](shapes-1.md#partlistelement)> | body |  | A list of the part sizes of the multipart upload. Each object in the array contains a `RangeBytes` and `sha256-tree-hash` name/value pair. |
| `Marker` | string | body |  | An opaque string that represents where to continue pagination of the results. You use the marker in a new List Parts request to obtain more jobs in the list. If there are no more parts, this value is `null`. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListParts`, lines 4288-4314 of the model file, verbatim): To list the parts of an archive that have been uploaded in a multipart upload

```json
          {
            "title": "To list the parts of an archive that have been uploaded in a multipart upload",
            "documentation": "The example lists all the parts of a multipart upload.",
            "input": {
              "accountId": "-",
              "vaultName": "examplevault",
              "uploadId": "OW2fM5iVylEpFEMM9_HpKowRapC3vn5sSL39_396UW9zLFUWVrnRHaPjUJddQ5OxSHVXjYtrN47NBZ-khxOjyEXAMPLE"
            },
            "output": {
              "ArchiveDescription": "archive description",
              "CreationDate": "2012-03-20T17:03:43.221Z",
              "Marker": "null",
              "MultipartUploadId": "OW2fM5iVylEpFEMM9_HpKowRapC3vn5sSL39_396UW9zLFUWVrnRHaPjUJddQ5OxSHVXjYtrN47NBZ-khxOjyEXAMPLE",
              "PartSizeInBytes": 4194304,
              "Parts": [
                {
                  "RangeInBytes": "0-4194303",
                  "SHA256TreeHash": "01d34dabf7be316472c93b1ef80721f5d4"
                },
                {
                  "RangeInBytes": "4194304-8388607",
                  "SHA256TreeHash": "0195875365afda349fc21c84c099987164"
                }
              ],
              "VaultARN": "arn:aws:glacier:us-west-2:012345678901:vaults/demo1-vault"
            }
          }
```

### `ListProvisionedCapacity`

- This operation lists the provisioned capacity units for the specified AWS account.
- HTTP: `GET /{accountId}/provisioned-capacity` (success 200)
- CLI: `aws glacier list-provisioned-capacity`
- boto3: `list_provisioned_capacity` (client `glacier`)
- IAM actions: `glacier:ListProvisionedCapacity`

Request (`ListProvisionedCapacityInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '-' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, don't include any hyphens ('-') in the ID. |

Response (`ListProvisionedCapacityOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProvisionedCapacityList` | list<[ProvisionedCapacityDescription](shapes-1.md#provisionedcapacitydescription)> | body |  | The response body contains the following JSON fields. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListProvisionedCapacity`, lines 4453-4473 of the model file, verbatim): To list the provisioned capacity units for an account

```json
          {
            "title": "To list the provisioned capacity units for an account",
            "documentation": "The example lists the provisioned capacity units for an account.",
            "input": {
              "accountId": "-"
            },
            "output": {
              "ProvisionedCapacityList": [
                {
                  "CapacityId": "zSaq7NzHFQDANTfQkDen4V7z",
                  "StartDate": "2016-11-11T20:11:51.095Z",
                  "ExpirationDate": "2016-12-12T00:00:00.000Z"
                },
                {
                  "CapacityId": "yXaq7NzHFQNADTfQkDen4V7z",
                  "StartDate": "2016-12-13T20:11:51.095Z",
                  "ExpirationDate": "2017-01-15T00:00:00.000Z"
                }
              ]
            }
          }
```

### `ListTagsForVault`

- This operation lists all the tags attached to a vault. The operation returns an empty map if there are no tags. For more information about tags, see [Tagging Amazon Glacier Resources](https://docs.aws.amazon.com/amazonglacier/latest/dev/tagging.html).
- HTTP: `GET /{accountId}/vaults/{vaultName}/tags` (success 200)
- CLI: `aws glacier list-tags-for-vault`
- boto3: `list_tags_for_vault` (client `glacier`)
- IAM actions: `glacier:ListTagsForVault`

Request (`ListTagsForVaultInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |

Response (`ListTagsForVaultOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body |  | The tags attached to the vault. Each tag is composed of a key and a value. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListTagsForVault`, lines 4540-4553 of the model file, verbatim): To list the tags for a vault

```json
          {
            "title": "To list the tags for a vault",
            "documentation": "The example lists all the tags attached to the vault examplevault.",
            "input": {
              "accountId": "-",
              "vaultName": "examplevault"
            },
            "output": {
              "Tags": {
                "date": "july2015",
                "id": "1234"
              }
            }
          }
```

### `ListVaults`

- This operation lists all vaults owned by the calling user's account. The list returned in the response is ASCII-sorted by vault name.<br>By default, this operation returns up to 10 items. If there are more vaults to list, the response `marker` field contains the vault Amazon Resource Name (ARN) at which to continue the list with a new List Vaults request; otherwise, the `marker` field is `null`. To return a list of vaults that begins at a specific vault, set the `marker` request parameter to the vault ARN you obtained from a previous List Vaults request. You can also limit the number of vaults returned in the response by specifying the `limit` parameter in the request.<br>An AWS account has full permission to perform all operations (actions). However, AWS Identity and Access Management (IAM) users don't have any permissions by default. You must grant them explicit permission to perform specific actions. For more information, see [Access Control Using AWS Identity and Access Management (IAM)](https://docs.aws.amazon.com/amazonglacier/latest/dev/using-iam-with-amazon-glacier.html).<br>For conceptual information and underlying REST API, see [Retrieving Vault Metadata in Amazon Glacier](https://docs.aws.amazon.com/amazonglacier/latest/dev/retrieving-vault-info.html) and [List Vaults](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-vaults-get.html) in the Amazon Glacier Developer Guide.
- HTTP: `GET /{accountId}/vaults` (success 200)
- CLI: `aws glacier list-vaults`
- boto3: `list_vaults` (client `glacier`)
- IAM actions: `glacier:ListVaults`
- Paginated: inputToken `marker`, outputToken `Marker`, items `VaultList`, pageSize `limit`

Request (`ListVaultsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID. This value must match the AWS account ID associated with the credentials used to sign the request. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you specify your account ID, do not include any hyphens ('-') in the ID. |
| `marker` | string | query `marker` | no |  | A string used for pagination. The marker specifies the vault ARN after which the listing of vaults should begin. |
| `limit` | integer | query `limit` | no |  | The maximum number of vaults to be returned. The default limit is 10. The number of vaults returned might be fewer than the specified limit, but the number of returned vaults never exceeds the limit. |

Response (`ListVaultsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VaultList` | list<[DescribeVaultOutput](shapes-1.md#describevaultoutput)> | body |  | List of vaults. |
| `Marker` | string | body |  | The vault ARN at which to continue pagination of the results. You use the marker in another List Vaults request to obtain more vaults in the list. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListVaults`, lines 4630-4649 of the model file, verbatim): To list all vaults owned by the calling user's account

```json
          {
            "title": "To list all vaults owned by the calling user's account",
            "documentation": "The example lists all vaults owned by the specified AWS account.",
            "input": {
              "accountId": "-",
              "marker": ""
            },
            "output": {
              "VaultList": [
                {
                  "SizeInBytes": 3178496,
                  "VaultARN": "arn:aws:glacier:us-west-2:0123456789012:vaults/my-vault",
                  "LastInventoryDate": "2015-04-07T00:26:19.028Z",
                  "VaultName": "my-vault",
                  "NumberOfArchives": 1,
                  "CreationDate": "2015-04-06T21:23:45.708Z"
                }
              ]
            }
          }
```

### `PurchaseProvisionedCapacity`

- This operation purchases a provisioned capacity unit for an AWS account.
- HTTP: `POST /{accountId}/provisioned-capacity` (success 201)
- CLI: `aws glacier purchase-provisioned-capacity`
- boto3: `purchase_provisioned_capacity` (client `glacier`)
- IAM actions: `glacier:PurchaseProvisionedCapacity`

Request (`PurchaseProvisionedCapacityInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '-' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, don't include any hyphens ('-') in the ID. |

Response (`PurchaseProvisionedCapacityOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `capacityId` | string | header `x-amz-capacity-id` |  | The ID that identifies the provisioned capacity unit. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `PurchaseProvisionedCapacity`, lines 4958-4967 of the model file, verbatim): To purchases a provisioned capacity unit for an AWS account

```json
          {
            "title": "To purchases a provisioned capacity unit for an AWS account",
            "documentation": "The example purchases provisioned capacity unit for an AWS account.",
            "input": {
              "accountId": "-"
            },
            "output": {
              "capacityId": "zSaq7NzHFQDANTfQkDen4V7z"
            }
          }
```

### `RemoveTagsFromVault`

- This operation removes one or more tags from the set of tags attached to a vault. For more information about tags, see [Tagging Amazon Glacier Resources](https://docs.aws.amazon.com/amazonglacier/latest/dev/tagging.html). This operation is idempotent. The operation will be successful, even if there are no tags attached to the vault.
- HTTP: `POST /{accountId}/vaults/{vaultName}/tags?operation=remove` (success 204)
- CLI: `aws glacier remove-tags-from-vault`
- boto3: `remove_tags_from_vault` (client `glacier`)
- IAM actions: `glacier:RemoveTagsFromVault`

Request (`RemoveTagsFromVaultInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |
| `TagKeys` | list<string> | body | no |  | A list of tag keys. Each corresponding tag is removed from the vault. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `RemoveTagsFromVault`, lines 5052-5063 of the model file, verbatim): To remove tags from a vault

```json
          {
            "title": "To remove tags from a vault",
            "documentation": "The example removes two tags from the vault named examplevault.",
            "input": {
              "accountId": "-",
              "vaultName": "examplevault",
              "TagKeys": [
                "examplekey1",
                "examplekey2"
              ]
            }
          }
```

### `SetDataRetrievalPolicy`

- This operation sets and then enacts a data retrieval policy in the region specified in the PUT request. You can set one policy per region for an AWS account. The policy is enacted within a few minutes of a successful PUT operation.<br>The set policy operation does not affect retrieval jobs that were in progress before the policy was enacted. For more information about data retrieval policies, see [Amazon Glacier Data Retrieval Policies](https://docs.aws.amazon.com/amazonglacier/latest/dev/data-retrieval-policy.html).
- HTTP: `PUT /{accountId}/policies/data-retrieval` (success 204)
- CLI: `aws glacier set-data-retrieval-policy`
- boto3: `set_data_retrieval_policy` (client `glacier`)
- IAM actions: `glacier:SetDataRetrievalPolicy`

Request (`SetDataRetrievalPolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID. This value must match the AWS account ID associated with the credentials used to sign the request. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you specify your account ID, do not include any hyphens ('-') in the ID. |
| `Policy` | [DataRetrievalPolicy](shapes-1.md#dataretrievalpolicy) | body | no |  | The data retrieval policy in JSON format. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `SetDataRetrievalPolicy`, lines 5300-5314 of the model file, verbatim): To set and then enact a data retrieval policy 

```json
          {
            "title": "To set and then enact a data retrieval policy ",
            "documentation": "The example sets and then enacts a data retrieval policy.",
            "input": {
              "accountId": "-",
              "Policy": {
                "Rules": [
                  {
                    "Strategy": "BytesPerHour",
                    "BytesPerHour": 10737418240
                  }
                ]
              }
            }
          }
```

### `SetVaultAccessPolicy`

- This operation configures an access policy for a vault and will overwrite an existing policy. To configure a vault access policy, send a PUT request to the `access-policy` subresource of the vault. An access policy is specific to a vault and is also called a vault subresource. You can set one access policy per vault and the policy can be up to 20 KB in size. For more information about vault access policies, see [Amazon Glacier Access Control with Vault Access Policies](https://docs.aws.amazon.com/amazonglacier/latest/dev/vault-access-policy.html).
- HTTP: `PUT /{accountId}/vaults/{vaultName}/access-policy` (success 204)
- CLI: `aws glacier set-vault-access-policy`
- boto3: `set_vault_access_policy` (client `glacier`)
- IAM actions: `glacier:SetVaultAccessPolicy`

Request (`SetVaultAccessPolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |
| `policy` | [VaultAccessPolicy](shapes-1.md#vaultaccesspolicy) | payload | no |  | The vault access policy as a JSON string. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `SetVaultAccessPolicy`, lines 5374-5384 of the model file, verbatim): To set the access-policy on a vault

```json
          {
            "title": "To set the access-policy on a vault",
            "documentation": "The example configures an access policy for the vault named examplevault.",
            "input": {
              "accountId": "-",
              "vaultName": "examplevault",
              "policy": {
                "Policy": "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Sid\":\"Define-owner-access-rights\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::999999999999:root\"},\"Action\":\"glacier:DeleteArchive\",\"Resource\":\"arn:aws:glacier:us-west-2:999999999999:vaults/examplevault\"}]}"
              }
            }
          }
```

### `SetVaultNotifications`

- This operation configures notifications that will be sent when specific events happen to a vault. By default, you don't get any notifications.<br>To configure vault notifications, send a PUT request to the `notification-configuration` subresource of the vault. The request should include a JSON document that provides an Amazon SNS topic and specific events for which you want Amazon Glacier to send notifications to the topic.<br>Amazon SNS topics must grant permission to the vault to be allowed to publish notifications to the topic. You can configure a vault to publish a notification for the following vault events:<br>- ArchiveRetrievalCompleted This event occurs when a job that was initiated for an archive retrieval is completed (InitiateJob). The status of the completed job can be "Succeeded" or "Failed". The notification sent to the SNS topic is the same output as returned from DescribeJob.<br>- InventoryRetrievalCompleted This event occurs when a job that was initiated for an inventory retrieval is completed (InitiateJob). The status of the completed job can be "Succeeded" or "Failed". The notification sent to the SNS topic is the same output as returned from DescribeJob.<br>An AWS account has full permission to perform all operations (actions). However, AWS Identity and Access Management (IAM) users don't have any permissions by default. You must grant them explicit permission to perform specific actions. For more information, see [Access Control Using AWS Identity and Access Management (IAM)](https://docs.aws.amazon.com/amazonglacier/latest/dev/using-iam-with-amazon-glacier.html).<br>For conceptual information and underlying REST API, see [Configuring Vault Notifications in Amazon Glacier](https://docs.aws.amazon.com/amazonglacier/latest/dev/configuring-notifications.html) and [Set Vault Notification Configuration](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-vault-notifications-put.html) in the Amazon Glacier Developer Guide.
- HTTP: `PUT /{accountId}/vaults/{vaultName}/notification-configuration` (success 204)
- CLI: `aws glacier set-vault-notifications`
- boto3: `set_vault_notifications` (client `glacier`)
- IAM actions: `glacier:SetVaultNotifications`

Request (`SetVaultNotificationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |
| `vaultNotificationConfig` | [VaultNotificationConfig](shapes-1.md#vaultnotificationconfig) | payload | no |  | Provides options for specifying notification configuration. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `SetVaultNotifications`, lines 5453-5467 of the model file, verbatim): To configure a vault to post a message to an Amazon SNS topic when jobs complete

```json
          {
            "title": "To configure a vault to post a message to an Amazon SNS topic when jobs complete",
            "documentation": "The example sets the examplevault notification configuration.",
            "input": {
              "accountId": "-",
              "vaultName": "examplevault",
              "vaultNotificationConfig": {
                "Events": [
                  "ArchiveRetrievalCompleted",
                  "InventoryRetrievalCompleted"
                ],
                "SNSTopic": "arn:aws:sns:us-west-2:012345678901:mytopic"
              }
            }
          }
```

### `UploadArchive`

- This operation adds an archive to a vault. This is a synchronous operation, and for a successful upload, your data is durably persisted. Amazon Glacier returns the archive ID in the `x-amz-archive-id` header of the response.<br>You must use the archive ID to access your data in Amazon Glacier. After you upload an archive, you should save the archive ID returned so that you can retrieve or delete the archive later. Besides saving the archive ID, you can also index it and give it a friendly name to allow for better searching. You can also use the optional archive description field to specify how the archive is referred to in an external index of archives, such as you might create in Amazon DynamoDB. You can also get the vault inventory to obtain a list of archive IDs in a vault. For more information, see InitiateJob.<br>You must provide a SHA256 tree hash of the data you are uploading. For information about computing a SHA256 tree hash, see [Computing Checksums](https://docs.aws.amazon.com/amazonglacier/latest/dev/checksum-calculations.html).<br>You can optionally specify an archive description of up to 1,024 printable ASCII characters. You can get the archive description when you either retrieve the archive or get the vault inventory. For more information, see InitiateJob. Amazon Glacier does not interpret the description in any way. An archive description does not need to be unique. You cannot use the description to retrieve or sort the archive list.<br>Archives are immutable. After you upload an archive, you cannot edit the archive or its description.<br>An AWS account has full permission to perform all operations (actions). However, AWS Identity and Access Management (IAM) users don't have any permissions by default. You must grant them explicit permission to perform specific actions. For more information, see [Access Control Using AWS Identity and Access Management (IAM)](https://docs.aws.amazon.com/amazonglacier/latest/dev/using-iam-with-amazon-glacier.html).<br>For conceptual information and underlying REST API, see [Uploading an Archive in Amazon Glacier](https://docs.aws.amazon.com/amazonglacier/latest/dev/uploading-an-archive.html) and [Upload Archive](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-archive-post.html) in the Amazon Glacier Developer Guide.
- HTTP: `POST /{accountId}/vaults/{vaultName}/archives` (success 201)
- CLI: `aws glacier upload-archive`
- boto3: `upload_archive` (client `glacier`)
- IAM actions: `glacier:UploadArchive`

Request (`UploadArchiveInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vaultName` | string | uri | yes |  | The name of the vault. |
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens ('-') in the ID. |
| `archiveDescription` | string | header `x-amz-archive-description` | no |  | The optional description of the archive you are uploading. |
| `checksum` | string | header `x-amz-sha256-tree-hash` | no |  | The SHA256 tree hash of the data being uploaded. |
| `body` | blob | payload | no | model default `""` | The data to upload. |

Response (`ArchiveCreationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `location` | string | header `Location` |  | The relative URI path of the newly added archive resource. |
| `checksum` | string | header `x-amz-sha256-tree-hash` |  | The checksum of the archive computed by Amazon Glacier. |
| `archiveId` | string | header `x-amz-archive-id` |  | The ID of the archive. This value is also included as part of the location. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`RequestTimeoutException`](shapes-1.md#requesttimeoutexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `UploadArchive`, lines 5638-5653 of the model file, verbatim): To upload an archive

```json
          {
            "title": "To upload an archive",
            "documentation": "The example adds an archive to a vault.",
            "input": {
              "vaultName": "my-vault",
              "accountId": "-",
              "archiveDescription": "",
              "checksum": "",
              "body": "example-data-to-upload"
            },
            "output": {
              "archiveId": "kKB7ymWJVpPSwhGP6ycSOAekp9ZYe_--zM_mw6k76ZFGEIWQX-ybtRDvc2VkPSDtfKmQrj0IRQLSGsNuDp-AJVlu2ccmDSyDUmZwKbwbpAdGATGDiB3hHO0bjbGehXTcApVud_wyDw",
              "checksum": "969fb39823836d81f0cc028195fcdbcbbe76cdde932d4646fa7de5f21e18aa67",
              "location": "/0123456789012/vaults/my-vault/archives/kKB7ymWJVpPSwhGP6ycSOAekp9ZYe_--zM_mw6k76ZFGEIWQX-ybtRDvc2VkPSDtfKmQrj0IRQLSGsNuDp-AJVlu2ccmDSyDUmZwKbwbpAdGATGDiB3hHO0bjbGehXTcApVud_wyDw"
            }
          }
```

### `UploadMultipartPart`

- This operation uploads a part of an archive. You can upload archive parts in any order. You can also upload them in parallel. You can upload up to 10,000 parts for a multipart upload.<br>Amazon Glacier rejects your upload part request if any of the following conditions is true:<br>- SHA256 tree hash does not matchTo ensure that part data is not corrupted in transmission, you compute a SHA256 tree hash of the part and include it in your request. Upon receiving the part data, Amazon Glacier also computes a SHA256 tree hash. If these hash values don't match, the operation fails. For information about computing a SHA256 tree hash, see [Computing Checksums](https://docs.aws.amazon.com/amazonglacier/latest/dev/checksum-calculations.html).<br>- Part size does not matchThe size of each part except the last must match the size specified in the corresponding InitiateMultipartUpload request. The size of the last part must be the same size as, or smaller than, the specified size.<br>Note:<br>If you upload a part whose size is smaller than the part size you specified in your initiate multipart upload request and that part is not the last part, then the upload part request will succeed. However, the subsequent Complete Multipart Upload request will fail.<br>- Range does not alignThe byte range value in the request does not align with the part size specified in the corresponding initiate request. For example, if you specify a part size of 4194304 bytes (4 MB), then 0 to 4194303 bytes (4 MB - 1) and 4194304 (4 MB) to 8388607 (8 MB - 1) are valid part ranges. However, if you set a range value of 2 MB to 6 MB, the range does not align with the part size and the upload will fail.<br>This operation is idempotent. If you upload the same part multiple times, the data included in the most recent request overwrites the previously uploaded data.<br>An AWS account has full permission to perform all operations (actions). However, AWS Identity and Access Management (IAM) users don't have any permissions by default. You must grant them explicit permission to perform specific actions. For more information, see [Access Control Using AWS Identity and Access Management (IAM)](https://docs.aws.amazon.com/amazonglacier/latest/dev/using-iam-with-amazon-glacier.html).<br>For conceptual information and underlying REST API, see [Uploading Large Archives in Parts (Multipart Upload)](https://docs.aws.amazon.com/amazonglacier/latest/dev/uploading-archive-mpu.html) and [Upload Part](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-upload-part.html) in the Amazon Glacier Developer Guide.
- HTTP: `PUT /{accountId}/vaults/{vaultName}/multipart-uploads/{uploadId}` (success 204)
- CLI: `aws glacier upload-multipart-part`
- boto3: `upload_multipart_part` (client `glacier`)
- IAM actions: `glacier:UploadMultipartPart`

Request (`UploadMultipartPartInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes |  | The `AccountId` value is the AWS account ID of the account that owns the vault. You can either specify an AWS account ID or optionally a single '`-`' (hyphen), in which case Amazon Glacier uses the AWS account ID associated with the credentials used to sign the request. If you use an account ID, do not include any hyphens ('-') in the ID. |
| `vaultName` | string | uri | yes |  | The name of the vault. |
| `uploadId` | string | uri | yes |  | The upload ID of the multipart upload. |
| `checksum` | string | header `x-amz-sha256-tree-hash` | no |  | The SHA256 tree hash of the data being uploaded. |
| `range` | string | header `Content-Range` | no |  | Identifies the range of bytes in the assembled archive that will be uploaded in this part. Amazon Glacier uses this information to assemble the archive in the proper sequence. The format of this header follows RFC 2616. An example header is Content-Range:bytes 0-4194303/\*. |
| `body` | blob | payload | no | model default `""` | The data to upload. |

Response (`UploadMultipartPartOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `checksum` | string | header `x-amz-sha256-tree-hash` |  | The SHA256 tree hash that Amazon Glacier computed for the uploaded part. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`NoLongerSupportedException`](shapes-1.md#nolongersupportedexception), [`RequestTimeoutException`](shapes-1.md#requesttimeoutexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `UploadMultipartPart`, lines 5779-5793 of the model file, verbatim): To upload the first part of an archive

```json
          {
            "title": "To upload the first part of an archive",
            "documentation": "The example uploads the first 1 MiB (1024 x 1024 bytes) part of an archive.",
            "input": {
              "accountId": "-",
              "vaultName": "examplevault",
              "uploadId": "19gaRezEXAMPLES6Ry5YYdqthHOC_kGRCT03L9yetr220UmPtBYKk-OssZtLqyFu7sY1_lR7vgFuJV6NtcV5zpsJ",
              "checksum": "c06f7cd4baacb087002a99a5f48bf953",
              "range": "bytes 0-1048575/*",
              "body": "part1"
            },
            "output": {
              "checksum": "c06f7cd4baacb087002a99a5f48bf953"
            }
          }
```

## Notes

- Availability: the model description of the error `NoLongerSupportedException`, which all 33 operations of this model list, says "Returned if the request was made by a customer with no Amazon Glacier storage. The request is denied as the API is no longer supported for new customers. Please use Amazon S3 Glacier storage classes instead.".
- Availability: the Amazon Glacier Developer Guide page "API Reference for Amazon Glacier" (https://docs.aws.amazon.com/amazonglacier/latest/dev/amazon-glacier-api.html, retrieved 2026-12-18) states "Amazon Glacier (original standalone vault-based service) is no longer accepting new customers." and "Your existing data will remain secure and accessible in Amazon Glacier indefinitely. No migration is required."
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/glacier/service/2012-06-01/glacier-2012-06-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_glacier.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/glacier/2012-06-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/glacier/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
