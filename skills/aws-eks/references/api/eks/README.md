# Amazon Elastic Kubernetes Service API (eks)

| Name | Description | Path |
|---|---|---|
| `ActivateCertificateAuthority` | Activates a successor certificate authority (CA) as the signing certificate authority for your cluster, completing a CA ... | [operations-1.md](operations-1.md#activatecertificateauthority) |
| `AssociateAccessPolicy` | Associates an access policy and its scope to an access entry. | [operations-1.md](operations-1.md#associateaccesspolicy) |
| `AssociateEncryptionConfig` | Associates an encryption configuration to an existing cluster. | [operations-1.md](operations-1.md#associateencryptionconfig) |
| `AssociateIdentityProviderConfig` | Associates an identity provider configuration to a cluster. | [operations-1.md](operations-1.md#associateidentityproviderconfig) |
| `CancelUpdate` | Cancels an in-progress update to an Amazon EKS cluster on a best-effort basis. | [operations-1.md](operations-1.md#cancelupdate) |
| `CreateAccessEntry` | Creates an access entry. | [operations-1.md](operations-1.md#createaccessentry) |
| `CreateAddon` | Creates an Amazon EKS add-on. | [operations-1.md](operations-1.md#createaddon) |
| `CreateCapability` | Creates a managed capability resource for an Amazon EKS cluster. | [operations-1.md](operations-1.md#createcapability) |
| `CreateCertificateAuthority` | Appends a successor certificate authority (CA) to your cluster, beginning the CA rotation process. | [operations-1.md](operations-1.md#createcertificateauthority) |
| `CreateCluster` | Creates an Amazon EKS control plane. | [operations-1.md](operations-1.md#createcluster) |
| `CreateEksAnywhereSubscription` | Creates an EKS Anywhere subscription. | [operations-1.md](operations-1.md#createeksanywheresubscription) |
| `CreateFargateProfile` | Creates an Fargate profile for your Amazon EKS cluster. | [operations-1.md](operations-1.md#createfargateprofile) |
| `CreateNodegroup` | Creates a managed node group for an Amazon EKS cluster. | [operations-1.md](operations-1.md#createnodegroup) |
| `CreatePodIdentityAssociation` | Creates an EKS Pod Identity association between a service account in an Amazon EKS cluster and an IAM role with EKS Pod ... | [operations-1.md](operations-1.md#createpodidentityassociation) |
| `DeleteAccessEntry` | Deletes an access entry. | [operations-1.md](operations-1.md#deleteaccessentry) |
| `DeleteAddon` | Deletes an Amazon EKS add-on. | [operations-1.md](operations-1.md#deleteaddon) |
| `DeleteCapability` | Deletes a managed capability from your Amazon EKS cluster. | [operations-1.md](operations-1.md#deletecapability) |
| `DeleteCertificateAuthority` | Deletes a certificate authority (CA) from your cluster. | [operations-1.md](operations-1.md#deletecertificateauthority) |
| `DeleteCluster` | Deletes an Amazon EKS cluster control plane. | [operations-1.md](operations-1.md#deletecluster) |
| `DeleteEksAnywhereSubscription` | Deletes an expired or inactive subscription. | [operations-1.md](operations-1.md#deleteeksanywheresubscription) |
| `DeleteFargateProfile` | Deletes an Fargate profile. | [operations-1.md](operations-1.md#deletefargateprofile) |
| `DeleteNodegroup` | Deletes a managed node group. | [operations-1.md](operations-1.md#deletenodegroup) |
| `DeletePodIdentityAssociation` | Deletes a EKS Pod Identity association. | [operations-1.md](operations-1.md#deletepodidentityassociation) |
| `DeregisterCluster` | Deregisters a connected cluster to remove it from the Amazon EKS control plane. | [operations-1.md](operations-1.md#deregistercluster) |
| `DescribeAccessEntry` | Describes an access entry. | [operations-1.md](operations-1.md#describeaccessentry) |
| `DescribeAddon` | Describes an Amazon EKS add-on. | [operations-1.md](operations-1.md#describeaddon) |
| `DescribeAddonConfiguration` | Returns configuration options. | [operations-1.md](operations-1.md#describeaddonconfiguration) |
| `DescribeAddonVersions` | Describes the versions for an add-on. | [operations-1.md](operations-1.md#describeaddonversions) |
| `DescribeCapability` | Returns detailed information about a specific managed capability in your Amazon EKS cluster, including its current ... | [operations-1.md](operations-1.md#describecapability) |
| `DescribeCertificateAuthority` | Returns detailed information about a certificate authority (CA) in your cluster, including its validity period, signing ... | [operations-1.md](operations-1.md#describecertificateauthority) |
| `DescribeCluster` | Describes an Amazon EKS cluster. | [operations-1.md](operations-1.md#describecluster) |
| `DescribeClusterVersions` | Lists available Kubernetes versions for Amazon EKS clusters. | [operations-1.md](operations-1.md#describeclusterversions) |
| `DescribeEksAnywhereSubscription` | Returns descriptive information about a subscription. | [operations-1.md](operations-1.md#describeeksanywheresubscription) |
| `DescribeFargateProfile` | Describes an Fargate profile. | [operations-1.md](operations-1.md#describefargateprofile) |
| `DescribeIdentityProviderConfig` | Describes an identity provider configuration. | [operations-1.md](operations-1.md#describeidentityproviderconfig) |
| `DescribeInsight` | Returns details about an insight that you specify using its ID. | [operations-1.md](operations-1.md#describeinsight) |
| `DescribeInsightsRefresh` | Returns the status of the latest on-demand cluster insights refresh operation. | [operations-1.md](operations-1.md#describeinsightsrefresh) |
| `DescribeNodegroup` | Describes a managed node group. | [operations-1.md](operations-1.md#describenodegroup) |
| `DescribePodIdentityAssociation` | Returns descriptive information about an EKS Pod Identity association. | [operations-1.md](operations-1.md#describepodidentityassociation) |
| `DescribeUpdate` | Describes an update to an Amazon EKS resource. | [operations-1.md](operations-1.md#describeupdate) |
| `DisassociateAccessPolicy` | Disassociates an access policy from an access entry. | [operations-1.md](operations-1.md#disassociateaccesspolicy) |
| `DisassociateIdentityProviderConfig` | Disassociates an identity provider configuration from a cluster. | [operations-1.md](operations-1.md#disassociateidentityproviderconfig) |
| `ListAccessEntries` | Lists the access entries for your cluster. | [operations-1.md](operations-1.md#listaccessentries) |
| `ListAccessPolicies` | Lists the available access policies. | [operations-1.md](operations-1.md#listaccesspolicies) |
| `ListAddons` | Lists the installed add-ons. | [operations-1.md](operations-1.md#listaddons) |
| `ListAssociatedAccessPolicies` | Lists the access policies associated with an access entry. | [operations-1.md](operations-1.md#listassociatedaccesspolicies) |
| `ListCapabilities` | Lists all managed capabilities in your Amazon EKS cluster. | [operations-1.md](operations-1.md#listcapabilities) |
| `ListCertificateAuthorities` | Lists the certificate authorities (CAs) for your cluster. | [operations-1.md](operations-1.md#listcertificateauthorities) |
| `ListClusters` | Lists the Amazon EKS clusters in your Amazon Web Services account in the specified Amazon Web Services Region. | [operations-1.md](operations-1.md#listclusters) |
| `ListEksAnywhereSubscriptions` | Displays the full description of the subscription. | [operations-1.md](operations-1.md#listeksanywheresubscriptions) |
| `ListFargateProfiles` | Lists the Fargate profiles associated with the specified cluster in your Amazon Web Services account in the specified ... | [operations-1.md](operations-1.md#listfargateprofiles) |
| `ListIdentityProviderConfigs` | Lists the identity provider configurations for your cluster. | [operations-1.md](operations-1.md#listidentityproviderconfigs) |
| `ListInsights` | Returns a list of all insights checked for against the specified cluster. | [operations-1.md](operations-1.md#listinsights) |
| `ListNodegroups` | Lists the managed node groups associated with the specified cluster in your Amazon Web Services account in the ... | [operations-1.md](operations-1.md#listnodegroups) |
| `ListPodIdentityAssociations` | List the EKS Pod Identity associations in a cluster. | [operations-2.md](operations-2.md#listpodidentityassociations) |
| `ListTagsForResource` | List the tags for an Amazon EKS resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `ListUpdates` | Lists the updates associated with an Amazon EKS resource in your Amazon Web Services account, in the specified Amazon ... | [operations-2.md](operations-2.md#listupdates) |
| `RegisterCluster` | Connects a Kubernetes cluster to the Amazon EKS control plane. | [operations-2.md](operations-2.md#registercluster) |
| `StartInsightsRefresh` | Initiates an on-demand refresh operation for cluster insights, getting the latest analysis outside of the standard ... | [operations-2.md](operations-2.md#startinsightsrefresh) |
| `TagResource` | Associates the specified tags to an Amazon EKS resource with the specified `resourceArn`. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Deletes specified tags from an Amazon EKS resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateAccessEntry` | Updates an access entry. | [operations-2.md](operations-2.md#updateaccessentry) |
| `UpdateAddon` | Updates an Amazon EKS add-on. | [operations-2.md](operations-2.md#updateaddon) |
| `UpdateCapability` | Updates the configuration of a managed capability in your Amazon EKS cluster. | [operations-2.md](operations-2.md#updatecapability) |
| `UpdateClusterConfig` | Updates an Amazon EKS cluster configuration. | [operations-2.md](operations-2.md#updateclusterconfig) |
| `UpdateClusterVersion` | Updates an Amazon EKS cluster to the specified Kubernetes version. | [operations-2.md](operations-2.md#updateclusterversion) |
| `UpdateEksAnywhereSubscription` | Update an EKS Anywhere Subscription. | [operations-2.md](operations-2.md#updateeksanywheresubscription) |
| `UpdateNodegroupConfig` | Updates an Amazon EKS managed node group configuration. | [operations-2.md](operations-2.md#updatenodegroupconfig) |
| `UpdateNodegroupVersion` | Updates the Kubernetes version or AMI version of an Amazon EKS managed node group. | [operations-2.md](operations-2.md#updatenodegroupversion) |
| `UpdatePodIdentityAssociation` | Updates a EKS Pod Identity association. | [operations-2.md](operations-2.md#updatepodidentityassociation) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `eks`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `eks`. | [shapes-2.md](shapes-2.md) |
