---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_eks.html
---

# Amazon Elastic Kubernetes Service IAM actions, resources and condition keys (`eks`)

## Signature / Usage

Use `eks:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `eks` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/eks/latest/userguide/security-iam-id-based-policy-examples.html (lines 248-255 of its Markdown twin https://docs.aws.amazon.com/eks/latest/userguide/security-iam-id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Action": "eks:CancelUpdate",
    "Resource": "arn:aws:eks:us-west-2:111122223333:cluster/my-cluster"
  }]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `eks:ActivateCertificateAuthority` | Grants permission to activate a certificate authority for an Amazon EKS cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `eks:AssociateAccessPolicy` | Grants permission to associate an Amazon EKS access policy to an Amazon EKS access entry | Write | access-entry\* | `aws:ResourceTag/${TagKey}`, `eks:accessEntryType`, `eks:accessScope`, `eks:clusterName`, `eks:kubernetesGroups`, `eks:namespaces`, `eks:policyArn`, `eks:principalArn`, `eks:username` |
| `eks:AssociateEncryptionConfig` | Grants permission to associate encryption configuration to a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `eks:encryptionConfigProviderKeyArns` |
| `eks:AssociateIdentityProviderConfig` | Grants permission to associate an identity provider configuration to a cluster | Write | cluster\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `eks:clientId`, `eks:issuerUrl` |
| `eks:CancelUpdate` | Grants permission to cancel an in-progress Kubernetes version update for an Amazon EKS cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `eks:CreateAccessEntry` | Grants permission to create an Amazon EKS access entry | Write | cluster\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `eks:accessEntryType`, `eks:kubernetesGroups`, `eks:principalArn`, `eks:username` |
| `eks:CreateAddon` | Grants permission to create an Amazon EKS add-on | Write | cluster\*, podidentityassociation | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `eks:CreateCapability` | Grants permission to create a capability for an Amazon EKS cluster | Write | cluster\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `eks:CreateCertificateAuthority` | Grants permission to create a certificate authority for an Amazon EKS cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `eks:CreateCluster` | Grants permission to create an Amazon EKS cluster | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `eks:authenticationMode`, `eks:blockStorageEnabled`, `eks:bootstrapClusterCreatorAdminPermissions`, `eks:bootstrapSelfManagedAddons`, `eks:computeConfigEnabled`, `eks:controlPlaneEgressMode`, `eks:controlPlaneScalingTier`, `eks:deletionProtection`, `eks:elasticLoadBalancingEnabled`, `eks:encryptionConfigProviderKeyArns`, `eks:endpointPrivateAccess`, `eks:endpointPublicAccess`, `eks:kubeApiServerConfig`, `eks:kubeControllerManagerConfig`, `eks:kubernetesVersion`, `eks:kubeSchedulerConfig`, `eks:loggingType/${type}`, `eks:supportType`, `eks:zonalShiftEnabled` |
| `eks:CreateEksAnywhereSubscription` | Grants permission to create an EKS Anywhere subscription | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `eks:CreateFargateProfile` | Grants permission to create an AWS Fargate profile | Write | cluster\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `eks:CreateNodegroup` | Grants permission to create an Amazon EKS Nodegroup | Write | cluster\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `eks:CreatePodIdentityAssociation` | Grants permission to create an EKS Pod Identity association | Write | cluster\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `eks:DeleteAccessEntry` | Grants permission to delete an Amazon EKS access entry | Write | access-entry\* | `aws:ResourceTag/${TagKey}`, `eks:accessEntryType`, `eks:clusterName`, `eks:kubernetesGroups`, `eks:principalArn`, `eks:username` |
| `eks:DeleteAddon` | Grants permission to delete an Amazon EKS add-on | Write | addon\*, podidentityassociation | `aws:ResourceTag/${TagKey}` |
| `eks:DeleteCapability` | Grants permission to delete a capability from an Amazon EKS cluster | Write | capability\* | `aws:ResourceTag/${TagKey}` |
| `eks:DeleteCertificateAuthority` | Grants permission to delete a certificate authority from an Amazon EKS cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `eks:DeleteCluster` | Grants permission to delete an Amazon EKS cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `eks:DeleteEksAnywhereSubscription` | Grants permission to describe an EKS Anywhere subscription | Write | eks-anywhere-subscription\* | `aws:ResourceTag/${TagKey}` |
| `eks:DeleteFargateProfile` | Grants permission to delete an AWS Fargate profile | Write | fargateprofile\* | `aws:ResourceTag/${TagKey}` |
| `eks:DeleteNodegroup` | Grants permission to delete an Amazon EKS Nodegroup | Write | nodegroup\* | `aws:ResourceTag/${TagKey}` |
| `eks:DeletePodIdentityAssociation` | Grants permission to delete an EKS Pod Identity association | Write | podidentityassociation\* | `aws:ResourceTag/${TagKey}` |
| `eks:DeregisterCluster` | Grants permission to deregister an External cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `eks:DescribeAccessEntry` | Grants permission to describe an Amazon EKS access entry | Read | access-entry\* | `aws:ResourceTag/${TagKey}`, `eks:accessEntryType`, `eks:clusterName`, `eks:kubernetesGroups`, `eks:principalArn`, `eks:username` |
| `eks:DescribeAddon` | Grants permission to retrieve descriptive information about an Amazon EKS add-on | Read | addon\* | `aws:ResourceTag/${TagKey}` |
| `eks:DescribeAddonConfiguration` | Grants permission to list configuration options about an Amazon EKS add-on | Read | not listed | not listed |
| `eks:DescribeAddonVersions` | Grants permission to retrieve descriptive version information about the add-ons that Amazon EKS Add-ons supports | Read | not listed | not listed |
| `eks:DescribeCapability` | Grants permission to describe a capability for an Amazon EKS cluster | Read | capability\* | `aws:ResourceTag/${TagKey}` |
| `eks:DescribeCertificateAuthority` | Grants permission to retrieve descriptive information about a certificate authority for an Amazon EKS cluster | Read | cluster\* | `aws:ResourceTag/${TagKey}` |
| `eks:DescribeCluster` | Grants permission to retrieve descriptive information about an Amazon EKS cluster | Read | cluster\* | `aws:ResourceTag/${TagKey}` |
| `eks:DescribeClusterVersions` | Grants permission to retrieve descriptive information about Kubernetes versions that Amazon EKS clusters support | Read | not listed | not listed |
| `eks:DescribeEksAnywhereSubscription` | Grants permission to describe an EKS Anywhere subscription | Read | eks-anywhere-subscription\* | `aws:ResourceTag/${TagKey}` |
| `eks:DescribeFargateProfile` | Grants permission to retrieve descriptive information about an AWS Fargate profile associated with a cluster | Read | fargateprofile\* | `aws:ResourceTag/${TagKey}` |
| `eks:DescribeIdentityProviderConfig` | Grants permission to retrieve descriptive information about an Idp config associated with a cluster | Read | identityproviderconfig\* | `aws:ResourceTag/${TagKey}` |
| `eks:DescribeInsight` | Grants permission to retrieve descriptive information of a detected insight for a specified cluster | Read | cluster\* | `aws:ResourceTag/${TagKey}` |
| `eks:DescribeInsightsRefresh` | Grants permission to retrieve the status of the latest on-demand cluster insights refresh operation | Read | cluster\* | `aws:ResourceTag/${TagKey}` |
| `eks:DescribeNodegroup` | Grants permission to retrieve descriptive information about an Amazon EKS nodegroup | Read | nodegroup\* | `aws:ResourceTag/${TagKey}` |
| `eks:DescribePodIdentityAssociation` | Grants permission to describe an EKS Pod Identity association | Read | podidentityassociation\* | `aws:ResourceTag/${TagKey}` |
| `eks:DescribeUpdate` | Grants permission to retrieve a given update for a given Amazon EKS cluster/nodegroup/add-on (in the specified or default region) | Read | addon, capability, cluster\*, nodegroup | `aws:ResourceTag/${TagKey}` |
| `eks:DisassociateAccessPolicy` | Grants permission to disassociate an Amazon EKS access policy from an Amazon EKS acces entry | Write | access-entry\* | `aws:ResourceTag/${TagKey}`, `eks:accessEntryType`, `eks:accessScope`, `eks:clusterName`, `eks:kubernetesGroups`, `eks:namespaces`, `eks:policyArn`, `eks:principalArn`, `eks:username` |
| `eks:DisassociateIdentityProviderConfig` | Grants permission to delete an asssociated Idp config | Write | identityproviderconfig\* | `aws:ResourceTag/${TagKey}` |
| `eks:ListAccessEntries` | Grants permission to list all Amazon EKS access entries | List | cluster\* | `aws:ResourceTag/${TagKey}` |
| `eks:ListAccessPolicies` | Grants permission to list Amazon EKS access policies | List | not listed | not listed |
| `eks:ListAddons` | Grants permission to list the Amazon EKS add-ons in your AWS account (in the specified or default region) for a given cluster | List | cluster\* | `aws:ResourceTag/${TagKey}` |
| `eks:ListAssociatedAccessPolicies` | Grants permission to list associated access policy on and Amazon EKS access entry | List | access-entry\* | `aws:ResourceTag/${TagKey}`, `eks:accessEntryType`, `eks:clusterName`, `eks:kubernetesGroups`, `eks:principalArn`, `eks:username` |
| `eks:ListCapabilities` | Grants permission to list capabilities for an Amazon EKS cluster | List | cluster\* | `aws:ResourceTag/${TagKey}` |
| `eks:ListCertificateAuthorities` | Grants permission to list the certificate authorities for an Amazon EKS cluster | List | cluster\* | `aws:ResourceTag/${TagKey}` |
| `eks:ListClusters` | Grants permission to list the Amazon EKS clusters in your AWS account (in the specified or default region) | List | not listed | not listed |
| `eks:ListDashboardData` | Grants permission to list dashboard data. The Amazon EKS Dashboard aggregates information about cluster resources across multiple accounts and regions. The dashboard includes information about EC2 Instances and EKS Cluster versions | Read | dashboard\* | `aws:ResourceTag/${TagKey}` |
| `eks:ListDashboardResources` | Grants permission to list dashboard resources. The Amazon EKS Dashboard aggregates information about cluster resources across multiple accounts and regions. The dashboard includes information about EC2 Instances and EKS Cluster versions | Read | dashboard\* | `aws:ResourceTag/${TagKey}` |
| `eks:ListEksAnywhereSubscriptions` | Grants permission to list EKS Anywhere subscriptions | List | not listed | not listed |
| `eks:ListFargateProfiles` | Grants permission to list the AWS Fargate profiles in your AWS account (in the specified or default region) associated with a given cluster | List | cluster\* | `aws:ResourceTag/${TagKey}` |
| `eks:ListIdentityProviderConfigs` | Grants permission to list the Idp configs in your AWS account (in the specified or default region) associated with a given cluster | List | cluster\* | `aws:ResourceTag/${TagKey}` |
| `eks:ListInsights` | Grants permission to list all detected insights for a specified cluster | List | cluster\* | `aws:ResourceTag/${TagKey}` |
| `eks:ListNodegroups` | Grants permission to list the Amazon EKS nodegroups in your AWS account (in the specified or default region) attached to given cluster | List | cluster\* | `aws:ResourceTag/${TagKey}` |
| `eks:ListPodIdentityAssociations` | Grants permission to list EKS Pod Identity associations | List | cluster\* | `aws:ResourceTag/${TagKey}` |
| `eks:ListTagsForResource` | Grants permission to list tags for the specified resource | Read | addon, capability, cluster, dashboard, eks-anywhere-subscription, fargateprofile, identityproviderconfig, nodegroup | `aws:ResourceTag/${TagKey}` |
| `eks:ListUpdates` | Grants permission to list the updates for a given Amazon EKS cluster/nodegroup/add-on (in the specified or default region) | List | addon, capability, cluster\*, nodegroup | `aws:ResourceTag/${TagKey}` |
| `eks:RegisterCluster` | Grants permission to register an External cluster | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `eks:StartInsightsRefresh` | Grants permission to initiate an on-demand refresh operation for cluster insights, getting the latest analysis outside of the standard refresh schedule | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `eks:TagResource` | Grants permission to tag the specified resource | Tagging, Write | access-entry, addon, capability, cluster, dashboard, eks-anywhere-subscription, fargateprofile, identityproviderconfig, nodegroup, podidentityassociation | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `eks:accessEntryType`, `eks:clusterName`, `eks:kubernetesGroups`, `eks:principalArn`, `eks:username` |
| `eks:UntagResource` | Grants permission to untag the specified resource | Tagging, Write | access-entry, addon, capability, cluster, dashboard, eks-anywhere-subscription, fargateprofile, identityproviderconfig, nodegroup, podidentityassociation | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `eks:accessEntryType`, `eks:clusterName`, `eks:kubernetesGroups`, `eks:principalArn`, `eks:username` |
| `eks:UpdateAccessEntry` | Grants permission to update an Amazon EKS access entry | Write | access-entry\* | `aws:ResourceTag/${TagKey}`, `eks:accessEntryType`, `eks:clusterName`, `eks:kubernetesGroups`, `eks:principalArn`, `eks:username` |
| `eks:UpdateAddon` | Grants permission to update Amazon EKS add-on configurations, such as the VPC-CNI version | Write | addon\*, podidentityassociation | `aws:ResourceTag/${TagKey}` |
| `eks:UpdateCapability` | Grants permission to update a capability for an Amazon EKS cluster | Write | capability\* | `aws:ResourceTag/${TagKey}` |
| `eks:UpdateClusterConfig` | Grants permission to update Amazon EKS cluster configurations (eg: API server endpoint access) | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `eks:authenticationMode`, `eks:blockStorageEnabled`, `eks:computeConfigEnabled`, `eks:controlPlaneEgressMode`, `eks:controlPlaneScalingTier`, `eks:deletionProtection`, `eks:elasticLoadBalancingEnabled`, `eks:endpointPrivateAccess`, `eks:endpointPublicAccess`, `eks:kubeApiServerConfig`, `eks:kubeControllerManagerConfig`, `eks:kubeSchedulerConfig`, `eks:loggingType/${type}`, `eks:supportType`, `eks:zonalShiftEnabled` |
| `eks:UpdateClusterVersion` | Grants permission to update the Kubernetes version of an Amazon EKS cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `eks:kubernetesVersion` |
| `eks:UpdateEksAnywhereSubscription` | Grants permission to update an EKS Anywhere subscription | Write | eks-anywhere-subscription\* | `aws:ResourceTag/${TagKey}` |
| `eks:UpdateNodegroupConfig` | Grants permission to update Amazon EKS nodegroup configurations (eg: min/max/desired capacity or labels) | Write | nodegroup\* | `aws:ResourceTag/${TagKey}` |
| `eks:UpdateNodegroupVersion` | Grants permission to update the Kubernetes version of an Amazon EKS nodegroup | Write | nodegroup\* | `aws:ResourceTag/${TagKey}` |
| `eks:UpdatePodIdentityAssociation` | Grants permission to update an EKS Pod Identity association | Write | podidentityassociation\* | `aws:ResourceTag/${TagKey}` |
| `eks:AccessKubernetesApi` | Grants permission to view Kubernetes objects via AWS EKS console | Read | cluster\* | `aws:ResourceTag/${TagKey}` |
| `eks:MutateViaKubernetesApi` | Grants permission to modify Kubernetes objects via AWS console | Write | cluster\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `access-entry` | `arn:${Partition}:eks:${Region}:${Account}:access-entry/${ClusterName}/${IamIdentityType}/${IamIdentityAccountID}/${IamIdentityName}/${UUID}` | `aws:ResourceTag/${TagKey}`, `eks:accessEntryType`, `eks:clusterName`, `eks:kubernetesGroups`, `eks:principalArn`, `eks:username` |
| `access-policy` | `arn:${Partition}:eks::aws:cluster-access-policy/${AccessPolicyName}` | not listed |
| `addon` | `arn:${Partition}:eks:${Region}:${Account}:addon/${ClusterName}/${AddonName}/${UUID}` | `aws:ResourceTag/${TagKey}` |
| `capability` | `arn:${Partition}:eks:${Region}:${Account}:capability/${ClusterName}/${CapabilityType}/${CapabilityName}/${UUID}` | `aws:ResourceTag/${TagKey}` |
| `cluster` | `arn:${Partition}:eks:${Region}:${Account}:cluster/${ClusterName}` | `aws:ResourceTag/${TagKey}` |
| `dashboard` | `arn:${Partition}:eks:${Region}:${Account}:dashboard/${DashboardName}` | `aws:ResourceTag/${TagKey}` |
| `eks-anywhere-subscription` | `arn:${Partition}:eks:${Region}:${Account}:eks-anywhere-subscription/${UUID}` | `aws:ResourceTag/${TagKey}` |
| `fargateprofile` | `arn:${Partition}:eks:${Region}:${Account}:fargateprofile/${ClusterName}/${FargateProfileName}/${UUID}` | `aws:ResourceTag/${TagKey}` |
| `identityproviderconfig` | `arn:${Partition}:eks:${Region}:${Account}:identityproviderconfig/${ClusterName}/${IdentityProviderType}/${IdentityProviderConfigName}/${UUID}` | `aws:ResourceTag/${TagKey}` |
| `nodegroup` | `arn:${Partition}:eks:${Region}:${Account}:nodegroup/${ClusterName}/${NodegroupName}/${UUID}` | `aws:ResourceTag/${TagKey}` |
| `podidentityassociation` | `arn:${Partition}:eks:${Region}:${Account}:podidentityassociation/${ClusterName}/${UUID}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a key that is present in the request the user makes to the EKS service | String |
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key and value pair | String |
| `aws:TagKeys` | Filters access by the list of all the tag key names present in the request the user makes to the EKS service | ArrayOfString |
| `eks:accessEntryType` | Filters access by the access entry type present in the access entry requests the user makes to the EKS service | String |
| `eks:accessScope` | Filters access by the accessScope present in the associate / disassociate access policy requests the user makes to the EKS service | String |
| `eks:authenticationMode` | Filters access by the authenticationMode present in the create / update cluster request | String |
| `eks:blockStorageEnabled` | Filters access by the block storage enabled parameter in the create / update cluster request | Bool |
| `eks:bootstrapClusterCreatorAdminPermissions` | Filters access by the bootstrapClusterCreatorAdminPermissions present in the create cluster request | Bool |
| `eks:bootstrapSelfManagedAddons` | Filters access by the bootstrapSelfManagedAddons present in the create cluster request | Bool |
| `eks:clientId` | Filters access by the clientId present in the associateIdentityProviderConfig request the user makes to the EKS service | String |
| `eks:clusterName` | Filters access by the clusterName present in the access entry requests the user makes to the EKS service | String |
| `eks:computeConfigEnabled` | Filters access by the compute config enabled parameter in the create / update cluster request | Bool |
| `eks:controlPlaneEgressMode` | Filters access by the control plane egress mode specified in the create / update cluster request | String |
| `eks:controlPlaneScalingTier` | Filters access by the control plane scaling tier in the create / update cluster request | String |
| `eks:deletionProtection` | Filters access by the deletion protection setting in the create / update cluster request | Bool |
| `eks:elasticLoadBalancingEnabled` | Filters access by the elastic load balancing enabled parameter in the create / update cluster request | Bool |
| `eks:encryptionConfigProviderKeyArns` | Filters access by the KMS key ARNs in the create cluster / Associate Encryption Config request | ArrayOfARN |
| `eks:endpointPrivateAccess` | Filters access by the endpoint private access setting in the create / update cluster request | Bool |
| `eks:endpointPublicAccess` | Filters access by the endpoint public access setting in the create / update cluster request | Bool |
| `eks:issuerUrl` | Filters access by the issuerUrl present in the associateIdentityProviderConfig request the user makes to the EKS service | String |
| `eks:kubeApiServerConfig` | Filters access by whether the kube-api-server configuration is present in the create / update cluster request | Bool |
| `eks:kubeControllerManagerConfig` | Filters access by whether the kube-controller-manager configuration is present in the create / update cluster request | Bool |
| `eks:kubeSchedulerConfig` | Filters access by whether the kube-scheduler configuration is present in the create / update cluster request | Bool |
| `eks:kubernetesGroups` | Filters access by the kubernetesGroups present in the access entry requests the user makes to the EKS service | ArrayOfString |
| `eks:kubernetesVersion` | Filters access by the Kubernetes version in the create cluster/ update cluster version request | String |
| `eks:loggingType/${type}` | Filters access by the cluster logging enabled and type parameter in the create / update cluster request | Bool |
| `eks:namespaces` | Filters access by the namespaces present in the associate / disassociate access policy requests the user makes to the EKS service | ArrayOfString |
| `eks:policyArn` | Filters access by the policyArn present in the access entry requests the user makes to the EKS service | ARN |
| `eks:principalArn` | Filters access by the principalArn present in the access entry requests requests the user makes to the EKS service | ARN |
| `eks:supportType` | Filters access by the supportType present in the create / update cluster request | String |
| `eks:username` | Filters access by the Kubernetes username present in the access entry requests the user makes to the EKS service | String |
| `eks:zonalShiftEnabled` | Filters access by the zonal shift enabled setting in the create / update cluster request | Bool |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `ActivateCertificateAuthority` | not listed | `eks:ActivateCertificateAuthority` |
| `AssociateAccessPolicy` | not listed | `eks:AssociateAccessPolicy` |
| `AssociateEncryptionConfig` | not listed | `eks:AssociateEncryptionConfig` |
| `AssociateIdentityProviderConfig` | not listed | `eks:AssociateIdentityProviderConfig`, `eks:TagResource` |
| `CancelUpdate` | not listed | `eks:CancelUpdate` |
| `CreateAccessEntry` | not listed | `eks:CreateAccessEntry`, `eks:TagResource`, `iam:PassRole` |
| `CreateAddon` | not listed | `eks:CreateAddon`, `eks:TagResource`, `iam:PassRole` |
| `CreateCapability` | not listed | `eks:CreateCapability`, `eks:TagResource`, `iam:PassRole` |
| `CreateCertificateAuthority` | not listed | `eks:CreateCertificateAuthority` |
| `CreateCluster` | not listed | `eks:CreateAccessEntry`, `eks:CreateCluster`, `eks:TagResource`, `iam:PassRole` |
| `CreateEksAnywhereSubscription` | not listed | `eks:CreateEksAnywhereSubscription`, `eks:TagResource` |
| `CreateFargateProfile` | not listed | `eks:CreateFargateProfile`, `eks:TagResource`, `iam:PassRole` |
| `CreateNodegroup` | not listed | `eks:CreateNodegroup`, `eks:TagResource`, `iam:PassRole` |
| `CreatePodIdentityAssociation` | not listed | `eks:CreatePodIdentityAssociation`, `eks:TagResource`, `iam:PassRole`, `iam:PassWorkloadIdentityTemplate` |
| `DeleteAccessEntry` | not listed | `eks:DeleteAccessEntry` |
| `DeleteAddon` | not listed | `eks:DeleteAddon` |
| `DeleteCapability` | not listed | `eks:DeleteCapability` |
| `DeleteCertificateAuthority` | not listed | `eks:DeleteCertificateAuthority` |
| `DeleteCluster` | not listed | `eks:DeleteCluster` |
| `DeleteEksAnywhereSubscription` | not listed | `eks:DeleteEksAnywhereSubscription` |
| `DeleteFargateProfile` | not listed | `eks:DeleteFargateProfile` |
| `DeleteNodegroup` | not listed | `eks:DeleteNodegroup` |
| `DeletePodIdentityAssociation` | not listed | `eks:DeletePodIdentityAssociation` |
| `DeregisterCluster` | not listed | `eks:DeregisterCluster` |
| `DescribeAccessEntry` | not listed | `eks:DescribeAccessEntry` |
| `DescribeAddon` | not listed | `eks:DescribeAddon` |
| `DescribeAddonConfiguration` | not listed | `eks:DescribeAddonConfiguration` |
| `DescribeAddonVersions` | not listed | `eks:DescribeAddonVersions` |
| `DescribeCapability` | not listed | `eks:DescribeCapability` |
| `DescribeCertificateAuthority` | not listed | `eks:DescribeCertificateAuthority` |
| `DescribeCluster` | not listed | `eks:DescribeCluster` |
| `DescribeClusterVersions` | not listed | `eks:DescribeClusterVersions` |
| `DescribeEksAnywhereSubscription` | not listed | `eks:DescribeEksAnywhereSubscription` |
| `DescribeFargateProfile` | not listed | `eks:DescribeFargateProfile` |
| `DescribeIdentityProviderConfig` | not listed | `eks:DescribeIdentityProviderConfig` |
| `DescribeInsight` | not listed | `eks:DescribeInsight` |
| `DescribeInsightsRefresh` | not listed | `eks:DescribeInsightsRefresh` |
| `DescribeNodegroup` | not listed | `eks:DescribeNodegroup` |
| `DescribePodIdentityAssociation` | not listed | `eks:DescribePodIdentityAssociation` |
| `DescribeUpdate` | not listed | `eks:DescribeUpdate` |
| `DisassociateAccessPolicy` | not listed | `eks:DisassociateAccessPolicy` |
| `DisassociateIdentityProviderConfig` | not listed | `eks:DisassociateIdentityProviderConfig` |
| `ListAccessEntries` | not listed | `eks:ListAccessEntries` |
| `ListAccessPolicies` | not listed | `eks:ListAccessPolicies` |
| `ListAddons` | not listed | `eks:ListAddons` |
| `ListAssociatedAccessPolicies` | not listed | `eks:ListAssociatedAccessPolicies` |
| `ListCapabilities` | not listed | `eks:ListCapabilities` |
| `ListCertificateAuthorities` | not listed | `eks:ListCertificateAuthorities` |
| `ListClusters` | not listed | `eks:ListClusters` |
| `ListEksAnywhereSubscriptions` | not listed | `eks:ListEksAnywhereSubscriptions` |
| `ListFargateProfiles` | not listed | `eks:ListFargateProfiles` |
| `ListIdentityProviderConfigs` | not listed | `eks:ListIdentityProviderConfigs` |
| `ListInsights` | not listed | `eks:ListInsights` |
| `ListNodegroups` | not listed | `eks:ListNodegroups` |
| `ListPodIdentityAssociations` | not listed | `eks:ListPodIdentityAssociations` |
| `ListTagsForResource` | not listed | `eks:ListTagsForResource` |
| `ListUpdates` | not listed | `eks:ListUpdates` |
| `RegisterCluster` | not listed | `eks:RegisterCluster`, `eks:TagResource`, `iam:PassRole` |
| `StartInsightsRefresh` | not listed | `eks:StartInsightsRefresh` |
| `TagResource` | not listed | `eks:TagResource` |
| `UntagResource` | not listed | `eks:UntagResource` |
| `UpdateAccessEntry` | not listed | `eks:UpdateAccessEntry` |
| `UpdateAddon` | not listed | `eks:UpdateAddon`, `iam:PassRole` |
| `UpdateCapability` | not listed | `eks:UpdateCapability`, `iam:PassRole` |
| `UpdateClusterConfig` | not listed | `eks:CreateAccessEntry`, `eks:UpdateClusterConfig`, `iam:PassRole` |
| `UpdateClusterVersion` | not listed | `eks:UpdateClusterVersion` |
| `UpdateEksAnywhereSubscription` | not listed | `eks:UpdateEksAnywhereSubscription` |
| `UpdateNodegroupConfig` | not listed | `eks:UpdateNodegroupConfig` |
| `UpdateNodegroupVersion` | not listed | `eks:UpdateNodegroupVersion` |
| `UpdatePodIdentityAssociation` | not listed | `eks:UpdatePodIdentityAssociation`, `iam:PassRole`, `iam:PassWorkloadIdentityTemplate` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_eks.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/eks/latest/userguide/security-iam-id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/eks/latest/userguide/security-iam-id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
