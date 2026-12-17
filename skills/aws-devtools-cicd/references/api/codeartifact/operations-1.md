---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeartifact/service/2018-09-22/codeartifact-2018-09-22.json
---

# CodeArtifact operations (codeartifact)

## Signature / Usage

Operations of `codeartifact` (sdkId `codeartifact`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateExternalConnection`, built from the `smithy.api#http` trait; no values or body.

```http
POST /v1/repository/external-connection HTTP/1.1
```

## Options / Props

### `AssociateExternalConnection`

- Adds an existing external connection to a repository. One external connection is allowed per repository.<br>Note:<br>A repository can have one or more upstream repositories, or an external connection.
- HTTP: `POST /v1/repository/external-connection` (success 200)
- CLI: `aws codeartifact associate-external-connection`
- boto3: `associate_external_connection` (client `codeartifact`)
- IAM actions: `codeartifact:AssociateExternalConnection`

Request (`AssociateExternalConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the repository. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `repository` | string | query `repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository to which the external connection is added. |
| `externalConnection` | string | query `external-connection` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-:]{1,99}$` | The name of the external connection to add to the repository. The following values are supported:<br>- `public:npmjs` - for the npm public repository.<br>- `public:nuget-org` - for the NuGet Gallery.<br>- `public:pypi` - for the Python Package Index.<br>- `public:maven-central` - for Maven Central.<br>- `public:maven-googleandroid` - for the Google Android repository.<br>- `public:maven-gradleplugins` - for the Gradle plugins repository.<br>- `public:maven-commonsware` - for the CommonsWare Android repository.<br>- `public:maven-clojars` - for the Clojars repository.<br>- `public:ruby-gems-org` - for RubyGems.org.<br>- `public:crates-io` - for Crates.io. |

Response (`AssociateExternalConnectionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `repository` | [RepositoryDescription](shapes-1.md#repositorydescription) | body |  | Information about the connected repository after processing the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CopyPackageVersions`

- Copies package versions from one repository to another repository in the same domain.<br>Note:<br>You must specify `versions` or `versionRevisions`. You cannot specify both.
- HTTP: `POST /v1/package/versions/copy` (success 200)
- CLI: `aws codeartifact copy-package-versions`
- boto3: `copy_package_versions` (client `codeartifact`)
- IAM actions: `codeartifact:CopyPackageVersions`

Request (`CopyPackageVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the source and destination repositories. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `sourceRepository` | string | query `source-repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository that contains the package versions to be copied. |
| `destinationRepository` | string | query `destination-repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository into which package versions are copied. |
| `format` | [PackageFormat](shapes-1.md#packageformat) | query `format` | yes |  | The format of the package versions to be copied. |
| `namespace` | string | query `namespace` | no | length 1..255; pattern `^[^#/\s]+$` | The namespace of the package versions to be copied. The package component that specifies its namespace depends on its type. For example:<br>Note:<br>The namespace is required when copying package versions of the following formats:<br>- Maven<br>- Swift<br>- generic<br>- The namespace of a Maven package version is its `groupId`.<br>- The namespace of an npm or Swift package version is its `scope`.<br>- The namespace of a generic package is its `namespace`.<br>- Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. |
| `package` | string | query `package` | yes | length 1..255; pattern `^[^#/\s]+$` | The name of the package that contains the versions to be copied. |
| `versions` | list<string> | body | no | length 0..100 | The versions of the package to be copied.<br>Note:<br>You must specify `versions` or `versionRevisions`. You cannot specify both. |
| `versionRevisions` | map<string, string> | body | no |  | A list of key-value pairs. The keys are package versions and the values are package version revisions. A `CopyPackageVersion` operation succeeds if the specified versions in the source repository match the specified package version revision.<br>Note:<br>You must specify `versions` or `versionRevisions`. You cannot specify both. |
| `allowOverwrite` | boolean | body | no |  | Set to true to overwrite a package version that already exists in the destination repository. If set to false and the package version already exists in the destination repository, the package version is returned in the `failedVersions` field of the response with an `ALREADY_EXISTS` error code. |
| `includeFromUpstream` | boolean | body | no |  | Set to true to copy packages from repositories that are upstream from the source repository to the destination repository. The default setting is false. For more information, see [Working with upstream repositories](https://docs.aws.amazon.com/codeartifact/latest/ug/repos-upstream.html). |

Response (`CopyPackageVersionsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `successfulVersions` | map<string, [SuccessfulPackageVersionInfo](shapes-1.md#successfulpackageversioninfo)> | body |  | A list of the package versions that were successfully copied to your repository. |
| `failedVersions` | map<string, [PackageVersionError](shapes-1.md#packageversionerror)> | body |  | A map of package versions that failed to copy and their error codes. The possible error codes are in the `PackageVersionError` data type. They are:<br>- `ALREADY_EXISTS`<br>- `MISMATCHED_REVISION`<br>- `MISMATCHED_STATUS`<br>- `NOT_ALLOWED`<br>- `NOT_FOUND`<br>- `SKIPPED` |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateDomain`

- Creates a domain. CodeArtifact domains make it easier to manage multiple repositories across an organization. You can use a domain to apply permissions across many repositories owned by different Amazon Web Services accounts. An asset is stored only once in a domain, even if it's in multiple repositories.<br>Although you can have multiple domains, we recommend a single production domain that contains all published artifacts so that your development teams can find and share packages. You can use a second pre-production domain to test changes to the production domain configuration.
- HTTP: `POST /v1/domain` (success 200)
- CLI: `aws codeartifact create-domain`
- boto3: `create_domain` (client `codeartifact`)
- IAM actions: `codeartifact:CreateDomain`

Request (`CreateDomainRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain to create. All domain names in an Amazon Web Services Region that are in the same Amazon Web Services account must be unique. The domain name is used as the prefix in DNS hostnames. Do not use sensitive information in a domain name because it is publicly discoverable. |
| `encryptionKey` | string | body | no | length 1..1011; pattern `^\S+$` | The encryption key for the domain. This is used to encrypt content stored in a domain. An encryption key can be a key ID, a key Amazon Resource Name (ARN), a key alias, or a key alias ARN. To specify an `encryptionKey`, your IAM role must have `kms:DescribeKey` and `kms:CreateGrant` permissions on the encryption key that is used. For more information, see [DescribeKey](https://docs.aws.amazon.com/kms/latest/APIReference/API_DescribeKey.html#API_DescribeKey_RequestSyntax) in the Key Management Service API Reference and [Key Management Service API Permissions Reference](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) in the Key Management Service Developer Guide.<br>Important:<br>CodeArtifact supports only symmetric CMKs. Do not associate an asymmetric CMK with your domain. For more information, see [Using symmetric and asymmetric keys](https://docs.aws.amazon.com/kms/latest/developerguide/symmetric-asymmetric.html) in the Key Management Service Developer Guide. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..200 | One or more tag key-value pairs for the domain. |

Response (`CreateDomainResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domain` | [DomainDescription](shapes-1.md#domaindescription) | body |  | Contains information about the created domain after processing the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreatePackageGroup`

- Creates a package group. For more information about creating package groups, including example CLI commands, see [Create a package group](https://docs.aws.amazon.com/codeartifact/latest/ug/create-package-group.html) in the CodeArtifact User Guide.
- HTTP: `POST /v1/package-group` (success 200)
- CLI: `aws codeartifact create-package-group`
- boto3: `create_package_group` (client `codeartifact`)
- IAM actions: `codeartifact:CreatePackageGroup`

Request (`CreatePackageGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain in which you want to create a package group. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `packageGroup` | string | body | yes | length 2..520; pattern `^[^\p{C}\p{IsWhitespace}]+$` | The pattern of the package group to create. The pattern is also the identifier of the package group. |
| `contactInfo` | string | body | no | length 0..1000; pattern `^\P{C}*$` | The contact information for the created package group. |
| `description` | string | body | no | length 0..1000; pattern `^\P{C}*$` | A description of the package group. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..200 | One or more tag key-value pairs for the package group. |

Response (`CreatePackageGroupResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `packageGroup` | [PackageGroupDescription](shapes-1.md#packagegroupdescription) | body |  | Information about the created package group after processing the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateRepository`

- Creates a repository.
- HTTP: `POST /v1/repository` (success 200)
- CLI: `aws codeartifact create-repository`
- boto3: `create_repository` (client `codeartifact`)
- IAM actions: `codeartifact:CreateRepository`

Request (`CreateRepositoryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the created repository. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `repository` | string | query `repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository to create. |
| `description` | string | body | no | length 0..1000; pattern `^\P{C}*$` | A description of the created repository. |
| `upstreams` | list<[UpstreamRepository](shapes-1.md#upstreamrepository)> | body | no |  | A list of upstream repositories to associate with the repository. The order of the upstream repositories in the list determines their priority order when CodeArtifact looks for a requested package version. For more information, see [Working with upstream repositories](https://docs.aws.amazon.com/codeartifact/latest/ug/repos-upstream.html). |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..200 | One or more tag key-value pairs for the repository. |

Response (`CreateRepositoryResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `repository` | [RepositoryDescription](shapes-1.md#repositorydescription) | body |  | Information about the created repository after processing the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteDomain`

- Deletes a domain. You cannot delete a domain that contains repositories. If you want to delete a domain with repositories, first delete its repositories.
- HTTP: `DELETE /v1/domain` (success 200)
- CLI: `aws codeartifact delete-domain`
- boto3: `delete_domain` (client `codeartifact`)
- IAM actions: `codeartifact:DeleteDomain`

Request (`DeleteDomainRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain to delete. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |

Response (`DeleteDomainResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domain` | [DomainDescription](shapes-1.md#domaindescription) | body |  | Contains information about the deleted domain after processing the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteDomainPermissionsPolicy`

- Deletes the resource policy set on a domain.
- HTTP: `DELETE /v1/domain/permissions/policy` (success 200)
- CLI: `aws codeartifact delete-domain-permissions-policy`
- boto3: `delete_domain_permissions_policy` (client `codeartifact`)
- IAM actions: `codeartifact:DeleteDomainPermissionsPolicy`

Request (`DeleteDomainPermissionsPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain associated with the resource policy to be deleted. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `policyRevision` | string | query `policy-revision` | no | length 1..100; pattern `^\S+$` | The current revision of the resource policy to be deleted. This revision is used for optimistic locking, which prevents others from overwriting your changes to the domain's resource policy. |

Response (`DeleteDomainPermissionsPolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | [ResourcePolicy](shapes-1.md#resourcepolicy) | body |  | Information about the deleted resource policy after processing the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeletePackage`

- Deletes a package and all associated package versions. A deleted package cannot be restored. To delete one or more package versions, use the [DeletePackageVersions](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_DeletePackageVersions.html) API.
- HTTP: `DELETE /v1/package` (success 200)
- CLI: `aws codeartifact delete-package`
- boto3: `delete_package` (client `codeartifact`)
- IAM actions: `codeartifact:DeletePackage`

Request (`DeletePackageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the package to delete. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `repository` | string | query `repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository that contains the package to delete. |
| `format` | [PackageFormat](shapes-1.md#packageformat) | query `format` | yes |  | The format of the requested package to delete. |
| `namespace` | string | query `namespace` | no | length 1..255; pattern `^[^#/\s]+$` | The namespace of the package to delete. The package component that specifies its namespace depends on its type. For example:<br>Note:<br>The namespace is required when deleting packages of the following formats:<br>- Maven<br>- Swift<br>- generic<br>- The namespace of a Maven package version is its `groupId`.<br>- The namespace of an npm or Swift package version is its `scope`.<br>- The namespace of a generic package is its `namespace`.<br>- Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. |
| `package` | string | query `package` | yes | length 1..255; pattern `^[^#/\s]+$` | The name of the package to delete. |

Response (`DeletePackageResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `deletedPackage` | [PackageSummary](shapes-1.md#packagesummary) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeletePackageGroup`

- Deletes a package group. Deleting a package group does not delete packages or package versions associated with the package group. When a package group is deleted, the direct child package groups will become children of the package group's direct parent package group. Therefore, if any of the child groups are inheriting any settings from the parent, those settings could change.
- HTTP: `DELETE /v1/package-group` (success 200)
- CLI: `aws codeartifact delete-package-group`
- boto3: `delete_package_group` (client `codeartifact`)
- IAM actions: `codeartifact:DeletePackageGroup`
- Idempotent

Request (`DeletePackageGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The domain that contains the package group to be deleted. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `packageGroup` | string | query `package-group` | yes |  | The pattern of the package group to be deleted. |

Response (`DeletePackageGroupResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `packageGroup` | [PackageGroupDescription](shapes-1.md#packagegroupdescription) | body |  | Information about the deleted package group after processing the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeletePackageVersions`

- Deletes one or more versions of a package. A deleted package version cannot be restored in your repository. If you want to remove a package version from your repository and be able to restore it later, set its status to `Archived`. Archived packages cannot be downloaded from a repository and don't show up with list package APIs (for example, [ListPackageVersions](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_ListPackageVersions.html)), but you can restore them using [UpdatePackageVersionsStatus](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_UpdatePackageVersionsStatus.html).
- HTTP: `POST /v1/package/versions/delete` (success 200)
- CLI: `aws codeartifact delete-package-versions`
- boto3: `delete_package_versions` (client `codeartifact`)
- IAM actions: `codeartifact:DeletePackageVersions`

Request (`DeletePackageVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the package to delete. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `repository` | string | query `repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository that contains the package versions to delete. |
| `format` | [PackageFormat](shapes-1.md#packageformat) | query `format` | yes |  | The format of the package versions to delete. |
| `namespace` | string | query `namespace` | no | length 1..255; pattern `^[^#/\s]+$` | The namespace of the package versions to be deleted. The package component that specifies its namespace depends on its type. For example:<br>Note:<br>The namespace is required when deleting package versions of the following formats:<br>- Maven<br>- Swift<br>- generic<br>- The namespace of a Maven package version is its `groupId`.<br>- The namespace of an npm or Swift package version is its `scope`.<br>- The namespace of a generic package is its `namespace`.<br>- Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. |
| `package` | string | query `package` | yes | length 1..255; pattern `^[^#/\s]+$` | The name of the package with the versions to delete. |
| `versions` | list<string> | body | yes | length 0..100 | An array of strings that specify the versions of the package to delete. |
| `expectedStatus` | [PackageVersionStatus](shapes-1.md#packageversionstatus) | body | no |  | The expected status of the package version to delete. |

Response (`DeletePackageVersionsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `successfulVersions` | map<string, [SuccessfulPackageVersionInfo](shapes-1.md#successfulpackageversioninfo)> | body |  | A list of the package versions that were successfully deleted. The status of every successful version will be `Deleted`. |
| `failedVersions` | map<string, [PackageVersionError](shapes-1.md#packageversionerror)> | body |  | A `PackageVersionError` object that contains a map of errors codes for the deleted package that failed. The possible error codes are:<br>- `ALREADY_EXISTS`<br>- `MISMATCHED_REVISION`<br>- `MISMATCHED_STATUS`<br>- `NOT_ALLOWED`<br>- `NOT_FOUND`<br>- `SKIPPED` |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRepository`

- Deletes a repository.
- HTTP: `DELETE /v1/repository` (success 200)
- CLI: `aws codeartifact delete-repository`
- boto3: `delete_repository` (client `codeartifact`)
- IAM actions: `codeartifact:DeleteRepository`

Request (`DeleteRepositoryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the repository to delete. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `repository` | string | query `repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository to delete. |

Response (`DeleteRepositoryResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `repository` | [RepositoryDescription](shapes-1.md#repositorydescription) | body |  | Information about the deleted repository after processing the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRepositoryPermissionsPolicy`

- Deletes the resource policy that is set on a repository. After a resource policy is deleted, the permissions allowed and denied by the deleted policy are removed. The effect of deleting a resource policy might not be immediate.<br>Important:<br>Use `DeleteRepositoryPermissionsPolicy` with caution. After a policy is deleted, Amazon Web Services users, roles, and accounts lose permissions to perform the repository actions granted by the deleted policy.
- HTTP: `DELETE /v1/repository/permissions/policies` (success 200)
- CLI: `aws codeartifact delete-repository-permissions-policy`
- boto3: `delete_repository_permissions_policy` (client `codeartifact`)
- IAM actions: `codeartifact:DeleteRepositoryPermissionsPolicy`

Request (`DeleteRepositoryPermissionsPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the repository associated with the resource policy to be deleted. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `repository` | string | query `repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository that is associated with the resource policy to be deleted |
| `policyRevision` | string | query `policy-revision` | no | length 1..100; pattern `^\S+$` | The revision of the repository's resource policy to be deleted. This revision is used for optimistic locking, which prevents others from accidentally overwriting your changes to the repository's resource policy. |

Response (`DeleteRepositoryPermissionsPolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | [ResourcePolicy](shapes-1.md#resourcepolicy) | body |  | Information about the deleted policy after processing the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeDomain`

- Returns a [DomainDescription](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_DomainDescription.html) object that contains information about the requested domain.
- HTTP: `GET /v1/domain` (success 200)
- CLI: `aws codeartifact describe-domain`
- boto3: `describe_domain` (client `codeartifact`)
- IAM actions: `codeartifact:DescribeDomain`

Request (`DescribeDomainRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | A string that specifies the name of the requested domain. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |

Response (`DescribeDomainResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domain` | [DomainDescription](shapes-1.md#domaindescription) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribePackage`

- Returns a [PackageDescription](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_PackageDescription.html) object that contains information about the requested package.
- HTTP: `GET /v1/package` (success 200)
- CLI: `aws codeartifact describe-package`
- boto3: `describe_package` (client `codeartifact`)
- IAM actions: `codeartifact:DescribePackage`

Request (`DescribePackageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the repository that contains the package. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `repository` | string | query `repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository that contains the requested package. |
| `format` | [PackageFormat](shapes-1.md#packageformat) | query `format` | yes |  | A format that specifies the type of the requested package. |
| `namespace` | string | query `namespace` | no | length 1..255; pattern `^[^#/\s]+$` | The namespace of the requested package. The package component that specifies its namespace depends on its type. For example:<br>Note:<br>The namespace is required when requesting packages of the following formats:<br>- Maven<br>- Swift<br>- generic<br>- The namespace of a Maven package version is its `groupId`.<br>- The namespace of an npm or Swift package version is its `scope`.<br>- The namespace of a generic package is its `namespace`.<br>- Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. |
| `package` | string | query `package` | yes | length 1..255; pattern `^[^#/\s]+$` | The name of the requested package. |

Response (`DescribePackageResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `package` | [PackageDescription](shapes-1.md#packagedescription) | body |  | A [PackageDescription](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_PackageDescription.html) object that contains information about the requested package. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribePackageGroup`

- Returns a [PackageGroupDescription](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_PackageGroupDescription.html) object that contains information about the requested package group.
- HTTP: `GET /v1/package-group` (success 200)
- CLI: `aws codeartifact describe-package-group`
- boto3: `describe_package_group` (client `codeartifact`)
- IAM actions: `codeartifact:DescribePackageGroup`

Request (`DescribePackageGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the package group. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `packageGroup` | string | query `package-group` | yes | length 2..520; pattern `^[^\p{C}\p{IsWhitespace}]+$` | The pattern of the requested package group. |

Response (`DescribePackageGroupResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `packageGroup` | [PackageGroupDescription](shapes-1.md#packagegroupdescription) | body |  | A [PackageGroupDescription](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_PackageGroupDescription.html) object that contains information about the requested package group. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribePackageVersion`

- Returns a [PackageVersionDescription](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_PackageVersionDescription.html) object that contains information about the requested package version.
- HTTP: `GET /v1/package/version` (success 200)
- CLI: `aws codeartifact describe-package-version`
- boto3: `describe_package_version` (client `codeartifact`)
- IAM actions: `codeartifact:DescribePackageVersion`

Request (`DescribePackageVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the repository that contains the package version. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `repository` | string | query `repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository that contains the package version. |
| `format` | [PackageFormat](shapes-1.md#packageformat) | query `format` | yes |  | A format that specifies the type of the requested package version. |
| `namespace` | string | query `namespace` | no | length 1..255; pattern `^[^#/\s]+$` | The namespace of the requested package version. The package component that specifies its namespace depends on its type. For example:<br>Note:<br>The namespace is required when requesting package versions of the following formats:<br>- Maven<br>- Swift<br>- generic<br>- The namespace of a Maven package version is its `groupId`.<br>- The namespace of an npm or Swift package version is its `scope`.<br>- The namespace of a generic package is its `namespace`.<br>- Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. |
| `package` | string | query `package` | yes | length 1..255; pattern `^[^#/\s]+$` | The name of the requested package version. |
| `packageVersion` | string | query `version` | yes | length 1..255; pattern `^[^#/\s]+$` | A string that contains the package version (for example, `3.5.2`). |

Response (`DescribePackageVersionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `packageVersion` | [PackageVersionDescription](shapes-1.md#packageversiondescription) | body |  | A [PackageVersionDescription](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_PackageVersionDescription.html) object that contains information about the requested package version. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeRepository`

- Returns a `RepositoryDescription` object that contains detailed information about the requested repository.
- HTTP: `GET /v1/repository` (success 200)
- CLI: `aws codeartifact describe-repository`
- boto3: `describe_repository` (client `codeartifact`)
- IAM actions: `codeartifact:DescribeRepository`

Request (`DescribeRepositoryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the repository to describe. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `repository` | string | query `repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | A string that specifies the name of the requested repository. |

Response (`DescribeRepositoryResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `repository` | [RepositoryDescription](shapes-1.md#repositorydescription) | body |  | A `RepositoryDescription` object that contains the requested repository information. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisassociateExternalConnection`

- Removes an existing external connection from a repository.
- HTTP: `DELETE /v1/repository/external-connection` (success 200)
- CLI: `aws codeartifact disassociate-external-connection`
- boto3: `disassociate_external_connection` (client `codeartifact`)
- IAM actions: `codeartifact:DisassociateExternalConnection`

Request (`DisassociateExternalConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the repository from which to remove the external repository. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `repository` | string | query `repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository from which the external connection will be removed. |
| `externalConnection` | string | query `external-connection` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-:]{1,99}$` | The name of the external connection to be removed from the repository. |

Response (`DisassociateExternalConnectionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `repository` | [RepositoryDescription](shapes-1.md#repositorydescription) | body |  | The repository associated with the removed external connection. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisposePackageVersions`

- Deletes the assets in package versions and sets the package versions' status to `Disposed`. A disposed package version cannot be restored in your repository because its assets are deleted.<br>To view all disposed package versions in a repository, use [ListPackageVersions](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_ListPackageVersions.html) and set the [status](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_ListPackageVersions.html#API_ListPackageVersions_RequestSyntax) parameter to `Disposed`.<br>To view information about a disposed package version, use [DescribePackageVersion](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_DescribePackageVersion.html).
- HTTP: `POST /v1/package/versions/dispose` (success 200)
- CLI: `aws codeartifact dispose-package-versions`
- boto3: `dispose_package_versions` (client `codeartifact`)
- IAM actions: `codeartifact:DisposePackageVersions`

Request (`DisposePackageVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the repository you want to dispose. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `repository` | string | query `repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository that contains the package versions you want to dispose. |
| `format` | [PackageFormat](shapes-1.md#packageformat) | query `format` | yes |  | A format that specifies the type of package versions you want to dispose. |
| `namespace` | string | query `namespace` | no | length 1..255; pattern `^[^#/\s]+$` | The namespace of the package versions to be disposed. The package component that specifies its namespace depends on its type. For example:<br>Note:<br>The namespace is required when disposing package versions of the following formats:<br>- Maven<br>- Swift<br>- generic<br>- The namespace of a Maven package version is its `groupId`.<br>- The namespace of an npm or Swift package version is its `scope`.<br>- The namespace of a generic package is its `namespace`.<br>- Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. |
| `package` | string | query `package` | yes | length 1..255; pattern `^[^#/\s]+$` | The name of the package with the versions you want to dispose. |
| `versions` | list<string> | body | yes | length 0..100 | The versions of the package you want to dispose. |
| `versionRevisions` | map<string, string> | body | no |  | The revisions of the package versions you want to dispose. |
| `expectedStatus` | [PackageVersionStatus](shapes-1.md#packageversionstatus) | body | no |  | The expected status of the package version to dispose. |

Response (`DisposePackageVersionsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `successfulVersions` | map<string, [SuccessfulPackageVersionInfo](shapes-1.md#successfulpackageversioninfo)> | body |  | A list of the package versions that were successfully disposed. |
| `failedVersions` | map<string, [PackageVersionError](shapes-1.md#packageversionerror)> | body |  | A `PackageVersionError` object that contains a map of errors codes for the disposed package versions that failed. The possible error codes are:<br>- `ALREADY_EXISTS`<br>- `MISMATCHED_REVISION`<br>- `MISMATCHED_STATUS`<br>- `NOT_ALLOWED`<br>- `NOT_FOUND`<br>- `SKIPPED` |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAssociatedPackageGroup`

- Returns the most closely associated package group to the specified package. This API does not require that the package exist in any repository in the domain. As such, `GetAssociatedPackageGroup` can be used to see which package group's origin configuration applies to a package before that package is in a repository. This can be helpful to check if public packages are blocked without ingesting them.<br>For information package group association and matching, see [Package group definition syntax and matching behavior](https://docs.aws.amazon.com/codeartifact/latest/ug/package-group-definition-syntax-matching-behavior.html) in the CodeArtifact User Guide.
- HTTP: `GET /v1/get-associated-package-group` (success 200)
- CLI: `aws codeartifact get-associated-package-group`
- boto3: `get_associated_package_group` (client `codeartifact`)
- IAM actions: `codeartifact:GetAssociatedPackageGroup`

Request (`GetAssociatedPackageGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the package from which to get the associated package group. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `format` | [PackageFormat](shapes-1.md#packageformat) | query `format` | yes |  | The format of the package from which to get the associated package group. |
| `namespace` | string | query `namespace` | no | length 1..255; pattern `^[^#/\s]+$` | The namespace of the package from which to get the associated package group. The package component that specifies its namespace depends on its type. For example:<br>Note:<br>The namespace is required when getting associated package groups from packages of the following formats:<br>- Maven<br>- Swift<br>- generic<br>- The namespace of a Maven package version is its `groupId`.<br>- The namespace of an npm or Swift package version is its `scope`.<br>- The namespace of a generic package is its `namespace`.<br>- Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. |
| `package` | string | query `package` | yes | length 1..255; pattern `^[^#/\s]+$` | The package from which to get the associated package group. |

Response (`GetAssociatedPackageGroupResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `packageGroup` | [PackageGroupDescription](shapes-1.md#packagegroupdescription) | body |  | The package group that is associated with the requested package. |
| `associationType` | [PackageGroupAssociationType](shapes-1.md#packagegroupassociationtype) | body |  | Describes the strength of the association between the package and package group. A strong match is also known as an exact match, and a weak match is known as a relative match. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAuthorizationToken`

- Generates a temporary authorization token for accessing repositories in the domain. This API requires the `codeartifact:GetAuthorizationToken` and `sts:GetServiceBearerToken` permissions. For more information about authorization tokens, see [CodeArtifact authentication and tokens](https://docs.aws.amazon.com/codeartifact/latest/ug/tokens-authentication.html).<br>Note:<br>CodeArtifact authorization tokens are valid for a period of 12 hours when created with the `login` command. You can call `login` periodically to refresh the token. When you create an authorization token with the `GetAuthorizationToken` API, you can set a custom authorization period, up to a maximum of 12 hours, with the `durationSeconds` parameter.<br>The authorization period begins after `login` or `GetAuthorizationToken` is called. If `login` or `GetAuthorizationToken` is called while assuming a role, the token lifetime is independent of the maximum session duration of the role. For example, if you call `sts assume-role` and specify a session duration of 15 minutes, then generate a CodeArtifact authorization token, the token will be valid for the full authorization period even though this is longer than the 15-minute session duration.<br>See [Using IAM Roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use.html) for more information on controlling session duration.
- HTTP: `POST /v1/authorization-token` (success 200)
- CLI: `aws codeartifact get-authorization-token`
- boto3: `get_authorization_token` (client `codeartifact`)
- IAM actions: `codeartifact:GetAuthorizationToken`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `sts:GetServiceBearerToken`

Request (`GetAuthorizationTokenRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that is in scope for the generated authorization token. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `durationSeconds` | long | query `duration` | no | range 0..43200 | The time, in seconds, that the generated authorization token is valid. Valid values are `0` and any number between `900` (15 minutes) and `43200` (12 hours). A value of `0` will set the expiration of the authorization token to the same expiration of the user's role's temporary credentials. |

Response (`GetAuthorizationTokenResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `authorizationToken` | string | body |  | The returned authentication token. |
| `expiration` | timestamp | body |  | A timestamp that specifies the date and time the authorization token expires. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDomainPermissionsPolicy`

- Returns the resource policy attached to the specified domain.<br>Note:<br>The policy is a resource-based policy, not an identity-based policy. For more information, see [Identity-based policies and resource-based policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_identity-vs-resource.html) in the IAM User Guide.
- HTTP: `GET /v1/domain/permissions/policy` (success 200)
- CLI: `aws codeartifact get-domain-permissions-policy`
- boto3: `get_domain_permissions_policy` (client `codeartifact`)
- IAM actions: `codeartifact:GetDomainPermissionsPolicy`

Request (`GetDomainPermissionsPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain to which the resource policy is attached. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |

Response (`GetDomainPermissionsPolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | [ResourcePolicy](shapes-1.md#resourcepolicy) | body |  | The returned resource policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetPackageVersionAsset`

- Returns an asset (or file) that is in a package. For example, for a Maven package version, use `GetPackageVersionAsset` to download a `JAR` file, a `POM` file, or any other assets in the package version.
- HTTP: `GET /v1/package/version/asset` (success 200)
- CLI: `aws codeartifact get-package-version-asset`
- boto3: `get_package_version_asset` (client `codeartifact`)
- IAM actions: `codeartifact:GetPackageVersionAsset`

Request (`GetPackageVersionAssetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the repository that contains the package version with the requested asset. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `repository` | string | query `repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The repository that contains the package version with the requested asset. |
| `format` | [PackageFormat](shapes-1.md#packageformat) | query `format` | yes |  | A format that specifies the type of the package version with the requested asset file. |
| `namespace` | string | query `namespace` | no | length 1..255; pattern `^[^#/\s]+$` | The namespace of the package version with the requested asset file. The package component that specifies its namespace depends on its type. For example:<br>Note:<br>The namespace is required when requesting assets from package versions of the following formats:<br>- Maven<br>- Swift<br>- generic<br>- The namespace of a Maven package version is its `groupId`.<br>- The namespace of an npm or Swift package version is its `scope`.<br>- The namespace of a generic package is its `namespace`.<br>- Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. |
| `package` | string | query `package` | yes | length 1..255; pattern `^[^#/\s]+$` | The name of the package that contains the requested asset. |
| `packageVersion` | string | query `version` | yes | length 1..255; pattern `^[^#/\s]+$` | A string that contains the package version (for example, `3.5.2`). |
| `asset` | string | query `asset` | yes | length 1..255; pattern `^\P{C}+$` | The name of the requested asset. |
| `packageVersionRevision` | string | query `revision` | no | length 1..50; pattern `^\S+$` | The name of the package version revision that contains the requested asset. |

Response (`GetPackageVersionAssetResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `asset` | blob | payload | model default `""` | The binary file, or asset, that is downloaded. |
| `assetName` | string | header `X-AssetName` | length 1..255; pattern `^\P{C}+$` | The name of the asset that is downloaded. |
| `packageVersion` | string | header `X-PackageVersion` | length 1..255; pattern `^[^#/\s]+$` | A string that contains the package version (for example, `3.5.2`). |
| `packageVersionRevision` | string | header `X-PackageVersionRevision` | length 1..50; pattern `^\S+$` | The name of the package version revision that contains the downloaded asset. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetPackageVersionReadme`

- Gets the readme file or descriptive text for a package version.<br>The returned text might contain formatting. For example, it might contain formatting for Markdown or reStructuredText.
- HTTP: `GET /v1/package/version/readme` (success 200)
- CLI: `aws codeartifact get-package-version-readme`
- boto3: `get_package_version_readme` (client `codeartifact`)
- IAM actions: `codeartifact:GetPackageVersionReadme`

Request (`GetPackageVersionReadmeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the repository that contains the package version with the requested readme file. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `repository` | string | query `repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The repository that contains the package with the requested readme file. |
| `format` | [PackageFormat](shapes-1.md#packageformat) | query `format` | yes |  | A format that specifies the type of the package version with the requested readme file. |
| `namespace` | string | query `namespace` | no | length 1..255; pattern `^[^#/\s]+$` | The namespace of the package version with the requested readme file. The package component that specifies its namespace depends on its type. For example:<br>Note:<br>The namespace is required when requesting the readme from package versions of the following formats:<br>- Maven<br>- Swift<br>- generic<br>- The namespace of a Maven package version is its `groupId`.<br>- The namespace of an npm or Swift package version is its `scope`.<br>- The namespace of a generic package is its `namespace`.<br>- Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. |
| `package` | string | query `package` | yes | length 1..255; pattern `^[^#/\s]+$` | The name of the package version that contains the requested readme file. |
| `packageVersion` | string | query `version` | yes | length 1..255; pattern `^[^#/\s]+$` | A string that contains the package version (for example, `3.5.2`). |

Response (`GetPackageVersionReadmeResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `format` | [PackageFormat](shapes-1.md#packageformat) | body |  | The format of the package with the requested readme file. |
| `namespace` | string | body | length 1..255; pattern `^[^#/\s]+$` | The namespace of the package version with the requested readme file. The package component that specifies its namespace depends on its type. For example:<br>- The namespace of a Maven package version is its `groupId`.<br>- The namespace of an npm or Swift package version is its `scope`.<br>- The namespace of a generic package is its `namespace`.<br>- Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. |
| `package` | string | body | length 1..255; pattern `^[^#/\s]+$` | The name of the package that contains the returned readme file. |
| `version` | string | body | length 1..255; pattern `^[^#/\s]+$` | The version of the package with the requested readme file. |
| `versionRevision` | string | body | length 1..50; pattern `^\S+$` | The current revision associated with the package version. |
| `readme` | string | body |  | The text of the returned readme file. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRepositoryEndpoint`

- Returns the endpoint of a repository for a specific package format. A repository has one endpoint for each package format:<br>- `cargo`<br>- `generic`<br>- `maven`<br>- `npm`<br>- `nuget`<br>- `pypi`<br>- `ruby`<br>- `swift`
- HTTP: `GET /v1/repository/endpoint` (success 200)
- CLI: `aws codeartifact get-repository-endpoint`
- boto3: `get_repository_endpoint` (client `codeartifact`)
- IAM actions: `codeartifact:GetRepositoryEndpoint`

Request (`GetRepositoryEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the repository. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain that contains the repository. It does not include dashes or spaces. |
| `repository` | string | query `repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository. |
| `format` | [PackageFormat](shapes-1.md#packageformat) | query `format` | yes |  | Returns which endpoint of a repository to return. A repository has one endpoint for each package format. |
| `endpointType` | [EndpointType](shapes-1.md#endpointtype) | query `endpointType` | no |  | A string that specifies the type of endpoint. |

Response (`GetRepositoryEndpointResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `repositoryEndpoint` | string | body |  | A string that specifies the URL of the returned endpoint. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRepositoryPermissionsPolicy`

- Returns the resource policy that is set on a repository.
- HTTP: `GET /v1/repository/permissions/policy` (success 200)
- CLI: `aws codeartifact get-repository-permissions-policy`
- boto3: `get_repository_permissions_policy` (client `codeartifact`)
- IAM actions: `codeartifact:GetRepositoryPermissionsPolicy`

Request (`GetRepositoryPermissionsPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain containing the repository whose associated resource policy is to be retrieved. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `repository` | string | query `repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository whose associated resource policy is to be retrieved. |

Response (`GetRepositoryPermissionsPolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | [ResourcePolicy](shapes-1.md#resourcepolicy) | body |  | The returned resource policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAllowedRepositoriesForGroup`

- Lists the repositories in the added repositories list of the specified restriction type for a package group. For more information about restriction types and added repository lists, see [Package group origin controls](https://docs.aws.amazon.com/codeartifact/latest/ug/package-group-origin-controls.html) in the CodeArtifact User Guide.
- HTTP: `GET /v1/package-group-allowed-repositories` (success 200)
- CLI: `aws codeartifact list-allowed-repositories-for-group`
- boto3: `list_allowed_repositories_for_group` (client `codeartifact`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `allowedRepositories`, pageSize `maxResults`

Request (`ListAllowedRepositoriesForGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the package group from which to list allowed repositories. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `packageGroup` | string | query `package-group` | yes | length 2..520; pattern `^[^\p{C}\p{IsWhitespace}]+$` | The pattern of the package group from which to list allowed repositories. |
| `originRestrictionType` | [PackageGroupOriginRestrictionType](shapes-1.md#packagegrouporiginrestrictiontype) | query `originRestrictionType` | yes |  | The origin configuration restriction type of which to list allowed repositories. |
| `maxResults` | integer | query `max-results` | no | range 1..1000 | The maximum number of results to return per page. |
| `nextToken` | string | query `next-token` | no | length 1..2000; pattern `^\S+$` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |

Response (`ListAllowedRepositoriesForGroupResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `allowedRepositories` | list<string> | body |  | The list of allowed repositories for the package group and origin configuration restriction type. |
| `nextToken` | string | body | length 1..2000; pattern `^\S+$` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAssociatedPackages`

- Returns a list of packages associated with the requested package group. For information package group association and matching, see [Package group definition syntax and matching behavior](https://docs.aws.amazon.com/codeartifact/latest/ug/package-group-definition-syntax-matching-behavior.html) in the CodeArtifact User Guide.
- HTTP: `GET /v1/list-associated-packages` (success 200)
- CLI: `aws codeartifact list-associated-packages`
- boto3: `list_associated_packages` (client `codeartifact`)
- IAM actions: `codeartifact:ListAssociatedPackages`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `packages`, pageSize `maxResults`

Request (`ListAssociatedPackagesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the package group from which to list associated packages. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `packageGroup` | string | query `package-group` | yes | length 2..520; pattern `^[^\p{C}\p{IsWhitespace}]+$` | The pattern of the package group from which to list associated packages. |
| `maxResults` | integer | query `max-results` | no | range 1..1000 | The maximum number of results to return per page. |
| `nextToken` | string | query `next-token` | no | length 1..2000; pattern `^\S+$` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `preview` | boolean | query `preview` | no |  | When this flag is included, `ListAssociatedPackages` will return a list of packages that would be associated with a package group, even if it does not exist. |

Response (`ListAssociatedPackagesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `packages` | list<[AssociatedPackage](shapes-1.md#associatedpackage)> | body |  | The list of packages associated with the requested package group. |
| `nextToken` | string | body | length 1..2000; pattern `^\S+$` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDomains`

- Returns a list of [DomainSummary](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_DomainSummary.html) objects for all domains owned by the Amazon Web Services account that makes this call. Each returned `DomainSummary` object contains information about a domain.
- HTTP: `POST /v1/domains` (success 200)
- CLI: `aws codeartifact list-domains`
- boto3: `list_domains` (client `codeartifact`)
- IAM actions: `codeartifact:ListDomains`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `domains`, pageSize `maxResults`

Request (`ListDomainsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of results to return per page. |
| `nextToken` | string | body | no | length 1..2000; pattern `^\S+$` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |

Response (`ListDomainsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domains` | list<[DomainSummary](shapes-1.md#domainsummary)> | body |  | The returned list of [DomainSummary](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_DomainSummary.html) objects. |
| `nextToken` | string | body | length 1..2000; pattern `^\S+$` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPackageGroups`

- Returns a list of package groups in the requested domain.
- HTTP: `POST /v1/package-groups` (success 200)
- CLI: `aws codeartifact list-package-groups`
- boto3: `list_package_groups` (client `codeartifact`)
- IAM actions: `codeartifact:ListPackageGroups`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `packageGroups`, pageSize `maxResults`

Request (`ListPackageGroupsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The domain for which you want to list package groups. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `maxResults` | integer | query `max-results` | no | range 1..1000 | The maximum number of results to return per page. |
| `nextToken` | string | query `next-token` | no | length 1..2000; pattern `^\S+$` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `prefix` | string | query `prefix` | no | length 0..520; pattern `^\P{C}*$` | A prefix for which to search package groups. When included, `ListPackageGroups` will return only package groups with patterns that match the prefix. |

Response (`ListPackageGroupsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `packageGroups` | list<[PackageGroupSummary](shapes-1.md#packagegroupsummary)> | body |  | The list of package groups in the requested domain. |
| `nextToken` | string | body | length 1..2000; pattern `^\S+$` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPackageVersionAssets`

- Returns a list of [AssetSummary](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_AssetSummary.html) objects for assets in a package version.
- HTTP: `POST /v1/package/version/assets` (success 200)
- CLI: `aws codeartifact list-package-version-assets`
- boto3: `list_package_version_assets` (client `codeartifact`)
- IAM actions: `codeartifact:ListPackageVersionAssets`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `assets`, pageSize `maxResults`

Request (`ListPackageVersionAssetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the repository associated with the package version assets. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `repository` | string | query `repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository that contains the package that contains the requested package version assets. |
| `format` | [PackageFormat](shapes-1.md#packageformat) | query `format` | yes |  | The format of the package that contains the requested package version assets. |
| `namespace` | string | query `namespace` | no | length 1..255; pattern `^[^#/\s]+$` | The namespace of the package version that contains the requested package version assets. The package component that specifies its namespace depends on its type. For example:<br>Note:<br>The namespace is required requesting assets from package versions of the following formats:<br>- Maven<br>- Swift<br>- generic<br>- The namespace of a Maven package version is its `groupId`.<br>- The namespace of an npm or Swift package version is its `scope`.<br>- The namespace of a generic package is its `namespace`.<br>- Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. |
| `package` | string | query `package` | yes | length 1..255; pattern `^[^#/\s]+$` | The name of the package that contains the requested package version assets. |
| `packageVersion` | string | query `version` | yes | length 1..255; pattern `^[^#/\s]+$` | A string that contains the package version (for example, `3.5.2`). |
| `maxResults` | integer | query `max-results` | no | range 1..1000 | The maximum number of results to return per page. |
| `nextToken` | string | query `next-token` | no | length 1..2000; pattern `^\S+$` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |

Response (`ListPackageVersionAssetsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `format` | [PackageFormat](shapes-1.md#packageformat) | body |  | The format of the package that contains the requested package version assets. |
| `namespace` | string | body | length 1..255; pattern `^[^#/\s]+$` | The namespace of the package version that contains the requested package version assets. The package component that specifies its namespace depends on its type. For example:<br>- The namespace of a Maven package version is its `groupId`.<br>- The namespace of an npm or Swift package version is its `scope`.<br>- The namespace of a generic package is its `namespace`.<br>- Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. |
| `package` | string | body | length 1..255; pattern `^[^#/\s]+$` | The name of the package that contains the requested package version assets. |
| `version` | string | body | length 1..255; pattern `^[^#/\s]+$` | The version of the package associated with the requested assets. |
| `versionRevision` | string | body | length 1..50; pattern `^\S+$` | The current revision associated with the package version. |
| `nextToken` | string | body | length 1..2000; pattern `^\S+$` | If there are additional results, this is the token for the next set of results. |
| `assets` | list<[AssetSummary](shapes-1.md#assetsummary)> | body |  | The returned list of [AssetSummary](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_AssetSummary.html) objects. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPackageVersionDependencies`

- Returns the direct dependencies for a package version. The dependencies are returned as [PackageDependency](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_PackageDependency.html) objects. CodeArtifact extracts the dependencies for a package version from the metadata file for the package format (for example, the `package.json` file for npm packages and the `pom.xml` file for Maven). Any package version dependencies that are not listed in the configuration file are not returned.
- HTTP: `POST /v1/package/version/dependencies` (success 200)
- CLI: `aws codeartifact list-package-version-dependencies`
- boto3: `list_package_version_dependencies` (client `codeartifact`)
- IAM actions: `codeartifact:ListPackageVersionDependencies`

Request (`ListPackageVersionDependenciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the repository that contains the requested package version dependencies. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `repository` | string | query `repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository that contains the requested package version. |
| `format` | [PackageFormat](shapes-1.md#packageformat) | query `format` | yes |  | The format of the package with the requested dependencies. |
| `namespace` | string | query `namespace` | no | length 1..255; pattern `^[^#/\s]+$` | The namespace of the package version with the requested dependencies. The package component that specifies its namespace depends on its type. For example:<br>Note:<br>The namespace is required when listing dependencies from package versions of the following formats:<br>- Maven<br>- The namespace of a Maven package version is its `groupId`.<br>- The namespace of an npm package version is its `scope`.<br>- Python and NuGet package versions do not contain a corresponding component, package versions of those formats do not have a namespace. |
| `package` | string | query `package` | yes | length 1..255; pattern `^[^#/\s]+$` | The name of the package versions' package. |
| `packageVersion` | string | query `version` | yes | length 1..255; pattern `^[^#/\s]+$` | A string that contains the package version (for example, `3.5.2`). |
| `nextToken` | string | query `next-token` | no | length 1..2000; pattern `^\S+$` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |

Response (`ListPackageVersionDependenciesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `format` | [PackageFormat](shapes-1.md#packageformat) | body |  | A format that specifies the type of the package that contains the returned dependencies. |
| `namespace` | string | body | length 1..255; pattern `^[^#/\s]+$` | The namespace of the package version that contains the returned dependencies. The package component that specifies its namespace depends on its type. For example:<br>Note:<br>The namespace is required when listing dependencies from package versions of the following formats:<br>- Maven<br>- The namespace of a Maven package version is its `groupId`.<br>- The namespace of an npm package version is its `scope`.<br>- Python and NuGet package versions do not contain a corresponding component, package versions of those formats do not have a namespace. |
| `package` | string | body | length 1..255; pattern `^[^#/\s]+$` | The name of the package that contains the returned package versions dependencies. |
| `version` | string | body | length 1..255; pattern `^[^#/\s]+$` | The version of the package that is specified in the request. |
| `versionRevision` | string | body | length 1..50; pattern `^\S+$` | The current revision associated with the package version. |
| `nextToken` | string | body | length 1..2000; pattern `^\S+$` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `dependencies` | list<[PackageDependency](shapes-1.md#packagedependency)> | body |  | The returned list of [PackageDependency](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_PackageDependency.html) objects. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPackageVersions`

- Returns a list of [PackageVersionSummary](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_PackageVersionSummary.html) objects for package versions in a repository that match the request parameters. Package versions of all statuses will be returned by default when calling `list-package-versions` with no `--status` parameter.
- HTTP: `POST /v1/package/versions` (success 200)
- CLI: `aws codeartifact list-package-versions`
- boto3: `list_package_versions` (client `codeartifact`)
- IAM actions: `codeartifact:ListPackageVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `versions`, pageSize `maxResults`

Request (`ListPackageVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the repository that contains the requested package versions. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `repository` | string | query `repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository that contains the requested package versions. |
| `format` | [PackageFormat](shapes-1.md#packageformat) | query `format` | yes |  | The format of the package versions you want to list. |
| `namespace` | string | query `namespace` | no | length 1..255; pattern `^[^#/\s]+$` | The namespace of the package that contains the requested package versions. The package component that specifies its namespace depends on its type. For example:<br>Note:<br>The namespace is required when deleting package versions of the following formats:<br>- Maven<br>- Swift<br>- generic<br>- The namespace of a Maven package version is its `groupId`.<br>- The namespace of an npm or Swift package version is its `scope`.<br>- The namespace of a generic package is its `namespace`.<br>- Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. |
| `package` | string | query `package` | yes | length 1..255; pattern `^[^#/\s]+$` | The name of the package for which you want to request package versions. |
| `status` | [PackageVersionStatus](shapes-1.md#packageversionstatus) | query `status` | no |  | A string that filters the requested package versions by status. |
| `sortBy` | [PackageVersionSortType](shapes-1.md#packageversionsorttype) | query `sortBy` | no |  | How to sort the requested list of package versions. |
| `maxResults` | integer | query `max-results` | no | range 1..1000 | The maximum number of results to return per page. |
| `nextToken` | string | query `next-token` | no | length 1..2000; pattern `^\S+$` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `originType` | [PackageVersionOriginType](shapes-1.md#packageversionorigintype) | query `originType` | no |  | The `originType` used to filter package versions. Only package versions with the provided `originType` will be returned. |

Response (`ListPackageVersionsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `defaultDisplayVersion` | string | body | length 1..255; pattern `^[^#/\s]+$` | The default package version to display. This depends on the package format:<br>- For Maven and PyPI packages, it's the most recently published package version.<br>- For npm packages, it's the version referenced by the `latest` tag. If the `latest` tag is not set, it's the most recently published package version. |
| `format` | [PackageFormat](shapes-1.md#packageformat) | body |  | A format of the package. |
| `namespace` | string | body | length 1..255; pattern `^[^#/\s]+$` | The namespace of the package that contains the requested package versions. The package component that specifies its namespace depends on its type. For example:<br>- The namespace of a Maven package version is its `groupId`.<br>- The namespace of an npm or Swift package version is its `scope`.<br>- The namespace of a generic package is its `namespace`.<br>- Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. |
| `package` | string | body | length 1..255; pattern `^[^#/\s]+$` | The name of the package. |
| `versions` | list<[PackageVersionSummary](shapes-1.md#packageversionsummary)> | body |  | The returned list of [PackageVersionSummary](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_PackageVersionSummary.html) objects. |
| `nextToken` | string | body | length 1..2000; pattern `^\S+$` | If there are additional results, this is the token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPackages`

- Returns a list of [PackageSummary](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_PackageSummary.html) objects for packages in a repository that match the request parameters.
- HTTP: `POST /v1/packages` (success 200)
- CLI: `aws codeartifact list-packages`
- boto3: `list_packages` (client `codeartifact`)
- IAM actions: `codeartifact:ListPackages`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `packages`, pageSize `maxResults`

Request (`ListPackagesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the repository that contains the requested packages. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `repository` | string | query `repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository that contains the requested packages. |
| `format` | [PackageFormat](shapes-1.md#packageformat) | query `format` | no |  | The format used to filter requested packages. Only packages from the provided format will be returned. |
| `namespace` | string | query `namespace` | no | length 1..255; pattern `^[^#/\s]+$` | The namespace prefix used to filter requested packages. Only packages with a namespace that starts with the provided string value are returned. Note that although this option is called `--namespace` and not `--namespace-prefix`, it has prefix-matching behavior.<br>Each package format uses namespace as follows:<br>- The namespace of a Maven package version is its `groupId`.<br>- The namespace of an npm or Swift package version is its `scope`.<br>- The namespace of a generic package is its `namespace`.<br>- Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. |
| `packagePrefix` | string | query `package-prefix` | no | length 1..255; pattern `^[^#/\s]+$` | A prefix used to filter requested packages. Only packages with names that start with `packagePrefix` are returned. |
| `maxResults` | integer | query `max-results` | no | range 1..1000 | The maximum number of results to return per page. |
| `nextToken` | string | query `next-token` | no | length 1..2000; pattern `^\S+$` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `publish` | [AllowPublish](shapes-1.md#allowpublish) | query `publish` | no |  | The value of the `Publish` package origin control restriction used to filter requested packages. Only packages with the provided restriction are returned. For more information, see [PackageOriginRestrictions](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_PackageOriginRestrictions.html). |
| `upstream` | [AllowUpstream](shapes-1.md#allowupstream) | query `upstream` | no |  | The value of the `Upstream` package origin control restriction used to filter requested packages. Only packages with the provided restriction are returned. For more information, see [PackageOriginRestrictions](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_PackageOriginRestrictions.html). |

Response (`ListPackagesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `packages` | list<[PackageSummary](shapes-1.md#packagesummary)> | body |  | The list of returned [PackageSummary](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_PackageSummary.html) objects. |
| `nextToken` | string | body | length 1..2000; pattern `^\S+$` | If there are additional results, this is the token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRepositories`

- Returns a list of [RepositorySummary](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_RepositorySummary.html) objects. Each `RepositorySummary` contains information about a repository in the specified Amazon Web Services account and that matches the input parameters.
- HTTP: `POST /v1/repositories` (success 200)
- CLI: `aws codeartifact list-repositories`
- boto3: `list_repositories` (client `codeartifact`)
- IAM actions: `codeartifact:ListRepositories`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `repositories`, pageSize `maxResults`

Request (`ListRepositoriesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `repositoryPrefix` | string | query `repository-prefix` | no | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | A prefix used to filter returned repositories. Only repositories with names that start with `repositoryPrefix` are returned. |
| `maxResults` | integer | query `max-results` | no | range 1..1000 | The maximum number of results to return per page. |
| `nextToken` | string | query `next-token` | no | length 1..2000; pattern `^\S+$` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |

Response (`ListRepositoriesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `repositories` | list<[RepositorySummary](shapes-1.md#repositorysummary)> | body |  | The returned list of [RepositorySummary](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_RepositorySummary.html) objects. |
| `nextToken` | string | body | length 1..2000; pattern `^\S+$` | If there are additional results, this is the token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRepositoriesInDomain`

- Returns a list of [RepositorySummary](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_RepositorySummary.html) objects. Each `RepositorySummary` contains information about a repository in the specified domain and that matches the input parameters.
- HTTP: `POST /v1/domain/repositories` (success 200)
- CLI: `aws codeartifact list-repositories-in-domain`
- boto3: `list_repositories_in_domain` (client `codeartifact`)
- IAM actions: `codeartifact:ListRepositoriesInDomain`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `repositories`, pageSize `maxResults`

Request (`ListRepositoriesInDomainRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the returned list of repositories. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `administratorAccount` | string | query `administrator-account` | no | length 12..12; pattern `^[0-9]{12}$` | Filter the list of repositories to only include those that are managed by the Amazon Web Services account ID. |
| `repositoryPrefix` | string | query `repository-prefix` | no | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | A prefix used to filter returned repositories. Only repositories with names that start with `repositoryPrefix` are returned. |
| `maxResults` | integer | query `max-results` | no | range 1..1000 | The maximum number of results to return per page. |
| `nextToken` | string | query `next-token` | no | length 1..2000; pattern `^\S+$` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |

Response (`ListRepositoriesInDomainResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `repositories` | list<[RepositorySummary](shapes-1.md#repositorysummary)> | body |  | The returned list of repositories. |
| `nextToken` | string | body | length 1..2000; pattern `^\S+$` | If there are additional results, this is the token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSubPackageGroups`

- Returns a list of direct children of the specified package group.<br>For information package group hierarchy, see [Package group definition syntax and matching behavior](https://docs.aws.amazon.com/codeartifact/latest/ug/package-group-definition-syntax-matching-behavior.html) in the CodeArtifact User Guide.
- HTTP: `POST /v1/package-groups/sub-groups` (success 200)
- CLI: `aws codeartifact list-sub-package-groups`
- boto3: `list_sub_package_groups` (client `codeartifact`)
- IAM actions: `codeartifact:ListSubPackageGroups`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `packageGroups`, pageSize `maxResults`

Request (`ListSubPackageGroupsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain which contains the package group from which to list sub package groups. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `packageGroup` | string | query `package-group` | yes | length 2..520; pattern `^[^\p{C}\p{IsWhitespace}]+$` | The pattern of the package group from which to list sub package groups. |
| `maxResults` | integer | query `max-results` | no | range 1..1000 | The maximum number of results to return per page. |
| `nextToken` | string | query `next-token` | no | length 1..2000; pattern `^\S+$` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |

Response (`ListSubPackageGroupsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `packageGroups` | list<[PackageGroupSummary](shapes-1.md#packagegroupsummary)> | body |  | A list of sub package groups for the requested package group. |
| `nextToken` | string | body | length 1..2000; pattern `^\S+$` | If there are additional results, this is the token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Gets information about Amazon Web Services tags for a specified Amazon Resource Name (ARN) in CodeArtifact.
- HTTP: `POST /v1/tags` (success 200)
- CLI: `aws codeartifact list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `codeartifact`)
- IAM actions: `codeartifact:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | query `resourceArn` | yes | length 1..1011; pattern `^\S+$` | The Amazon Resource Name (ARN) of the resource to get tags for. |

Response (`ListTagsForResourceResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | list<[Tag](shapes-1.md#tag)> | body | length 0..200 | A list of tag key and value pairs associated with the specified resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PublishPackageVersion`

- Creates a new package version containing one or more assets (or files).<br>The `unfinished` flag can be used to keep the package version in the `Unfinished` state until all of its assets have been uploaded (see [Package version status](https://docs.aws.amazon.com/codeartifact/latest/ug/packages-overview.html#package-version-status.html#package-version-status) in the CodeArtifact user guide). To set the package version’s status to `Published`, omit the `unfinished` flag when uploading the final asset, or set the status using [UpdatePackageVersionStatus](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_UpdatePackageVersionsStatus.html). Once a package version’s status is set to `Published`, it cannot change back to `Unfinished`.<br>Note:<br>Only generic packages can be published using this API. For more information, see [Using generic packages](https://docs.aws.amazon.com/codeartifact/latest/ug/using-generic.html) in the CodeArtifact User Guide.
- HTTP: `POST /v1/package/version/publish` (success 200)
- CLI: `aws codeartifact publish-package-version`
- boto3: `publish_package_version` (client `codeartifact`)
- IAM actions: not listed in the Service Authorization Reference

Request (`PublishPackageVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the repository that contains the package version to publish. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the AWS account that owns the domain. It does not include dashes or spaces. |
| `repository` | string | query `repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository that the package version will be published to. |
| `format` | [PackageFormat](shapes-1.md#packageformat) | query `format` | yes |  | A format that specifies the type of the package version with the requested asset file.<br>The only supported value is `generic`. |
| `namespace` | string | query `namespace` | no | length 1..255; pattern `^[^#/\s]+$` | The namespace of the package version to publish. |
| `package` | string | query `package` | yes | length 1..255; pattern `^[^#/\s]+$` | The name of the package version to publish. |
| `packageVersion` | string | query `version` | yes | length 1..255; pattern `^[^#/\s]+$` | The package version to publish (for example, `3.5.2`). |
| `assetContent` | blob | payload | yes |  | The content of the asset to publish. |
| `assetName` | string | query `asset` | yes | length 1..255; pattern `^\P{C}+$` | The name of the asset to publish. Asset names can include Unicode letters and numbers, and the following special characters: `` ~ ! @ ^ & ( ) - ` _ + [ ] { } ; , . ` `` |
| `assetSHA256` | string | header `x-amz-content-sha256` | yes | length 64..64; pattern `^[0-9a-f]+$` | The SHA256 hash of the `assetContent` to publish. This value must be calculated by the caller and provided with the request (see [Publishing a generic package](https://docs.aws.amazon.com/codeartifact/latest/ug/using-generic.html#publishing-generic-packages) in the CodeArtifact User Guide).<br>This value is used as an integrity check to verify that the `assetContent` has not changed after it was originally sent. |
| `unfinished` | boolean | query `unfinished` | no |  | Specifies whether the package version should remain in the `unfinished` state. If omitted, the package version status will be set to `Published` (see [Package version status](https://docs.aws.amazon.com/codeartifact/latest/ug/packages-overview.html#package-version-status) in the CodeArtifact User Guide).<br>Valid values: `unfinished` |

Response (`PublishPackageVersionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `format` | [PackageFormat](shapes-1.md#packageformat) | body |  | The format of the package version. |
| `namespace` | string | body | length 1..255; pattern `^[^#/\s]+$` | The namespace of the package version. |
| `package` | string | body | length 1..255; pattern `^[^#/\s]+$` | The name of the package. |
| `version` | string | body | length 1..255; pattern `^[^#/\s]+$` | The version of the package. |
| `versionRevision` | string | body | length 1..50; pattern `^\S+$` | The revision of the package version. |
| `status` | [PackageVersionStatus](shapes-1.md#packageversionstatus) | body |  | A string that contains the status of the package version. For more information, see [Package version status](https://docs.aws.amazon.com/codeartifact/latest/ug/packages-overview.html#package-version-status.html#package-version-status) in the CodeArtifact User Guide. |
| `asset` | [AssetSummary](shapes-1.md#assetsummary) | body |  | An [AssetSummary](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_AssetSummary.html) for the published asset. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutDomainPermissionsPolicy`

- Sets a resource policy on a domain that specifies permissions to access it.<br>When you call `PutDomainPermissionsPolicy`, the resource policy on the domain is ignored when evaluting permissions. This ensures that the owner of a domain cannot lock themselves out of the domain, which would prevent them from being able to update the resource policy.
- HTTP: `PUT /v1/domain/permissions/policy` (success 200)
- CLI: `aws codeartifact put-domain-permissions-policy`
- boto3: `put_domain_permissions_policy` (client `codeartifact`)
- IAM actions: `codeartifact:PutDomainPermissionsPolicy`

Request (`PutDomainPermissionsPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | body | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain on which to set the resource policy. |
| `domainOwner` | string | body | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `policyRevision` | string | body | no | length 1..100; pattern `^\S+$` | The current revision of the resource policy to be set. This revision is used for optimistic locking, which prevents others from overwriting your changes to the domain's resource policy. |
| `policyDocument` | string | body | yes | length 1..7168; pattern `^[\P{C}\s]+$` | A valid displayable JSON Aspen policy string to be set as the access control resource policy on the provided domain. |

Response (`PutDomainPermissionsPolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | [ResourcePolicy](shapes-1.md#resourcepolicy) | body |  | The resource policy that was set after processing the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutPackageOriginConfiguration`

- Sets the package origin configuration for a package.<br>The package origin configuration determines how new versions of a package can be added to a repository. You can allow or block direct publishing of new package versions, or ingestion and retaining of new package versions from an external connection or upstream source. For more information about package origin controls and configuration, see [Editing package origin controls](https://docs.aws.amazon.com/codeartifact/latest/ug/package-origin-controls.html) in the CodeArtifact User Guide.<br>`PutPackageOriginConfiguration` can be called on a package that doesn't yet exist in the repository. When called on a package that does not exist, a package is created in the repository with no versions and the requested restrictions are set on the package. This can be used to preemptively block ingesting or retaining any versions from external connections or upstream repositories, or to block publishing any versions of the package into the repository before connecting any package managers or publishers to the repository.
- HTTP: `POST /v1/package` (success 200)
- CLI: `aws codeartifact put-package-origin-configuration`
- boto3: `put_package_origin_configuration` (client `codeartifact`)
- IAM actions: `codeartifact:PutPackageOriginConfiguration`

Request (`PutPackageOriginConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the repository that contains the package. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `repository` | string | query `repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository that contains the package. |
| `format` | [PackageFormat](shapes-1.md#packageformat) | query `format` | yes |  | A format that specifies the type of the package to be updated. |
| `namespace` | string | query `namespace` | no | length 1..255; pattern `^[^#/\s]+$` | The namespace of the package to be updated. The package component that specifies its namespace depends on its type. For example:<br>- The namespace of a Maven package version is its `groupId`.<br>- The namespace of an npm or Swift package version is its `scope`.<br>- The namespace of a generic package is its `namespace`.<br>- Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. |
| `package` | string | query `package` | yes | length 1..255; pattern `^[^#/\s]+$` | The name of the package to be updated. |
| `restrictions` | [PackageOriginRestrictions](shapes-1.md#packageoriginrestrictions) | body | yes |  | A [PackageOriginRestrictions](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_PackageOriginRestrictions.html) object that contains information about the `upstream` and `publish` package origin restrictions. The `upstream` restriction determines if new package versions can be ingested or retained from external connections or upstream repositories. The `publish` restriction determines if new package versions can be published directly to the repository.<br>You must include both the desired `upstream` and `publish` restrictions. |

Response (`PutPackageOriginConfigurationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `originConfiguration` | [PackageOriginConfiguration](shapes-1.md#packageoriginconfiguration) | body |  | A [PackageOriginConfiguration](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_PackageOriginConfiguration.html) object that describes the origin configuration set for the package. It contains a [PackageOriginRestrictions](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_PackageOriginRestrictions.html) object that describes how new versions of the package can be introduced to the repository. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutRepositoryPermissionsPolicy`

- Sets the resource policy on a repository that specifies permissions to access it.<br>When you call `PutRepositoryPermissionsPolicy`, the resource policy on the repository is ignored when evaluting permissions. This ensures that the owner of a repository cannot lock themselves out of the repository, which would prevent them from being able to update the resource policy.
- HTTP: `PUT /v1/repository/permissions/policy` (success 200)
- CLI: `aws codeartifact put-repository-permissions-policy`
- boto3: `put_repository_permissions_policy` (client `codeartifact`)
- IAM actions: `codeartifact:PutRepositoryPermissionsPolicy`

Request (`PutRepositoryPermissionsPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain containing the repository to set the resource policy on. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `repository` | string | query `repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository to set the resource policy on. |
| `policyRevision` | string | body | no | length 1..100; pattern `^\S+$` | Sets the revision of the resource policy that specifies permissions to access the repository. This revision is used for optimistic locking, which prevents others from overwriting your changes to the repository's resource policy. |
| `policyDocument` | string | body | yes | length 1..7168; pattern `^[\P{C}\s]+$` | A valid displayable JSON Aspen policy string to be set as the access control resource policy on the provided repository. |

Response (`PutRepositoryPermissionsPolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | [ResourcePolicy](shapes-1.md#resourcepolicy) | body |  | The resource policy that was set after processing the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds or updates tags for a resource in CodeArtifact.
- HTTP: `POST /v1/tag` (success 200)
- CLI: `aws codeartifact tag-resource`
- boto3: `tag_resource` (client `codeartifact`)
- IAM actions: `codeartifact:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | query `resourceArn` | yes | length 1..1011; pattern `^\S+$` | The Amazon Resource Name (ARN) of the resource that you want to add or update tags for. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | yes | length 0..200 | The tags you want to modify or add to the resource. |

Response (`TagResourceResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes tags from a resource in CodeArtifact.
- HTTP: `POST /v1/untag` (success 200)
- CLI: `aws codeartifact untag-resource`
- boto3: `untag_resource` (client `codeartifact`)
- IAM actions: `codeartifact:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | query `resourceArn` | yes | length 1..1011; pattern `^\S+$` | The Amazon Resource Name (ARN) of the resource that you want to remove tags from. |
| `tagKeys` | list<string> | body | yes | length 0..200 | The tag key for each tag that you want to remove from the resource. |

Response (`UntagResourceResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdatePackageGroup`

- Updates a package group. This API cannot be used to update a package group's origin configuration or pattern. To update a package group's origin configuration, use [UpdatePackageGroupOriginConfiguration](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_UpdatePackageGroupOriginConfiguration.html).
- HTTP: `PUT /v1/package-group` (success 200)
- CLI: `aws codeartifact update-package-group`
- boto3: `update_package_group` (client `codeartifact`)
- IAM actions: `codeartifact:UpdatePackageGroup`
- Idempotent

Request (`UpdatePackageGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain which contains the package group to be updated. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `packageGroup` | string | body | yes | length 2..520; pattern `^[^\p{C}\p{IsWhitespace}]+$` | The pattern of the package group to be updated. |
| `contactInfo` | string | body | no | length 0..1000; pattern `^\P{C}*$` | Contact information which you want to update the requested package group with. |
| `description` | string | body | no | length 0..1000; pattern `^\P{C}*$` | The description you want to update the requested package group with. |

Response (`UpdatePackageGroupResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `packageGroup` | [PackageGroupDescription](shapes-1.md#packagegroupdescription) | body |  | The package group and information about it after the request has been processed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdatePackageGroupOriginConfiguration`

- Updates the package origin configuration for a package group.<br>The package origin configuration determines how new versions of a package can be added to a repository. You can allow or block direct publishing of new package versions, or ingestion and retaining of new package versions from an external connection or upstream source. For more information about package group origin controls and configuration, see [Package group origin controls](https://docs.aws.amazon.com/codeartifact/latest/ug/package-group-origin-controls.html) in the CodeArtifact User Guide.
- HTTP: `PUT /v1/package-group-origin-configuration` (success 200)
- CLI: `aws codeartifact update-package-group-origin-configuration`
- boto3: `update_package_group_origin_configuration` (client `codeartifact`)
- IAM actions: `codeartifact:UpdatePackageGroupOriginConfiguration`
- Idempotent

Request (`UpdatePackageGroupOriginConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain which contains the package group for which to update the origin configuration. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `packageGroup` | string | query `package-group` | yes | length 2..520; pattern `^[^\p{C}\p{IsWhitespace}]+$` | The pattern of the package group for which to update the origin configuration. |
| `restrictions` | map<[PackageGroupOriginRestrictionType](shapes-1.md#packagegrouporiginrestrictiontype), [PackageGroupOriginRestrictionMode](shapes-1.md#packagegrouporiginrestrictionmode)> | body | no |  | The origin configuration settings that determine how package versions can enter repositories. |
| `addAllowedRepositories` | list<[PackageGroupAllowedRepository](shapes-1.md#packagegroupallowedrepository)> | body | no |  | The repository name and restrictions to add to the allowed repository list of the specified package group. |
| `removeAllowedRepositories` | list<[PackageGroupAllowedRepository](shapes-1.md#packagegroupallowedrepository)> | body | no |  | The repository name and restrictions to remove from the allowed repository list of the specified package group. |

Response (`UpdatePackageGroupOriginConfigurationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `packageGroup` | [PackageGroupDescription](shapes-1.md#packagegroupdescription) | body |  | The package group and information about it after processing the request. |
| `allowedRepositoryUpdates` | map<[PackageGroupOriginRestrictionType](shapes-1.md#packagegrouporiginrestrictiontype), map<[PackageGroupAllowedRepositoryUpdateType](shapes-1.md#packagegroupallowedrepositoryupdatetype), list<string>>> | body |  | Information about the updated allowed repositories after processing the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdatePackageVersionsStatus`

- Updates the status of one or more versions of a package. Using `UpdatePackageVersionsStatus`, you can update the status of package versions to `Archived`, `Published`, or `Unlisted`. To set the status of a package version to `Disposed`, use [DisposePackageVersions](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_DisposePackageVersions.html).
- HTTP: `POST /v1/package/versions/update_status` (success 200)
- CLI: `aws codeartifact update-package-versions-status`
- boto3: `update_package_versions_status` (client `codeartifact`)
- IAM actions: `codeartifact:UpdatePackageVersionsStatus`

Request (`UpdatePackageVersionsStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the repository that contains the package versions with a status to be updated. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `repository` | string | query `repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The repository that contains the package versions with the status you want to update. |
| `format` | [PackageFormat](shapes-1.md#packageformat) | query `format` | yes |  | A format that specifies the type of the package with the statuses to update. |
| `namespace` | string | query `namespace` | no | length 1..255; pattern `^[^#/\s]+$` | The namespace of the package version to be updated. The package component that specifies its namespace depends on its type. For example:<br>- The namespace of a Maven package version is its `groupId`.<br>- The namespace of an npm or Swift package version is its `scope`.<br>- The namespace of a generic package is its `namespace`.<br>- Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. |
| `package` | string | query `package` | yes | length 1..255; pattern `^[^#/\s]+$` | The name of the package with the version statuses to update. |
| `versions` | list<string> | body | yes | length 0..100 | An array of strings that specify the versions of the package with the statuses to update. |
| `versionRevisions` | map<string, string> | body | no |  | A map of package versions and package version revisions. The map `key` is the package version (for example, `3.5.2`), and the map `value` is the package version revision. |
| `expectedStatus` | [PackageVersionStatus](shapes-1.md#packageversionstatus) | body | no |  | The package version’s expected status before it is updated. If `expectedStatus` is provided, the package version's status is updated only if its status at the time `UpdatePackageVersionsStatus` is called matches `expectedStatus`. |
| `targetStatus` | [PackageVersionStatus](shapes-1.md#packageversionstatus) | body | yes |  | The status you want to change the package version status to. |

Response (`UpdatePackageVersionsStatusResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `successfulVersions` | map<string, [SuccessfulPackageVersionInfo](shapes-1.md#successfulpackageversioninfo)> | body |  | A list of `SuccessfulPackageVersionInfo` objects, one for each package version with a status that successfully updated. |
| `failedVersions` | map<string, [PackageVersionError](shapes-1.md#packageversionerror)> | body |  | A list of `PackageVersionError` objects, one for each package version with a status that failed to update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRepository`

- Update the properties of a repository.
- HTTP: `PUT /v1/repository` (success 200)
- CLI: `aws codeartifact update-repository`
- boto3: `update_repository` (client `codeartifact`)
- IAM actions: `codeartifact:UpdateRepository`

Request (`UpdateRepositoryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domain` | string | query `domain` | yes | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain associated with the repository to update. |
| `domainOwner` | string | query `domain-owner` | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `repository` | string | query `repository` | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository to update. |
| `description` | string | body | no | length 0..1000; pattern `^\P{C}*$` | An updated repository description. |
| `upstreams` | list<[UpstreamRepository](shapes-1.md#upstreamrepository)> | body | no |  | A list of upstream repositories to associate with the repository. The order of the upstream repositories in the list determines their priority order when CodeArtifact looks for a requested package version. For more information, see [Working with upstream repositories](https://docs.aws.amazon.com/codeartifact/latest/ug/repos-upstream.html). |

Response (`UpdateRepositoryResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `repository` | [RepositoryDescription](shapes-1.md#repositorydescription) | body |  | The updated repository. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeartifact/service/2018-09-22/codeartifact-2018-09-22.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codeartifact.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `AssociateExternalConnection`: `codeartifact:AssociateExternalConnection` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_AssociateExternalConnection.html) | `CopyPackageVersions`: `codeartifact:CopyPackageVersions` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_CopyPackageVersions.html) | `CreateDomain`: `codeartifact:CreateDomain` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_CreateDomain.html) | `CreatePackageGroup`: `codeartifact:CreatePackageGroup` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_CreatePackageGroup.html) | `CreateRepository`: `codeartifact:CreateRepository` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_CreateRepository.html) | `DeleteDomain`: `codeartifact:DeleteDomain` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_DeleteDomain.html) | `DeleteDomainPermissionsPolicy`: `codeartifact:DeleteDomainPermissionsPolicy` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_DeleteDomainPermissionsPolicy.html) | `DeletePackage`: `codeartifact:DeletePackage` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_DeletePackage.html) | `DeletePackageGroup`: `codeartifact:DeletePackageGroup` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_DeletePackageGroup.html) | `DeletePackageVersions`: `codeartifact:DeletePackageVersions` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_DeletePackageVersions.html) | `DeleteRepository`: `codeartifact:DeleteRepository` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_DeleteRepository.html) | `DeleteRepositoryPermissionsPolicy`: `codeartifact:DeleteRepositoryPermissionsPolicy` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_DeleteRepositoryPermissionsPolicy.html) | `DescribeDomain`: `codeartifact:DescribeDomain` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_DescribeDomain.html) | `DescribePackage`: `codeartifact:DescribePackage` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_DescribePackage.html) | `DescribePackageGroup`: `codeartifact:DescribePackageGroup` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_DescribePackageGroup.html) | `DescribePackageVersion`: `codeartifact:DescribePackageVersion` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_DescribePackageVersion.html) | `DescribeRepository`: `codeartifact:DescribeRepository` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_DescribeRepository.html) | `DisassociateExternalConnection`: `codeartifact:DisassociateExternalConnection` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_DisassociateExternalConnection.html) | `DisposePackageVersions`: `codeartifact:DisposePackageVersions` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_DisposePackageVersions.html) | `GetAssociatedPackageGroup`: `codeartifact:GetAssociatedPackageGroup` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_GetAssociatedPackageGroup.html) | `GetAuthorizationToken`: `codeartifact:GetAuthorizationToken` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_GetAuthorizationToken.html) | `GetDomainPermissionsPolicy`: `codeartifact:GetDomainPermissionsPolicy` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_GetDomainPermissionsPolicy.html) | `GetPackageVersionAsset`: `codeartifact:GetPackageVersionAsset` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_GetPackageVersionAsset.html) | `GetPackageVersionReadme`: `codeartifact:GetPackageVersionReadme` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_GetPackageVersionReadme.html) | `GetRepositoryEndpoint`: `codeartifact:GetRepositoryEndpoint` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_GetRepositoryEndpoint.html) | `GetRepositoryPermissionsPolicy`: `codeartifact:GetRepositoryPermissionsPolicy` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_GetRepositoryPermissionsPolicy.html) | `ListAssociatedPackages`: `codeartifact:ListAssociatedPackages` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_ListAssociatedPackages.html) | `ListDomains`: `codeartifact:ListDomains` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_ListDomains.html) | `ListPackageGroups`: `codeartifact:ListPackageGroups` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_ListPackageGroups.html) | `ListPackageVersionAssets`: `codeartifact:ListPackageVersionAssets` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_ListPackageVersionAssets.html) | `ListPackageVersionDependencies`: `codeartifact:ListPackageVersionDependencies` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_ListPackageVersionDependencies.html) | `ListPackageVersions`: `codeartifact:ListPackageVersions` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_ListPackageVersions.html) | `ListPackages`: `codeartifact:ListPackages` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_ListPackages.html) | `ListRepositories`: `codeartifact:ListRepositories` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_ListRepositories.html) | `ListRepositoriesInDomain`: `codeartifact:ListRepositoriesInDomain` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_ListRepositoriesInDomain.html) | `ListSubPackageGroups`: `codeartifact:ListSubPackageGroups` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_ListSubPackageGroups.html) | `ListTagsForResource`: `codeartifact:ListTagsForResource` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_ListTagsForResource.html) | `PutDomainPermissionsPolicy`: `codeartifact:PutDomainPermissionsPolicy` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_PutDomainPermissionsPolicy.html) | `PutPackageOriginConfiguration`: `codeartifact:PutPackageOriginConfiguration` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_PutPackageOriginConfiguration.html) | `PutRepositoryPermissionsPolicy`: `codeartifact:PutRepositoryPermissionsPolicy` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_PutRepositoryPermissionsPolicy.html) | `TagResource`: `codeartifact:TagResource` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_TagResource.html) | `UntagResource`: `codeartifact:UntagResource` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_UntagResource.html) | `UpdatePackageGroup`: `codeartifact:UpdatePackageGroup` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_UpdatePackageGroup.html) | `UpdatePackageGroupOriginConfiguration`: `codeartifact:UpdatePackageGroupOriginConfiguration` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_UpdatePackageGroupOriginConfiguration.html) | `UpdatePackageVersionsStatus`: `codeartifact:UpdatePackageVersionsStatus` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_UpdatePackageVersionsStatus.html) | `UpdateRepository`: `codeartifact:UpdateRepository` (linked to https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_UpdateRepository.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/codeartifact/2018-09-22/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `ListDomains` says "Returns a list of DomainSummary objects ..." with the link of `DomainSummary` to API_PackageVersionDescription.html; the link of `DomainSummary` points to the API Reference page of the data type `PackageVersionDescription`; the data type `DomainSummary` has its own page (API_DomainSummary.html), which the model documentation of `ListDomainsResult.domains` links to. The API Reference page of ListDomains repeats the model text. The AWS CodeArtifact API Reference (ListDomains, `domains`) (https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_ListDomains.html, retrieved 2026-12-17) states "Type: Array of DomainSummary objects". The page shows the corrected text "Returns a list of [DomainSummary](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_DomainSummary.html) objects for all domains owned by the Amazon Web Services account that makes this call. Each returned `DomainSummary` object contains information about a domain." instead of the model text.
- Corrected from the official docs: the model documentation of `UpdatePackageVersionsStatusResult.successfulVersions` says "A list of `PackageVersionError` objects, one for each package version with a status that failed to update."; the descriptions of `successfulVersions` and `failedVersions` are swapped: `successfulVersions` is a map of `SuccessfulPackageVersionInfo` (shape `SuccessfulPackageVersionInfoMap`) and `failedVersions` a map of `PackageVersionError` (shape `PackageVersionErrorMap`), as the type of each member in the same model and on the same page shows; the API Reference page repeats the model text. The AWS CodeArtifact API Reference (UpdatePackageVersionsStatus, `successfulVersions`) (https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_UpdatePackageVersionsStatus.html, retrieved 2026-12-17) states "Type: String to SuccessfulPackageVersionInfo object map". The table shows the corrected text "A list of `SuccessfulPackageVersionInfo` objects, one for each package version with a status that successfully updated." instead of the model text.
- Corrected from the official docs: the model documentation of `UpdatePackageVersionsStatusResult.failedVersions` says "A list of `SuccessfulPackageVersionInfo` objects, one for each package version with a status that successfully updated."; the descriptions of `successfulVersions` and `failedVersions` are swapped: `successfulVersions` is a map of `SuccessfulPackageVersionInfo` (shape `SuccessfulPackageVersionInfoMap`) and `failedVersions` a map of `PackageVersionError` (shape `PackageVersionErrorMap`), as the type of each member in the same model and on the same page shows; the API Reference page repeats the model text. The AWS CodeArtifact API Reference (UpdatePackageVersionsStatus, `failedVersions`) (https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_UpdatePackageVersionsStatus.html, retrieved 2026-12-17) states "Type: String to PackageVersionError object map". The table shows the corrected text "A list of `PackageVersionError` objects, one for each package version with a status that failed to update." instead of the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/codeartifact/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
