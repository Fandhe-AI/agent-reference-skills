# CodeArtifact API (codeartifact)

| Name | Description | Path |
|---|---|---|
| `AssociateExternalConnection` | Adds an existing external connection to a repository. | [operations-1.md](operations-1.md#associateexternalconnection) |
| `CopyPackageVersions` | Copies package versions from one repository to another repository in the same domain. | [operations-1.md](operations-1.md#copypackageversions) |
| `CreateDomain` | Creates a domain. | [operations-1.md](operations-1.md#createdomain) |
| `CreatePackageGroup` | Creates a package group. | [operations-1.md](operations-1.md#createpackagegroup) |
| `CreateRepository` | Creates a repository. | [operations-1.md](operations-1.md#createrepository) |
| `DeleteDomain` | Deletes a domain. | [operations-1.md](operations-1.md#deletedomain) |
| `DeleteDomainPermissionsPolicy` | Deletes the resource policy set on a domain. | [operations-1.md](operations-1.md#deletedomainpermissionspolicy) |
| `DeletePackage` | Deletes a package and all associated package versions. | [operations-1.md](operations-1.md#deletepackage) |
| `DeletePackageGroup` | Deletes a package group. | [operations-1.md](operations-1.md#deletepackagegroup) |
| `DeletePackageVersions` | Deletes one or more versions of a package. | [operations-1.md](operations-1.md#deletepackageversions) |
| `DeleteRepository` | Deletes a repository. | [operations-1.md](operations-1.md#deleterepository) |
| `DeleteRepositoryPermissionsPolicy` | Deletes the resource policy that is set on a repository. | [operations-1.md](operations-1.md#deleterepositorypermissionspolicy) |
| `DescribeDomain` | Returns a DomainDescription object that contains information about the requested domain. | [operations-1.md](operations-1.md#describedomain) |
| `DescribePackage` | Returns a PackageDescription object that contains information about the requested package. | [operations-1.md](operations-1.md#describepackage) |
| `DescribePackageGroup` | Returns a PackageGroupDescription object that contains information about the requested package group. | [operations-1.md](operations-1.md#describepackagegroup) |
| `DescribePackageVersion` | Returns a PackageVersionDescription object that contains information about the requested package version. | [operations-1.md](operations-1.md#describepackageversion) |
| `DescribeRepository` | Returns a `RepositoryDescription` object that contains detailed information about the requested repository. | [operations-1.md](operations-1.md#describerepository) |
| `DisassociateExternalConnection` | Removes an existing external connection from a repository. | [operations-1.md](operations-1.md#disassociateexternalconnection) |
| `DisposePackageVersions` | Deletes the assets in package versions and sets the package versions' status to `Disposed`. | [operations-1.md](operations-1.md#disposepackageversions) |
| `GetAssociatedPackageGroup` | Returns the most closely associated package group to the specified package. | [operations-1.md](operations-1.md#getassociatedpackagegroup) |
| `GetAuthorizationToken` | Generates a temporary authorization token for accessing repositories in the domain. | [operations-1.md](operations-1.md#getauthorizationtoken) |
| `GetDomainPermissionsPolicy` | Returns the resource policy attached to the specified domain. | [operations-1.md](operations-1.md#getdomainpermissionspolicy) |
| `GetPackageVersionAsset` | Returns an asset (or file) that is in a package. | [operations-1.md](operations-1.md#getpackageversionasset) |
| `GetPackageVersionReadme` | Gets the readme file or descriptive text for a package version. | [operations-1.md](operations-1.md#getpackageversionreadme) |
| `GetRepositoryEndpoint` | Returns the endpoint of a repository for a specific package format. | [operations-1.md](operations-1.md#getrepositoryendpoint) |
| `GetRepositoryPermissionsPolicy` | Returns the resource policy that is set on a repository. | [operations-1.md](operations-1.md#getrepositorypermissionspolicy) |
| `ListAllowedRepositoriesForGroup` | Lists the repositories in the added repositories list of the specified restriction type for a package group. | [operations-1.md](operations-1.md#listallowedrepositoriesforgroup) |
| `ListAssociatedPackages` | Returns a list of packages associated with the requested package group. | [operations-1.md](operations-1.md#listassociatedpackages) |
| `ListDomains` | Returns a list of DomainSummary objects for all domains owned by the Amazon Web Services account that makes this call. | [operations-1.md](operations-1.md#listdomains) |
| `ListPackageGroups` | Returns a list of package groups in the requested domain. | [operations-1.md](operations-1.md#listpackagegroups) |
| `ListPackageVersionAssets` | Returns a list of AssetSummary objects for assets in a package version. | [operations-1.md](operations-1.md#listpackageversionassets) |
| `ListPackageVersionDependencies` | Returns the direct dependencies for a package version. | [operations-1.md](operations-1.md#listpackageversiondependencies) |
| `ListPackageVersions` | Returns a list of PackageVersionSummary objects for package versions in a repository that match the request parameters. | [operations-1.md](operations-1.md#listpackageversions) |
| `ListPackages` | Returns a list of PackageSummary objects for packages in a repository that match the request parameters. | [operations-1.md](operations-1.md#listpackages) |
| `ListRepositories` | Returns a list of RepositorySummary objects. | [operations-1.md](operations-1.md#listrepositories) |
| `ListRepositoriesInDomain` | Returns a list of RepositorySummary objects. | [operations-1.md](operations-1.md#listrepositoriesindomain) |
| `ListSubPackageGroups` | Returns a list of direct children of the specified package group. | [operations-1.md](operations-1.md#listsubpackagegroups) |
| `ListTagsForResource` | Gets information about Amazon Web Services tags for a specified Amazon Resource Name (ARN) in CodeArtifact. | [operations-1.md](operations-1.md#listtagsforresource) |
| `PublishPackageVersion` | Creates a new package version containing one or more assets (or files). | [operations-1.md](operations-1.md#publishpackageversion) |
| `PutDomainPermissionsPolicy` | Sets a resource policy on a domain that specifies permissions to access it. | [operations-1.md](operations-1.md#putdomainpermissionspolicy) |
| `PutPackageOriginConfiguration` | Sets the package origin configuration for a package. | [operations-1.md](operations-1.md#putpackageoriginconfiguration) |
| `PutRepositoryPermissionsPolicy` | Sets the resource policy on a repository that specifies permissions to access it. | [operations-1.md](operations-1.md#putrepositorypermissionspolicy) |
| `TagResource` | Adds or updates tags for a resource in CodeArtifact. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes tags from a resource in CodeArtifact. | [operations-1.md](operations-1.md#untagresource) |
| `UpdatePackageGroup` | Updates a package group. | [operations-1.md](operations-1.md#updatepackagegroup) |
| `UpdatePackageGroupOriginConfiguration` | Updates the package origin configuration for a package group. | [operations-1.md](operations-1.md#updatepackagegrouporiginconfiguration) |
| `UpdatePackageVersionsStatus` | Updates the status of one or more versions of a package. | [operations-1.md](operations-1.md#updatepackageversionsstatus) |
| `UpdateRepository` | Update the properties of a repository. | [operations-1.md](operations-1.md#updaterepository) |
| Data types | Structures, unions, enums and errors referenced by the operations of `codeartifact`. | [shapes-1.md](shapes-1.md) |
