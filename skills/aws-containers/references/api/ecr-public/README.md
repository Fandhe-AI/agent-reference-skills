# Amazon Elastic Container Registry Public API (ecr-public)

| Name | Description | Path |
|---|---|---|
| `AssociateRepositories` | Associates a repository with another repository of a different type in the same public registry, so that the Amazon ECR ... | [operations-1.md](operations-1.md#associaterepositories) |
| `BatchCheckLayerAvailability` | Checks the availability of one or more image layers that are within a repository in a public registry. | [operations-1.md](operations-1.md#batchchecklayeravailability) |
| `BatchDeleteImage` | Deletes a list of specified images that are within a repository in a public registry. | [operations-1.md](operations-1.md#batchdeleteimage) |
| `CompleteLayerUpload` | Informs Amazon ECR that the image layer upload is complete for a specified public registry, repository name, and upload ... | [operations-1.md](operations-1.md#completelayerupload) |
| `CreatePremiumRepository` | Creates a premium repository in a public registry for paid content that's sold through Amazon Web Services Marketplace. | [operations-1.md](operations-1.md#createpremiumrepository) |
| `CreateRepository` | Creates a repository in a public registry. | [operations-1.md](operations-1.md#createrepository) |
| `DeletePremiumRepository` | Deletes a premium repository in a public registry. | [operations-1.md](operations-1.md#deletepremiumrepository) |
| `DeletePremiumRepositoryPolicy` | Deletes the repository policy that's associated with the specified premium repository. | [operations-1.md](operations-1.md#deletepremiumrepositorypolicy) |
| `DeleteRepository` | Deletes a repository in a public registry. | [operations-1.md](operations-1.md#deleterepository) |
| `DeleteRepositoryPolicy` | Deletes the repository policy that's associated with the specified repository. | [operations-1.md](operations-1.md#deleterepositorypolicy) |
| `DescribeEntitledImageTags` | Returns the image tag details for a premium repository that you're entitled to through an Amazon Web Services ... | [operations-1.md](operations-1.md#describeentitledimagetags) |
| `DescribeEntitledImages` | Returns metadata about the images in a premium repository that you're entitled to through an Amazon Web Services ... | [operations-1.md](operations-1.md#describeentitledimages) |
| `DescribeEntitledRepositories` | Returns the premium repositories that you're entitled to through your active Amazon Web Services Marketplace purchases. | [operations-1.md](operations-1.md#describeentitledrepositories) |
| `DescribeImageScanFindings` | Returns the scan status and vulnerability findings for an image in a premium repository. | [operations-1.md](operations-1.md#describeimagescanfindings) |
| `DescribeImageTags` | Returns the image tag details for a repository in a public registry. | [operations-1.md](operations-1.md#describeimagetags) |
| `DescribeImages` | Returns metadata that's related to the images in a repository in a public registry. | [operations-1.md](operations-1.md#describeimages) |
| `DescribePremiumRepositories` | Describes the premium repositories in a public registry, including their Amazon Web Services Marketplace products, ... | [operations-1.md](operations-1.md#describepremiumrepositories) |
| `DescribeRegistries` | Returns details for a public registry. | [operations-1.md](operations-1.md#describeregistries) |
| `DescribeRepositories` | Describes repositories that are in a public registry. | [operations-1.md](operations-1.md#describerepositories) |
| `DisassociateRepositories` | Removes the association between two repositories in a public registry. | [operations-1.md](operations-1.md#disassociaterepositories) |
| `GetAuthorizationToken` | Retrieves an authorization token. | [operations-1.md](operations-1.md#getauthorizationtoken) |
| `GetDownloadUrlForPublisherReport` | Returns a URL that you can use to download a publisher report as a compressed CSV file. | [operations-1.md](operations-1.md#getdownloadurlforpublisherreport) |
| `GetPremiumRepositoryCatalogData` | Retrieves the catalog data that's associated with a premium repository. | [operations-1.md](operations-1.md#getpremiumrepositorycatalogdata) |
| `GetPremiumRepositoryPolicy` | Retrieves the repository policy for the specified premium repository. | [operations-1.md](operations-1.md#getpremiumrepositorypolicy) |
| `GetRegistryCatalogData` | Retrieves catalog metadata for a public registry. | [operations-1.md](operations-1.md#getregistrycatalogdata) |
| `GetRepositoryCatalogData` | Retrieve catalog metadata for a repository in a public registry. | [operations-1.md](operations-1.md#getrepositorycatalogdata) |
| `GetRepositoryPolicy` | Retrieves the repository policy for the specified repository. | [operations-1.md](operations-1.md#getrepositorypolicy) |
| `InitiateLayerUpload` | Notifies Amazon ECR that you intend to upload an image layer. | [operations-1.md](operations-1.md#initiatelayerupload) |
| `ListPublisherReports` | Lists the publisher reports for your public registry that were created in the last 365 days. | [operations-1.md](operations-1.md#listpublisherreports) |
| `ListTagsForResource` | List the tags for an Amazon ECR Public resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `PutImage` | Creates or updates the image manifest and tags that are associated with an image. | [operations-1.md](operations-1.md#putimage) |
| `PutPremiumRepositoryCatalogData` | Updates the catalog data for a premium repository. | [operations-1.md](operations-1.md#putpremiumrepositorycatalogdata) |
| `PutPremiumRepositoryProducts` | Replaces the list of Amazon Web Services Marketplace products for a premium repository. | [operations-1.md](operations-1.md#putpremiumrepositoryproducts) |
| `PutRegistryCatalogData` | Create or update the catalog data for a public registry. | [operations-1.md](operations-1.md#putregistrycatalogdata) |
| `PutRepositoryCatalogData` | Creates or updates the catalog data for a repository in a public registry. | [operations-1.md](operations-1.md#putrepositorycatalogdata) |
| `SetImageStatus` | Sets the status of an image in a premium repository to `ACTIVE` or `DEPRECATED`. | [operations-1.md](operations-1.md#setimagestatus) |
| `SetPremiumRepositoryPolicy` | Applies a repository policy to the specified premium repository to control access permissions. | [operations-2.md](operations-2.md#setpremiumrepositorypolicy) |
| `SetRepositoryPolicy` | Applies a repository policy to the specified public repository to control access permissions. | [operations-2.md](operations-2.md#setrepositorypolicy) |
| `SetRepositoryState` | Sets the state of a premium repository. | [operations-2.md](operations-2.md#setrepositorystate) |
| `TagResource` | Associates the specified tags to a resource with the specified `resourceArn`. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Deletes specified tags from a resource. | [operations-2.md](operations-2.md#untagresource) |
| `UploadLayerPart` | Uploads an image layer part to Amazon ECR. | [operations-2.md](operations-2.md#uploadlayerpart) |
| Data types | Structures, unions, enums and errors referenced by the operations of `ecr-public`. | [shapes-1.md](shapes-1.md) |
