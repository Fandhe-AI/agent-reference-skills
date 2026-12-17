---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeartifact/service/2018-09-22/codeartifact-2018-09-22.json
---

# CodeArtifact data types (codeartifact)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `codeartifact`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeartifact/service/2018-09-22/codeartifact-2018-09-22.json#L3359-L3369 (shape `ExternalConnectionStatus`, lines 3359-3369 of the model file, verbatim):

```json
    "com.amazonaws.codeartifact#ExternalConnectionStatus": {
      "type": "enum",
      "members": {
        "AVAILABLE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "Available"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The operation did not succeed because of an unauthorized access attempt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### AllowPublish

- Kind: enum

| Value | Description |
|---|---|
| `ALLOW` |  |
| `BLOCK` |  |

### AllowUpstream

- Kind: enum

| Value | Description |
|---|---|
| `ALLOW` |  |
| `BLOCK` |  |

### AssetSummary

- Kind: structure
- Contains details about a package version asset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..255; pattern `^\P{C}+$` | The name of the asset. |
| `size` | long | no |  | The size of the asset. |
| `hashes` | map<[HashAlgorithm](shapes-1.md#hashalgorithm), string> | no |  | The hashes of the asset. |

### AssociatedPackage

- Kind: structure
- A package associated with a package group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `format` | [PackageFormat](shapes-1.md#packageformat) | no |  | A format that specifies the type of the associated package. |
| `namespace` | string | no | length 1..255; pattern `^[^#/\s]+$` | The namespace of the associated package. The package component that specifies its namespace depends on its type. For example:<br>- The namespace of a Maven package version is its `groupId`.<br>- The namespace of an npm or Swift package version is its `scope`.<br>- The namespace of a generic package is its `namespace`.<br>- Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. |
| `package` | string | no | length 1..255; pattern `^[^#/\s]+$` | The name of the associated package. |
| `associationType` | [PackageGroupAssociationType](shapes-1.md#packagegroupassociationtype) | no |  | Describes the strength of the association between the package and package group. A strong match can be thought of as an exact match, and a weak match can be thought of as a variation match, for example, the package name matches a variation of the package group pattern. For more information about package group pattern matching, including strong and weak matches, see [Package group definition syntax and matching behavior](https://docs.aws.amazon.com/codeartifact/latest/ug/package-group-definition-syntax-matching-behavior.html) in the CodeArtifact User Guide. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The operation did not succeed because prerequisites are not met.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | no |  | The ID of the resource. |
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) | no |  | The type of Amazon Web Services resource. |

### DomainDescription

- Kind: structure
- Information about a domain. A domain is a container for repositories. When you create a domain, it is empty until you add one or more repositories.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain. |
| `owner` | string | no | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID that owns the domain. |
| `arn` | string | no | length 1..1011; pattern `^\S+$` | The Amazon Resource Name (ARN) of the domain. |
| `status` | [DomainStatus](shapes-1.md#domainstatus) | no |  | The current status of a domain. |
| `createdTime` | timestamp | no |  | A timestamp that represents the date and time the domain was created. |
| `encryptionKey` | string | no | length 1..1011; pattern `^\S+$` | The ARN of an Key Management Service (KMS) key associated with a domain. |
| `repositoryCount` | integer | no | model default `0` | The number of repositories in the domain. |
| `assetSizeBytes` | long | no | model default `0` | The total size of all assets in the domain. |
| `s3BucketArn` | string | no | length 1..1011; pattern `^\S+$` | The Amazon Resource Name (ARN) of the Amazon S3 bucket that is used to store package assets in the domain. |

### DomainEntryPoint

- Kind: structure
- Information about how a package originally entered the CodeArtifact domain. For packages published directly to CodeArtifact, the entry point is the repository it was published to. For packages ingested from an external repository, the entry point is the external connection that it was ingested from. An external connection is a CodeArtifact repository that is connected to an external repository such as the npm registry or NuGet gallery.<br>Note:<br>If a package version exists in a repository and is updated, for example if a package of the same version is added with additional assets, the package version's `DomainEntryPoint` will not change from the original package version's value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | no | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository that a package was originally published to. |
| `externalConnectionName` | string | no | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-:]{1,99}$` | The name of the external connection that a package was ingested from. |

### DomainStatus

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Deleted` |  |

### DomainSummary

- Kind: structure
- Information about a domain, including its name, Amazon Resource Name (ARN), and status. The [ListDomains](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_ListDomains.html) operation returns a list of `DomainSummary` objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain. |
| `owner` | string | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `arn` | string | no | length 1..1011; pattern `^\S+$` | The ARN of the domain. |
| `status` | [DomainStatus](shapes-1.md#domainstatus) | no |  | A string that contains the status of the domain. |
| `createdTime` | timestamp | no |  | A timestamp that contains the date and time the domain was created. |
| `encryptionKey` | string | no | length 1..1011; pattern `^\S+$` | The key used to encrypt the domain. |

### EndpointType

- Kind: enum

| Value | Description |
|---|---|
| `dualstack` |  |
| `ipv4` |  |

### ExternalConnectionStatus

- Kind: enum

| Value | Description |
|---|---|
| `Available` |  |

### HashAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `MD5` |  |
| `SHA-1` |  |
| `SHA-256` |  |
| `SHA-512` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The operation did not succeed because of an error that occurred inside CodeArtifact.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### LicenseInfo

- Kind: structure
- Details of the license data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | Name of the license. |
| `url` | string | no |  | The URL for license data. |

### PackageDependency

- Kind: structure
- Details about a package dependency.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespace` | string | no | length 1..255; pattern `^[^#/\s]+$` | The namespace of the package that this package depends on. The package component that specifies its namespace depends on its type. For example:<br>- The namespace of a Maven package version is its `groupId`.<br>- The namespace of an npm or Swift package version is its `scope`.<br>- The namespace of a generic package is its `namespace`.<br>- Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. |
| `package` | string | no | length 1..255; pattern `^[^#/\s]+$` | The name of the package that this package depends on. |
| `dependencyType` | string | no |  | The type of a package dependency. The possible values depend on the package type.<br>- npm: `regular`, `dev`, `peer`, `optional`<br>- maven: `optional`, `parent`, `compile`, `runtime`, `test`, `system`, `provided`.<br>Note:<br>Note that `parent` is not a regular Maven dependency type; instead this is extracted from the `<parent>` element if one is defined in the package version's POM file.<br>- nuget: The `dependencyType` field is never set for NuGet packages.<br>- pypi: `Requires-Dist` |
| `versionRequirement` | string | no |  | The required version, or version range, of the package that this package depends on. The version format is specific to the package type. For example, the following are possible valid required versions: `1.2.3`, `^2.3.4`, or `4.x`. |

### PackageDescription

- Kind: structure
- Details about a package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `format` | [PackageFormat](shapes-1.md#packageformat) | no |  | A format that specifies the type of the package. |
| `namespace` | string | no | length 1..255; pattern `^[^#/\s]+$` | The namespace of the package. The package component that specifies its namespace depends on its type. For example:<br>- The namespace of a Maven package version is its `groupId`.<br>- The namespace of an npm or Swift package version is its `scope`.<br>- The namespace of a generic package is its `namespace`.<br>- Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. |
| `name` | string | no | length 1..255; pattern `^[^#/\s]+$` | The name of the package. |
| `originConfiguration` | [PackageOriginConfiguration](shapes-1.md#packageoriginconfiguration) | no |  | The package origin configuration for the package. |

### PackageFormat

- Kind: enum

| Value | Description |
|---|---|
| `npm` |  |
| `pypi` |  |
| `maven` |  |
| `nuget` |  |
| `generic` |  |
| `ruby` |  |
| `swift` |  |
| `cargo` |  |

### PackageGroupAllowedRepository

- Kind: structure
- Details about an allowed repository for a package group, including its name and origin configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | no | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the allowed repository. |
| `originRestrictionType` | [PackageGroupOriginRestrictionType](shapes-1.md#packagegrouporiginrestrictiontype) | no |  | The origin configuration restriction type of the allowed repository. |

### PackageGroupAllowedRepositoryUpdateType

- Kind: enum

| Value | Description |
|---|---|
| `ADDED` |  |
| `REMOVED` |  |

### PackageGroupAssociationType

- Kind: enum

| Value | Description |
|---|---|
| `STRONG` |  |
| `WEAK` |  |

### PackageGroupDescription

- Kind: structure
- The description of the package group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 1..1011; pattern `^\S+$` | The ARN of the package group. |
| `pattern` | string | no | length 2..520; pattern `^[^\p{C}\p{IsWhitespace}]+$` | The pattern of the package group. The pattern determines which packages are associated with the package group. |
| `domainName` | string | no | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the package group. |
| `domainOwner` | string | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `createdTime` | timestamp | no |  | A timestamp that represents the date and time the package group was created. |
| `contactInfo` | string | no | length 0..1000; pattern `^\P{C}*$` | The contact information of the package group. |
| `description` | string | no | length 0..1000; pattern `^\P{C}*$` | The description of the package group. |
| `originConfiguration` | [PackageGroupOriginConfiguration](shapes-1.md#packagegrouporiginconfiguration) | no |  | The package group origin configuration that determines how package versions can enter repositories. |
| `parent` | [PackageGroupReference](shapes-1.md#packagegroupreference) | no |  | The direct parent package group of the package group. |

### PackageGroupOriginConfiguration

- Kind: structure
- The package group origin configuration that determines how package versions can enter repositories.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `restrictions` | map<[PackageGroupOriginRestrictionType](shapes-1.md#packagegrouporiginrestrictiontype), [PackageGroupOriginRestriction](shapes-1.md#packagegrouporiginrestriction)> | no |  | The origin configuration settings that determine how package versions can enter repositories. |

### PackageGroupOriginRestriction

- Kind: structure
- Contains information about the configured restrictions of the origin controls of a package group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mode` | [PackageGroupOriginRestrictionMode](shapes-1.md#packagegrouporiginrestrictionmode) | no |  | The package group origin restriction setting. If the value of `mode` is `ALLOW`, `ALLOW_SPECIFIC_REPOSITORIES`, or `BLOCK`, then the value of `effectiveMode` is the same. Otherwise, when the value is `INHERIT`, then the value of `effectiveMode` is the value of `mode` of the first parent group which does not have a value of `INHERIT`. |
| `effectiveMode` | [PackageGroupOriginRestrictionMode](shapes-1.md#packagegrouporiginrestrictionmode) | no |  | The effective package group origin restriction setting. If the value of `mode` is `ALLOW`, `ALLOW_SPECIFIC_REPOSITORIES`, or `BLOCK`, then the value of `effectiveMode` is the same. Otherwise, when the value of `mode` is `INHERIT`, then the value of `effectiveMode` is the value of `mode` of the first parent group which does not have a value of `INHERIT`. |
| `inheritedFrom` | [PackageGroupReference](shapes-1.md#packagegroupreference) | no |  | The parent package group that the package group origin restrictions are inherited from. |
| `repositoriesCount` | long | no |  | The number of repositories in the allowed repository list. |

### PackageGroupOriginRestrictionMode

- Kind: enum

| Value | Description |
|---|---|
| `ALLOW` |  |
| `ALLOW_SPECIFIC_REPOSITORIES` |  |
| `BLOCK` |  |
| `INHERIT` |  |

### PackageGroupOriginRestrictionType

- Kind: enum

| Value | Description |
|---|---|
| `EXTERNAL_UPSTREAM` |  |
| `INTERNAL_UPSTREAM` |  |
| `PUBLISH` |  |

### PackageGroupReference

- Kind: structure
- Information about the identifiers of a package group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 1..1011; pattern `^\S+$` | The ARN of the package group. |
| `pattern` | string | no | length 2..520; pattern `^[^\p{C}\p{IsWhitespace}]+$` | The pattern of the package group. The pattern determines which packages are associated with the package group, and is also the identifier of the package group. |

### PackageGroupSummary

- Kind: structure
- Details about a package group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 1..1011; pattern `^\S+$` | The ARN of the package group. |
| `pattern` | string | no | length 2..520; pattern `^[^\p{C}\p{IsWhitespace}]+$` | The pattern of the package group. The pattern determines which packages are associated with the package group. |
| `domainName` | string | no | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The domain that contains the package group. |
| `domainOwner` | string | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `createdTime` | timestamp | no |  | A timestamp that represents the date and time the repository was created. |
| `contactInfo` | string | no | length 0..1000; pattern `^\P{C}*$` | The contact information of the package group. |
| `description` | string | no | length 0..1000; pattern `^\P{C}*$` | The description of the package group. |
| `originConfiguration` | [PackageGroupOriginConfiguration](shapes-1.md#packagegrouporiginconfiguration) | no |  | Details about the package origin configuration of a package group. |
| `parent` | [PackageGroupReference](shapes-1.md#packagegroupreference) | no |  | The direct parent package group of the package group. |

### PackageOriginConfiguration

- Kind: structure
- Details about the package origin configuration of a package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `restrictions` | [PackageOriginRestrictions](shapes-1.md#packageoriginrestrictions) | no |  | A `PackageOriginRestrictions` object that contains information about the upstream and publish package origin configuration for the package. |

### PackageOriginRestrictions

- Kind: structure
- Details about the origin restrictions set on the package. The package origin restrictions determine how new versions of a package can be added to a specific repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `publish` | [AllowPublish](shapes-1.md#allowpublish) | yes |  | The package origin configuration that determines if new versions of the package can be published directly to the repository. |
| `upstream` | [AllowUpstream](shapes-1.md#allowupstream) | yes |  | The package origin configuration that determines if new versions of the package can be added to the repository from an external connection or upstream source. |

### PackageSummary

- Kind: structure
- Details about a package, including its format, namespace, and name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `format` | [PackageFormat](shapes-1.md#packageformat) | no |  | The format of the package. |
| `namespace` | string | no | length 1..255; pattern `^[^#/\s]+$` | The namespace of the package. The package component that specifies its namespace depends on its type. For example:<br>- The namespace of a Maven package version is its `groupId`.<br>- The namespace of an npm or Swift package version is its `scope`.<br>- The namespace of a generic package is its `namespace`.<br>- Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. |
| `package` | string | no | length 1..255; pattern `^[^#/\s]+$` | The name of the package. |
| `originConfiguration` | [PackageOriginConfiguration](shapes-1.md#packageoriginconfiguration) | no |  | A [PackageOriginConfiguration](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_PackageOriginConfiguration.html) object that contains a [PackageOriginRestrictions](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_PackageOriginRestrictions.html) object that contains information about the upstream and publish package origin restrictions. |

### PackageVersionDescription

- Kind: structure
- Details about a package version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `format` | [PackageFormat](shapes-1.md#packageformat) | no |  | The format of the package version. |
| `namespace` | string | no | length 1..255; pattern `^[^#/\s]+$` | The namespace of the package version. The package component that specifies its namespace depends on its type. For example:<br>- The namespace of a Maven package version is its `groupId`.<br>- The namespace of an npm or Swift package version is its `scope`.<br>- The namespace of a generic package is its `namespace`.<br>- Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. |
| `packageName` | string | no | length 1..255; pattern `^[^#/\s]+$` | The name of the requested package. |
| `displayName` | string | no | length 1..255 | The name of the package that is displayed. The `displayName` varies depending on the package version's format. For example, if an npm package is named `ui`, is in the namespace `vue`, and has the format `npm`, then the `displayName` is `@vue/ui`. |
| `version` | string | no | length 1..255; pattern `^[^#/\s]+$` | The version of the package. |
| `summary` | string | no |  | A summary of the package version. The summary is extracted from the package. The information in and detail level of the summary depends on the package version's format. |
| `homePage` | string | no |  | The homepage associated with the package. |
| `sourceCodeRepository` | string | no |  | The repository for the source code in the package version, or the source code used to build it. |
| `publishedTime` | timestamp | no |  | A timestamp that contains the date and time the package version was published. |
| `licenses` | list<[LicenseInfo](shapes-1.md#licenseinfo)> | no |  | Information about licenses associated with the package version. |
| `revision` | string | no | length 1..50; pattern `^\S+$` | The revision of the package version. |
| `status` | [PackageVersionStatus](shapes-1.md#packageversionstatus) | no |  | A string that contains the status of the package version. |
| `origin` | [PackageVersionOrigin](shapes-1.md#packageversionorigin) | no |  | A [PackageVersionOrigin](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_PackageVersionOrigin.html) object that contains information about how the package version was added to the repository. |

### PackageVersionError

- Kind: structure
- l An error associated with package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorCode` | [PackageVersionErrorCode](shapes-1.md#packageversionerrorcode) | no |  | The error code associated with the error. Valid error codes are:<br>- `ALREADY_EXISTS`<br>- `MISMATCHED_REVISION`<br>- `MISMATCHED_STATUS`<br>- `NOT_ALLOWED`<br>- `NOT_FOUND`<br>- `SKIPPED` |
| `errorMessage` | string | no |  | The error message associated with the error. |

### PackageVersionErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `ALREADY_EXISTS` |  |
| `MISMATCHED_REVISION` |  |
| `MISMATCHED_STATUS` |  |
| `NOT_ALLOWED` |  |
| `NOT_FOUND` |  |
| `SKIPPED` |  |

### PackageVersionOrigin

- Kind: structure
- Information about how a package version was added to a repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainEntryPoint` | [DomainEntryPoint](shapes-1.md#domainentrypoint) | no |  | A [DomainEntryPoint](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_DomainEntryPoint.html) object that contains information about from which repository or external connection the package version was added to the domain. |
| `originType` | [PackageVersionOriginType](shapes-1.md#packageversionorigintype) | no |  | Describes how the package version was originally added to the domain. An `INTERNAL` origin type means the package version was published directly to a repository in the domain. An `EXTERNAL` origin type means the package version was ingested from an external connection. |

### PackageVersionOriginType

- Kind: enum

| Value | Description |
|---|---|
| `INTERNAL` |  |
| `EXTERNAL` |  |
| `UNKNOWN` |  |

### PackageVersionSortType

- Kind: enum

| Value | Description |
|---|---|
| `PUBLISHED_TIME` |  |

### PackageVersionStatus

- Kind: enum

| Value | Description |
|---|---|
| `Published` |  |
| `Unfinished` |  |
| `Unlisted` |  |
| `Archived` |  |
| `Disposed` |  |
| `Deleted` |  |

### PackageVersionSummary

- Kind: structure
- Details about a package version, including its status, version, and revision. The [ListPackageVersions](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_ListPackageVersions.html) operation returns a list of `PackageVersionSummary` objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | string | yes | length 1..255; pattern `^[^#/\s]+$` | Information about a package version. |
| `revision` | string | no | length 1..50; pattern `^\S+$` | The revision associated with a package version. |
| `status` | [PackageVersionStatus](shapes-1.md#packageversionstatus) | yes |  | A string that contains the status of the package version. It can be one of the following: |
| `origin` | [PackageVersionOrigin](shapes-1.md#packageversionorigin) | no |  | A [PackageVersionOrigin](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_PackageVersionOrigin.html) object that contains information about how the package version was added to the repository. |

### RepositoryDescription

- Kind: structure
- The details of a repository stored in CodeArtifact. A CodeArtifact repository contains a set of package versions, each of which maps to a set of assets. Repositories are polyglot—a single repository can contain packages of any supported type. Each repository exposes endpoints for fetching and publishing packages using tools like the `npm` CLI, the Maven CLI (`mvn`), and `pip`. You can create up to 100 repositories per Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository. |
| `administratorAccount` | string | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that manages the repository. |
| `domainName` | string | no | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the repository. |
| `domainOwner` | string | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain that contains the repository. It does not include dashes or spaces. |
| `arn` | string | no | length 1..1011; pattern `^\S+$` | The Amazon Resource Name (ARN) of the repository. |
| `description` | string | no | length 0..1000; pattern `^\P{C}*$` | A text description of the repository. |
| `upstreams` | list<[UpstreamRepositoryInfo](shapes-1.md#upstreamrepositoryinfo)> | no |  | A list of upstream repositories to associate with the repository. The order of the upstream repositories in the list determines their priority order when CodeArtifact looks for a requested package version. For more information, see [Working with upstream repositories](https://docs.aws.amazon.com/codeartifact/latest/ug/repos-upstream.html). |
| `externalConnections` | list<[RepositoryExternalConnectionInfo](shapes-1.md#repositoryexternalconnectioninfo)> | no |  | An array of external connections associated with the repository. |
| `createdTime` | timestamp | no |  | A timestamp that represents the date and time the repository was created. |

### RepositoryExternalConnectionInfo

- Kind: structure
- Contains information about the external connection of a repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `externalConnectionName` | string | no | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-:]{1,99}$` | The name of the external connection associated with a repository. |
| `packageFormat` | [PackageFormat](shapes-1.md#packageformat) | no |  | The package format associated with a repository's external connection. The valid package formats are:<br>- `npm`: A Node Package Manager (npm) package.<br>- `pypi`: A Python Package Index (PyPI) package.<br>- `maven`: A Maven package that contains compiled code in a distributable format, such as a JAR file.<br>- `nuget`: A NuGet package.<br>- `generic`: A generic package.<br>- `ruby`: A Ruby package.<br>- `swift`: A Swift package.<br>- `cargo`: A Cargo package. |
| `status` | [ExternalConnectionStatus](shapes-1.md#externalconnectionstatus) | no |  | The status of the external connection of a repository. There is one valid value, `Available`. |

### RepositorySummary

- Kind: structure
- Details about a repository, including its Amazon Resource Name (ARN), description, and domain information. The [ListRepositories](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_ListRepositories.html) operation returns a list of `RepositorySummary` objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of the repository. |
| `administratorAccount` | string | no | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID that manages the repository. |
| `domainName` | string | no | length 2..50; pattern `^[a-z][a-z0-9\-]{0,48}[a-z0-9]$` | The name of the domain that contains the repository. |
| `domainOwner` | string | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. |
| `arn` | string | no | length 1..1011; pattern `^\S+$` | The ARN of the repository. |
| `description` | string | no | length 0..1000; pattern `^\P{C}*$` | The description of the repository. |
| `createdTime` | timestamp | no |  | A timestamp that represents the date and time the repository was created. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The operation did not succeed because the resource requested is not found in the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | no |  | The ID of the resource. |
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) | no |  | The type of Amazon Web Services resource. |

### ResourcePolicy

- Kind: structure
- An CodeArtifact resource policy that contains a resource ARN, document details, and a revision.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | no | length 1..1011; pattern `^\S+$` | The ARN of the resource associated with the resource policy |
| `revision` | string | no | length 1..100; pattern `^\S+$` | The current revision of the resource policy. |
| `document` | string | no | length 1..7168; pattern `^[\P{C}\s]+$` | The resource policy formatted in JSON. |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `domain` |  |
| `repository` |  |
| `package` |  |
| `package-version` |  |
| `asset` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The operation did not succeed because it would have exceeded a service limit for your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | no |  | The ID of the resource. |
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) | no |  | The type of Amazon Web Services resource. |

### SuccessfulPackageVersionInfo

- Kind: structure
- Contains the revision and status of a package version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `revision` | string | no |  | The revision of a package version. |
| `status` | [PackageVersionStatus](shapes-1.md#packageversionstatus) | no |  | The status of a package version. |

### Tag

- Kind: structure
- A tag is a key-value pair that can be used to manage, search for, or filter resources in CodeArtifact.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128; pattern `^\P{C}+$` | The tag key. |
| `value` | string | yes | length 0..256; pattern `^\P{C}*$` | The tag value. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The operation did not succeed because too many requests are sent to the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The time period, in seconds, to wait before retrying the request. |

### UpstreamRepository

- Kind: structure
- Information about an upstream repository. A list of `UpstreamRepository` objects is an input parameter to [CreateRepository](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_CreateRepository.html) and [UpdateRepository](https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_UpdateRepository.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of an upstream repository. |

### UpstreamRepositoryInfo

- Kind: structure
- Information about an upstream repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | no | length 2..100; pattern `^[A-Za-z0-9][A-Za-z0-9._\-]{1,99}$` | The name of an upstream repository. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The operation did not succeed because a parameter in the request was sent with an invalid value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | no |  |  |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `CANNOT_PARSE` |  |
| `ENCRYPTION_KEY_ERROR` |  |
| `FIELD_VALIDATION_FAILED` |  |
| `UNKNOWN_OPERATION` |  |
| `OTHER` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeartifact/service/2018-09-22/codeartifact-2018-09-22.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
