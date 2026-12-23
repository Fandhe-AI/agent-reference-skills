---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_odb.html
---

# AWS Service - Oracle Database@AWS IAM actions, resources and condition keys (`odb`)

## Signature / Usage

Use `odb:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `odb` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/odb/latest/UserGuide/security_iam_id-based-policy-examples.html (lines 49-289 of its Markdown twin https://docs.aws.amazon.com/odb/latest/UserGuide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowODBActions",
            "Effect": "Allow",
            "Action": [
                "odb:GetOciOnboardingStatus",
                "odb:InitializeService",
                "odb:CreateCloudExadataInfrastructure",
                "odb:GetCloudExadataInfrastructure",
                "odb:UpdateCloudExadataInfrastructure",
                "odb:GetCloudExadataInfrastructureUnallocatedResources",
                "odb:DeleteCloudExadataInfrastructure",
                "odb:ListCloudExadataInfrastructures",
                "odb:CreateCloudVmCluster",
                "odb:GetCloudVmCluster",
                "odb:DeleteCloudVmCluster",
                "odb:ListCloudVmClusters",
                "odb:CreateCloudAutonomousVmCluster",
                "odb:GetCloudAutonomousVmCluster",
                "odb:DeleteCloudAutonomousVmCluster",
                "odb:ListCloudAutonomousVmClusters",
                "odb:CreateExascaleDbStorageVault",
                "odb:GetExascaleDbStorageVault",
                "odb:UpdateExascaleDbStorageVault",
                "odb:DeleteExascaleDbStorageVault",
                "odb:ListExascaleDbStorageVaults",
                "odb:CreateExadbVmCluster",
                "odb:GetExadbVmCluster",
                "odb:UpdateExadbVmCluster",
                "odb:DeleteExadbVmCluster",
                "odb:ListExadbVmClusters",
                "odb:AssociateVirtualMachinesToExadbVmCluster",
                "odb:DisassociateVirtualMachinesFromExadbVmCluster",
                "odb:ListGiMinorVersions",
                "odb:CreateAutonomousDatabase",
                "odb:GetAutonomousDatabase",
                "odb:UpdateAutonomousDatabase",
                "odb:DeleteAutonomousDatabase",
                "odb:ListAutonomousDatabases",
                "odb:ListAutonomousDatabaseClones",
                "odb:ListAutonomousDatabasePeers",
                "odb:StartAutonomousDatabase",
                "odb:StopAutonomousDatabase",
                "odb:RebootAutonomousDatabase",
                "odb:ShrinkAutonomousDatabase",
                "odb:SwitchoverAutonomousDatabase",
                "odb:FailoverAutonomousDatabase",
                "odb:RestoreAutonomousDatabase",
                "odb:CreateAutonomousDatabaseWallet",
                "odb:GetAutonomousDatabaseWalletDetails",
                "odb:CreateAutonomousDatabaseBackup",
                "odb:GetAutonomousDatabaseBackup",
                "odb:UpdateAutonomousDatabaseBackup",
                "odb:DeleteAutonomousDatabaseBackup",
                "odb:ListAutonomousDatabaseBackups",
                "odb:CreateDbNode",
                "odb:GetDbNode",
                "odb:RebootDbNode",
                "odb:StartDbNode",
                "odb:StopDbNode",
                "odb:DeleteDbNode",
                "odb:ListDbNodes",
                "odb:GetDbServer",
                "odb:ListDbServers",
                "odb:AssociateIamRoleToResource",
                "odb:DisassociateIamRoleFromResource",
                "odb:CreateOdbNetwork",
                "odb:GetOdbNetwork",
                "odb:UpdateOdbNetwork",
                "odb:DeleteOdbNetwork",
                "odb:ListOdbNetworks",
                "odb:CreateOdbPeeringConnection",
                "odb:GetOdbPeeringConnection",
                "odb:UpdateOdbPeeringConnection",
                "odb:DeleteOdbPeeringConnection",
                "odb:ListOdbPeeringConnections",
                "odb:ListAutonomousVirtualMachines",
                "odb:ListDbSystemShapes",
                "odb:ListFlexComponents",
                "odb:ListGiVersions",
                "odb:ListSystemVersions",
                "odb:ListAutonomousDatabaseVersions",
                "odb:ListAutonomousDatabaseCharacterSets",
                "odb:PutResourcePolicy",
                "odb:GetResourcePolicy",
                "odb:DeleteResourcePolicy",
                "odb:CreateGrantShare",
                "odb:UpdateGrantShare",
                "odb:DeleteGrantShare",
                "odb:CreateOutboundIntegration",
                "odb:UpdateOutboundIntegration",
                "odb:TagResource",
                "odb:UntagResource",
                "odb:ListTagsForResource"
            ],
            "Resource": "*"
        },
        {
            "Sid": "AllowEC2DescribeActions",
            "Effect": "Allow",
            "Action": [
                "ec2:DescribeAvailabilityZones",
                "ec2:DescribeVpcs",
                "ec2:DescribeRouteTables"
            ],
            "Resource": "*"
        },
        {
            "Sid": "AllowOdbNetworkPeeringActions",
            "Effect": "Allow",
            "Action": [
                "ec2:CreateOdbNetworkPeering",
                "ec2:ModifyOdbNetworkPeering",
                "ec2:DeleteOdbNetworkPeering"
            ],
            "Resource": "*"
        },
        {
            "Sid": "AllowServiceLinkedRoleCreation",
            "Effect": "Allow",
            "Action": [
                "iam:CreateServiceLinkedRole"
            ],
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "iam:AWSServiceName": [
                        "odb.amazonaws.com",
                        "vpc-lattice.amazonaws.com"
                    ]
                }
            }
        },
        {
            "Sid": "AllowEc2VpcEndpointManagement",
            "Effect": "Allow",
            "Action": [
                "ec2:CreateVpcEndpoint",
                "ec2:DeleteVpcEndpoints",
                "ec2:DescribeVpcEndpoints",
                "ec2:DescribeVpcEndpointAssociations"
            ],
            "Resource": "*"
        },
        {
            "Sid": "AllowEc2PlacementGroupManagement",
            "Effect": "Allow",
            "Action": [
                "ec2:CreatePlacementGroup",
                "ec2:AttachResourcesToPlacementGroup",
                "ec2:DeletePlacementGroup",
                "ec2:DetachResourcesFromPlacementGroup"
            ],
            "Resource": "*"
        },
        {
            "Sid": "AllowEc2NetworkRouteManagement",
            "Effect": "Allow",
            "Action": [
                "ec2:CreateRoute",
                "ec2:DeleteRoute",
                "ec2:CreateTags"
            ],
            "Resource": "*"
        },
        {
            "Sid": "AllowVpcLatticeManagement",
            "Effect": "Allow",
            "Action": [
                "vpc-lattice:CreateServiceNetwork",
                "vpc-lattice:DeleteServiceNetwork",
                "vpc-lattice:GetServiceNetwork",
                "vpc-lattice:CreateServiceNetworkResourceAssociation",
                "vpc-lattice:DeleteServiceNetworkResourceAssociation",
                "vpc-lattice:GetServiceNetworkResourceAssociation",
                "vpc-lattice:CreateResourceGateway",
                "vpc-lattice:DeleteResourceGateway",
                "vpc-lattice:GetResourceGateway",
                "vpc-lattice:CreateServiceNetworkVpcEndpointAssociation"
            ],
            "Resource": "*"
        },
        {
            "Sid": "AllowResourceSharing",
            "Effect": "Allow",
            "Action": [
                "ram:CreateResourceShare",
                "ram:AssociateResourceShare",
                "ram:DisassociateResourceShare"
            ],
            "Resource": "*",
            "Condition": {
                "StringEqualsIfExists": {
                    "ram:RequestedResourceType": [
                        "odb:CloudExadataInfrastructure",
                        "odb:OdbNetwork"
                    ]
                }
            }
        },
        {
            "Sid": "AllowPassRoleForOdb",
            "Effect": "Allow",
            "Action": [
                "iam:PassRole"
            ],
            "Resource": "arn:aws:iam::123456789012:role/ExampleODBRole",
            "Condition": {
                "StringEquals": {
                    "iam:PassedToService": "odb.amazonaws.com"
                }
            }
        },
        {
            "Sid": "AllowKmsKeyAccess",
            "Effect": "Allow",
            "Action": [
                "kms:DescribeKey"
            ],
            "Resource": "arn:aws:kms:us-east-1:123456789012:key/1234abcd-12ab-34cd-56ef-1234567890ab"
        },
        {
            "Sid": "AllowSecretsManagerAccess",
            "Effect": "Allow",
            "Action": [
                "secretsmanager:DescribeSecret"
            ],
            "Resource": "arn:aws:secretsmanager:us-east-1:123456789012:secret:ExampleODBSecret-a1b2c3"
        },
        {
            "Sid": "AllowLicenseManagerReceivedGrants",
            "Effect": "Allow",
            "Action": [
                "license-manager:ListReceivedGrants"
            ],
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `odb:AcceptMarketplaceRegistration` | Grants permission to register the Amazon Web Services Marketplace token for your Amazon Web Services account to activate your Oracle Database@Amazon Web Services subscription | Write | not listed | not listed |
| `odb:AssociateIamRoleToResource` | Grants permission to associate an AWS Identity and Access Management (IAM) service role with a specified resource to enable AWS service integration | Write | cloud-autonomous-vm-cluster, cloud-vm-cluster | `aws:ResourceTag/${TagKey}` |
| `odb:AssociateVirtualMachinesToCloudVmCluster` | Grants permission to associate virtual machines to a specified VM cluster | Write | cloud-vm-cluster\* | `aws:ResourceTag/${TagKey}` |
| `odb:AssociateVirtualMachinesToExadbVmCluster` | Grants permission to associate virtual machines to a specified Exadb VM cluster | Write | exadb-vm-cluster\* | `aws:ResourceTag/${TagKey}` |
| `odb:CreateAutonomousDatabase` | Grants permission to create an Autonomous Database | Write | odb-network | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `odb:CreateAutonomousDatabaseBackup` | Grants permission to create a backup of the specified Autonomous Database | Write | autonomous-database\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `odb:CreateAutonomousDatabaseWallet` | Grants permission to create a wallet for the specified Autonomous Database | Write | autonomous-database\* | `aws:ResourceTag/${TagKey}` |
| `odb:CreateCloudAutonomousVmCluster` | Grants permission to create an Autonomous VM cluster in the specified Exadata infrastructure | Write | cloud-exadata-infrastructure\*, odb-network\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `odb:CreateCloudExadataInfrastructure` | Grants permission to create an Exadata infrastructure | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `odb:CreateCloudVmCluster` | Grants permission to create a VM cluster on the specified Exadata infrastructure | Write | cloud-exadata-infrastructure\*, exascale-db-storage-vault, odb-network\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `odb:CreateExadbVmCluster` | Grants permission to create an Exadb VM cluster in the specified Exascale DB storage vault | Write | exascale-db-storage-vault\*, odb-network\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `odb:CreateExascaleDbStorageVault` | Grants permission to create an Exascale DB storage vault | Write | cloud-exadata-infrastructure | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `odb:CreateOdbNetwork` | Grants permission to create an ODB network | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `odb:CreateOdbPeeringConnection` | Grants permission to create an ODB Peering Connection | Write | odb-network\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `odb:DeleteAutonomousDatabase` | Grants permission to delete the specified Autonomous Database | Write | autonomous-database\* | `aws:ResourceTag/${TagKey}` |
| `odb:DeleteAutonomousDatabaseBackup` | Grants permission to delete the specified Autonomous Database backup | Write | autonomous-database-backup\* | `aws:ResourceTag/${TagKey}` |
| `odb:DeleteCloudAutonomousVmCluster` | Grants permission to Deletes an Autonomous VM cluster | Write | cloud-autonomous-vm-cluster\* | `aws:ResourceTag/${TagKey}` |
| `odb:DeleteCloudExadataInfrastructure` | Grants permission to delete a specified Exadata infrastructure. Before you use this operation, make sure to delete all of the VM clusters that are hosted on this Exadata infrastructure | Write | cloud-exadata-infrastructure\* | `aws:ResourceTag/${TagKey}` |
| `odb:DeleteCloudVmCluster` | Grants permission to delete a specified VM cluster | Write | cloud-vm-cluster\* | `aws:ResourceTag/${TagKey}` |
| `odb:DeleteExadbVmCluster` | Grants permission to delete a specified Exadb VM cluster | Write | exadb-vm-cluster\* | `aws:ResourceTag/${TagKey}` |
| `odb:DeleteExascaleDbStorageVault` | Grants permission to delete a specified Exascale DB storage vault | Write | exascale-db-storage-vault\* | `aws:ResourceTag/${TagKey}` |
| `odb:DeleteOdbNetwork` | Grants permission to delete the specified ODB network | Write | odb-network\* | `aws:ResourceTag/${TagKey}` |
| `odb:DeleteOdbPeeringConnection` | Grants permission to delete the specified ODB Peering Connection. When you delete an ODB peering connection, the underlying VPC peering connection is also deleted | Write | odb-peering-connection\* | `aws:ResourceTag/${TagKey}` |
| `odb:DisassociateIamRoleFromResource` | Grants permission to disassociate an AWS Identity and Access Management (IAM) service role from a specified resource to disable AWS service integration | Write | cloud-autonomous-vm-cluster, cloud-vm-cluster | `aws:ResourceTag/${TagKey}` |
| `odb:DisassociateVirtualMachinesFromCloudVmCluster` | Grants permission to disassociate virtual machines from a specified VM cluster | Write | cloud-vm-cluster\* | `aws:ResourceTag/${TagKey}` |
| `odb:DisassociateVirtualMachinesFromExadbVmCluster` | Grants permission to disassociate virtual machines from a specified Exadb VM cluster | Write | exadb-vm-cluster\* | `aws:ResourceTag/${TagKey}` |
| `odb:FailoverAutonomousDatabase` | Grants permission to fail over the specified Autonomous Database to a standby peer database | Write | autonomous-database\* | `aws:ResourceTag/${TagKey}` |
| `odb:GetAutonomousDatabase` | Grants permission to get information about a specific Autonomous Database | Read | autonomous-database\* | `aws:ResourceTag/${TagKey}` |
| `odb:GetAutonomousDatabaseBackup` | Grants permission to get information about a specific Autonomous Database backup | Read | autonomous-database-backup\* | `aws:ResourceTag/${TagKey}` |
| `odb:GetAutonomousDatabaseWalletDetails` | Grants permission to get the wallet details for the specified Autonomous Database | Read | autonomous-database\* | `aws:ResourceTag/${TagKey}` |
| `odb:GetCloudAutonomousVmCluster` | Grants permission to get information about a specific Autonomous VM cluster | Read | cloud-autonomous-vm-cluster\* | `aws:ResourceTag/${TagKey}` |
| `odb:GetCloudExadataInfrastructure` | Grants permission to get information about the specified Exadata infrastructure | Read | cloud-exadata-infrastructure\* | `aws:ResourceTag/${TagKey}` |
| `odb:GetCloudExadataInfrastructureUnallocatedResources` | Grants permission to retrieve information about unallocated resources in a specified Cloud Exadata Infrastructure | Read | cloud-exadata-infrastructure\* | `aws:ResourceTag/${TagKey}` |
| `odb:GetCloudVmCluster` | Grants permission to get information about the specified VM cluster | Read | cloud-vm-cluster\* | `aws:ResourceTag/${TagKey}` |
| `odb:GetDbNode` | Grants permission to get information about the specified DB node | Read | cloud-vm-cluster\*, db-node\* | `aws:ResourceTag/${TagKey}` |
| `odb:GetDbServer` | Grants permission to get information about the specified database server | Read | cloud-exadata-infrastructure\* | `aws:ResourceTag/${TagKey}` |
| `odb:GetExadbVmCluster` | Grants permission to get information about a specified Exadb VM cluster | Read | exadb-vm-cluster\* | `aws:ResourceTag/${TagKey}` |
| `odb:GetExascaleDbStorageVault` | Grants permission to get information about a specified Exascale DB storage vault | Read | exascale-db-storage-vault\* | `aws:ResourceTag/${TagKey}` |
| `odb:GetOciOnboardingStatus` | Grants permission to get the tenancy activation link and onboarding status for your Amazon Web Services account | Read | not listed | not listed |
| `odb:GetOdbNetwork` | Grants permission to get information about the specified ODB network | Read | odb-network\* | `aws:ResourceTag/${TagKey}` |
| `odb:GetOdbPeeringConnection` | Grants permission to get information about the specified ODB Peering connection | Read | odb-peering-connection\* | `aws:ResourceTag/${TagKey}` |
| `odb:InitializeService` | Grants permission to initialize the ODB service for the first time in an account | Write | not listed | not listed |
| `odb:ListAutonomousDatabaseBackups` | Grants permission to list information about the backups of the specified Autonomous Database | List | autonomous-database\* | `aws:ResourceTag/${TagKey}` |
| `odb:ListAutonomousDatabaseCharacterSets` | Grants permission to list information about the character sets that are available for Autonomous Databases | List | not listed | not listed |
| `odb:ListAutonomousDatabaseClones` | Grants permission to list all clones of the specified Autonomous Database | List | autonomous-database\* | `aws:ResourceTag/${TagKey}` |
| `odb:ListAutonomousDatabasePeers` | Grants permission to list all peer databases of the specified Autonomous Database | List | autonomous-database\* | `aws:ResourceTag/${TagKey}` |
| `odb:ListAutonomousDatabaseRefreshableClones` | Grants permission to list the refreshable clones of the specified Autonomous Database | List | autonomous-database\* | `aws:ResourceTag/${TagKey}` |
| `odb:ListAutonomousDatabaseVersions` | Grants permission to list information about the Oracle Database software versions that are available for Autonomous Databases | List | not listed | not listed |
| `odb:ListAutonomousDatabases` | Grants permission to list information about the Autonomous Databases owned by your Amazon Web Services account | List | not listed | not listed |
| `odb:ListAutonomousVirtualMachines` | Grants permission to list all Autonomous VMs in an Autonomous VM cluster | List | cloud-autonomous-vm-cluster | `aws:ResourceTag/${TagKey}` |
| `odb:ListCloudAutonomousVmClusters` | Grants permission to list all Autonomous VM clusters in a specified Cloud Exadata infrastructure | List | cloud-exadata-infrastructure | `aws:ResourceTag/${TagKey}` |
| `odb:ListCloudExadataInfrastructures` | Grants permission to list information about the Exadata infrastructures owned by your Amazon Web Services account | List | not listed | not listed |
| `odb:ListCloudVmClusters` | Grants permission to list information about the VM clusters owned by your Amazon Web Services account or only the ones on the specified Exadata infrastructure | List | cloud-exadata-infrastructure | `aws:ResourceTag/${TagKey}` |
| `odb:ListDbNodes` | Grants permission to list information about the DB nodes for the specified VM cluster | List | cloud-vm-cluster\* | `aws:ResourceTag/${TagKey}` |
| `odb:ListDbServers` | Grants permission to list information about the database servers that belong to the specified Exadata infrastructure | List | cloud-exadata-infrastructure\* | `aws:ResourceTag/${TagKey}` |
| `odb:ListDbSystemShapes` | Grants permission to list information about the shapes that are available for an Exadata infrastructure | List | not listed | not listed |
| `odb:ListExadbVmClusters` | Grants permission to list information about the Exadb VM clusters owned by your Amazon Web Services account or only the ones in the specified Exascale DB storage vault | List | exascale-db-storage-vault | `aws:ResourceTag/${TagKey}` |
| `odb:ListExascaleDbStorageVaults` | Grants permission to list information about the Exascale DB storage vaults owned by your Amazon Web Services account | List | cloud-exadata-infrastructure | `aws:ResourceTag/${TagKey}` |
| `odb:ListFlexComponents` | Grants permission to list information about the flex components that are available for a DB system shape | List | not listed | not listed |
| `odb:ListGiMinorVersions` | Grants permission to list information about the minor versions of Oracle Grid Infrastructure (GI) software that are available for a VM cluster for the specified GI version and shape | List | not listed | not listed |
| `odb:ListGiVersions` | Grants permission to list information about Oracle Grid Infrastructure (GI) software versions that are available for a VM cluster for the specified shape | List | not listed | not listed |
| `odb:ListOdbNetworks` | Grants permission to list information about the ODB networks owned by your Amazon Web Services account | List | not listed | not listed |
| `odb:ListOdbPeeringConnections` | Grants permission to list all ODB peering connections or those associated with a specific ODB network | List | odb-network | `aws:ResourceTag/${TagKey}` |
| `odb:ListSystemVersions` | Grants permission to list information about the system versions that are available for a VM cluster for the specified giVersion and shape | List | not listed | not listed |
| `odb:ListTagsForResource` | Grants permission to list information about the tags applied to this resource | Read | autonomous-database, autonomous-database-backup, cloud-autonomous-vm-cluster, cloud-exadata-infrastructure, cloud-vm-cluster, db-node, exadb-vm-cluster, exascale-db-storage-vault, odb-network, odb-peering-connection | `aws:ResourceTag/${TagKey}` |
| `odb:RebootAutonomousDatabase` | Grants permission to reboot the specified Autonomous Database | Write | autonomous-database\* | `aws:ResourceTag/${TagKey}` |
| `odb:RebootDbNode` | Grants permission to reboot the specified DB node in a VM cluster | Write | cloud-vm-cluster\*, db-node\* | `aws:ResourceTag/${TagKey}` |
| `odb:RestoreAutonomousDatabase` | Grants permission to restore the specified Autonomous Database to a point in time | Write | autonomous-database\* | `aws:ResourceTag/${TagKey}` |
| `odb:ShrinkAutonomousDatabase` | Grants permission to shrink the storage of the specified Autonomous Database to reclaim unused space | Write | autonomous-database\* | `aws:ResourceTag/${TagKey}` |
| `odb:StartAutonomousDatabase` | Grants permission to start the specified Autonomous Database | Write | autonomous-database\* | `aws:ResourceTag/${TagKey}` |
| `odb:StartAutonomousDatabaseRefresh` | Grants permission to start a refresh of the specified refreshable clone Autonomous Database with data from its source database | Write | autonomous-database\* | `aws:ResourceTag/${TagKey}` |
| `odb:StartDbNode` | Grants permission to start the specified DB node in a VM cluster | Write | cloud-vm-cluster\*, db-node\* | `aws:ResourceTag/${TagKey}` |
| `odb:StopAutonomousDatabase` | Grants permission to stop the specified Autonomous Database | Write | autonomous-database\* | `aws:ResourceTag/${TagKey}` |
| `odb:StopDbNode` | Grants permission to stop the specified DB node in a VM cluster | Write | cloud-vm-cluster\*, db-node\* | `aws:ResourceTag/${TagKey}` |
| `odb:SwitchoverAutonomousDatabase` | Grants permission to switch over the specified Autonomous Database to a standby peer database | Write | autonomous-database\* | `aws:ResourceTag/${TagKey}` |
| `odb:TagResource` | Grants permission to apply tags to the specified resource | Tagging, Write | autonomous-database, autonomous-database-backup, cloud-autonomous-vm-cluster, cloud-exadata-infrastructure, cloud-vm-cluster, db-node, exadb-vm-cluster, exascale-db-storage-vault, odb-network, odb-peering-connection | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `odb:UntagResource` | Grants permission to remove tags from the specified resource | Tagging, Write | autonomous-database, autonomous-database-backup, cloud-autonomous-vm-cluster, cloud-exadata-infrastructure, cloud-vm-cluster, db-node, exadb-vm-cluster, exascale-db-storage-vault, odb-network, odb-peering-connection | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `odb:UpdateAutonomousDatabase` | Grants permission to update the properties of an Autonomous Database | Write | autonomous-database\* | `aws:ResourceTag/${TagKey}` |
| `odb:UpdateAutonomousDatabaseBackup` | Grants permission to update the properties of an Autonomous Database backup | Write | autonomous-database-backup\* | `aws:ResourceTag/${TagKey}` |
| `odb:UpdateCloudAutonomousVmCluster` | Grants permission to update properties of a specified Autonomous VM cluster | Write | cloud-autonomous-vm-cluster\* | `aws:ResourceTag/${TagKey}` |
| `odb:UpdateCloudExadataInfrastructure` | Grants permission to update the properties of an Exadata infrastructure resource | Write | cloud-exadata-infrastructure\* | `aws:ResourceTag/${TagKey}` |
| `odb:UpdateCloudExadataInfrastructureStorageCapacity` | Grants permission to update the storage capacity of an Exadata infrastructure resource | Write | cloud-exadata-infrastructure\* | `aws:ResourceTag/${TagKey}` |
| `odb:UpdateCloudVmCluster` | Grants permission to update properties of a specified VM cluster | Write | cloud-vm-cluster\* | `aws:ResourceTag/${TagKey}` |
| `odb:UpdateExadbVmCluster` | Grants permission to update properties of a specified Exadb VM cluster | Write | exadb-vm-cluster\* | `aws:ResourceTag/${TagKey}` |
| `odb:UpdateExascaleCloudExadataInfrastructure` | Grants permission to configure Exascale storage on an Exadata infrastructure resource | Write | cloud-exadata-infrastructure\* | `aws:ResourceTag/${TagKey}` |
| `odb:UpdateExascaleDbStorageVault` | Grants permission to update properties of a specified Exascale DB storage vault | Write | exascale-db-storage-vault\* | `aws:ResourceTag/${TagKey}` |
| `odb:UpdateOdbNetwork` | Grants permission to update properties of a specified ODB network | Write | odb-network\* | `aws:ResourceTag/${TagKey}` |
| `odb:UpdateOdbPeeringConnection` | Grants permission to update properties of a specified ODB Peering Connection | Write | odb-peering-connection\* | `aws:ResourceTag/${TagKey}` |
| `odb:CreateDbNode` | Grants permission to create a DB Node | Write | db-node\* | `aws:ResourceTag/${TagKey}` |
| `odb:CreateGrantShare` | Grants permission to create an ODB Grant Share | Write | not listed | not listed |
| `odb:CreateOutboundIntegration` | Grants permission to create an Outbound Integration | Write | cloud-autonomous-vm-cluster\*, cloud-vm-cluster\* | `aws:ResourceTag/${TagKey}` |
| `odb:DeleteDbNode` | Grants permission to delete a DB Node | Write | db-node\* | `aws:ResourceTag/${TagKey}` |
| `odb:DeleteGrantShare` | Grants permission to delete an ODB Grant Share | Write | not listed | not listed |
| `odb:DeleteResourcePolicy` | Grants permission to delete a resource policy | Write | cloud-exadata-infrastructure\*, exascale-db-storage-vault\*, odb-network\* | `aws:ResourceTag/${TagKey}` |
| `odb:GetResourcePolicy` | Grants permission to get a resource policy | Read | cloud-exadata-infrastructure\*, exascale-db-storage-vault\*, odb-network\* | `aws:ResourceTag/${TagKey}` |
| `odb:PutResourcePolicy` | Grants permission to update a resource policy | Write | cloud-exadata-infrastructure\*, exascale-db-storage-vault\*, odb-network\* | `aws:ResourceTag/${TagKey}` |
| `odb:UpdateGrantShare` | Grants permission to update an ODB Grant Share | Write | not listed | not listed |
| `odb:UpdateOutboundIntegration` | Grants permission to update an Outbound Integration | Write | cloud-autonomous-vm-cluster\*, cloud-vm-cluster\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `autonomous-database` | `arn:${Partition}:odb:${Region}:${Account}:autonomous-database/${AutonomousDatabaseId}` | `aws:ResourceTag/${TagKey}` |
| `autonomous-database-backup` | `arn:${Partition}:odb:${Region}:${Account}:autonomous-database-backup/${AutonomousDatabaseBackupId}` | `aws:ResourceTag/${TagKey}` |
| `cloud-autonomous-vm-cluster` | `arn:${Partition}:odb:${Region}:${Account}:cloud-autonomous-vm-cluster/${CloudAutonomousVmClusterId}` | `aws:ResourceTag/${TagKey}` |
| `cloud-exadata-infrastructure` | `arn:${Partition}:odb:${Region}:${Account}:cloud-exadata-infrastructure/${CloudExadataInfrastructureId}` | `aws:ResourceTag/${TagKey}` |
| `cloud-vm-cluster` | `arn:${Partition}:odb:${Region}:${Account}:cloud-vm-cluster/${CloudVmClusterId}` | `aws:ResourceTag/${TagKey}` |
| `db-node` | `arn:${Partition}:odb:${Region}:${Account}:db-node/${DbNodeId}` | `aws:ResourceTag/${TagKey}` |
| `exadb-vm-cluster` | `arn:${Partition}:odb:${Region}:${Account}:exadb-vm-cluster/${ExadbVmClusterId}` | `aws:ResourceTag/${TagKey}` |
| `exascale-db-storage-vault` | `arn:${Partition}:odb:${Region}:${Account}:exascale-db-storage-vault/${ExascaleDbStorageVaultId}` | `aws:ResourceTag/${TagKey}` |
| `odb-network` | `arn:${Partition}:odb:${Region}:${Account}:odb-network/${OdbNetworkId}` | `aws:ResourceTag/${TagKey}` |
| `odb-peering-connection` | `arn:${Partition}:odb:${Region}:${Account}:odb-peering-connection/${OdbPeeringConnectionId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag key and value pair that is allowed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key and value pair of a resource | String |
| `aws:TagKeys` | Filters access by a list of tag keys that are allowed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptMarketplaceRegistration` | not listed | `odb:AcceptMarketplaceRegistration` |
| `AssociateIamRoleToResource` | not listed | `odb:AssociateIamRoleToResource`, `iam:PassRole` |
| `AssociateVirtualMachinesToCloudVmCluster` | not listed | `odb:AssociateVirtualMachinesToCloudVmCluster`, `odb:CreateDbNode` |
| `CreateAutonomousDatabase` | not listed | `odb:CreateAutonomousDatabase`, `odb:TagResource` |
| `CreateAutonomousDatabaseBackup` | not listed | `odb:CreateAutonomousDatabaseBackup`, `odb:TagResource` |
| `CreateAutonomousDatabaseWallet` | not listed | `odb:CreateAutonomousDatabaseWallet`, `iam:PassRole` |
| `CreateCloudAutonomousVmCluster` | not listed | `odb:CreateCloudAutonomousVmCluster`, `odb:TagResource` |
| `CreateCloudExadataInfrastructure` | not listed | `odb:CreateCloudExadataInfrastructure`, `odb:TagResource` |
| `CreateCloudVmCluster` | not listed | `odb:CreateCloudVmCluster`, `odb:CreateDbNode`, `odb:TagResource` |
| `CreateExadbVmCluster` | not listed | `odb:CreateDbNode`, `odb:CreateExadbVmCluster`, `odb:TagResource` |
| `CreateExascaleDbStorageVault` | not listed | `odb:CreateExascaleDbStorageVault`, `odb:TagResource` |
| `CreateOdbNetwork` | not listed | `odb:CreateOdbNetwork`, `odb:TagResource` |
| `CreateOdbPeeringConnection` | not listed | `odb:CreateOdbPeeringConnection`, `odb:TagResource` |
| `DeleteAutonomousDatabase` | not listed | `odb:DeleteAutonomousDatabase` |
| `DeleteAutonomousDatabaseBackup` | not listed | `odb:DeleteAutonomousDatabaseBackup` |
| `DeleteCloudAutonomousVmCluster` | not listed | `odb:DeleteCloudAutonomousVmCluster` |
| `DeleteCloudExadataInfrastructure` | not listed | `odb:DeleteCloudExadataInfrastructure` |
| `DeleteCloudVmCluster` | not listed | `odb:DeleteCloudVmCluster`, `odb:DeleteDbNode` |
| `DeleteExadbVmCluster` | not listed | `odb:DeleteDbNode`, `odb:DeleteExadbVmCluster` |
| `DeleteExascaleDbStorageVault` | not listed | `odb:DeleteExascaleDbStorageVault` |
| `DeleteOdbNetwork` | not listed | `odb:DeleteOdbNetwork` |
| `DeleteOdbPeeringConnection` | not listed | `odb:DeleteOdbPeeringConnection` |
| `DisassociateIamRoleFromResource` | not listed | `odb:DisassociateIamRoleFromResource` |
| `FailoverAutonomousDatabase` | not listed | `odb:FailoverAutonomousDatabase` |
| `GetAutonomousDatabase` | not listed | `odb:GetAutonomousDatabase` |
| `GetAutonomousDatabaseBackup` | not listed | `odb:GetAutonomousDatabaseBackup` |
| `GetAutonomousDatabaseWalletDetails` | not listed | `odb:GetAutonomousDatabaseWalletDetails` |
| `GetCloudAutonomousVmCluster` | not listed | `odb:GetCloudAutonomousVmCluster` |
| `GetCloudExadataInfrastructure` | not listed | `odb:GetCloudExadataInfrastructure` |
| `GetCloudExadataInfrastructureUnallocatedResources` | not listed | `odb:GetCloudExadataInfrastructureUnallocatedResources` |
| `GetCloudVmCluster` | not listed | `odb:GetCloudVmCluster` |
| `GetDbNode` | not listed | `odb:GetDbNode` |
| `GetDbServer` | not listed | `odb:GetDbServer` |
| `GetExadbVmCluster` | not listed | `odb:GetExadbVmCluster` |
| `GetExascaleDbStorageVault` | not listed | `odb:GetExascaleDbStorageVault` |
| `GetOciOnboardingStatus` | not listed | `odb:GetOciOnboardingStatus` |
| `GetOdbNetwork` | not listed | `odb:GetOdbNetwork` |
| `GetOdbPeeringConnection` | not listed | `odb:GetOdbPeeringConnection` |
| `InitializeService` | not listed | `odb:InitializeService` |
| `ListAutonomousDatabaseBackups` | not listed | `odb:ListAutonomousDatabaseBackups` |
| `ListAutonomousDatabaseCharacterSets` | not listed | `odb:ListAutonomousDatabaseCharacterSets` |
| `ListAutonomousDatabaseClones` | not listed | `odb:ListAutonomousDatabaseClones` |
| `ListAutonomousDatabasePeers` | not listed | `odb:ListAutonomousDatabasePeers` |
| `ListAutonomousDatabaseRefreshableClones` | not listed | `odb:ListAutonomousDatabaseRefreshableClones` |
| `ListAutonomousDatabaseVersions` | not listed | `odb:ListAutonomousDatabaseVersions` |
| `ListAutonomousDatabases` | not listed | `odb:ListAutonomousDatabases` |
| `ListAutonomousVirtualMachines` | not listed | `odb:ListAutonomousVirtualMachines` |
| `ListCloudAutonomousVmClusters` | not listed | `odb:ListCloudAutonomousVmClusters` |
| `ListCloudExadataInfrastructures` | not listed | `odb:ListCloudExadataInfrastructures` |
| `ListCloudVmClusters` | not listed | `odb:ListCloudVmClusters` |
| `ListDbNodes` | not listed | `odb:ListDbNodes` |
| `ListDbServers` | not listed | `odb:ListDbServers` |
| `ListDbSystemShapes` | not listed | `odb:ListDbSystemShapes` |
| `ListExadbVmClusters` | not listed | `odb:ListExadbVmClusters` |
| `ListExascaleDbStorageVaults` | not listed | `odb:ListExascaleDbStorageVaults` |
| `ListFlexComponents` | not listed | `odb:ListFlexComponents` |
| `ListGiMinorVersions` | not listed | `odb:ListGiMinorVersions` |
| `ListGiVersions` | not listed | `odb:ListGiVersions` |
| `ListOdbNetworks` | not listed | `odb:ListOdbNetworks` |
| `ListOdbPeeringConnections` | not listed | `odb:ListOdbPeeringConnections` |
| `ListSystemVersions` | not listed | `odb:ListSystemVersions` |
| `ListTagsForResource` | not listed | `odb:ListTagsForResource` |
| `RebootAutonomousDatabase` | not listed | `odb:RebootAutonomousDatabase` |
| `RebootDbNode` | not listed | `odb:RebootDbNode` |
| `RestoreAutonomousDatabase` | not listed | `odb:RestoreAutonomousDatabase` |
| `ShrinkAutonomousDatabase` | not listed | `odb:ShrinkAutonomousDatabase` |
| `StartAutonomousDatabase` | not listed | `odb:StartAutonomousDatabase` |
| `StartAutonomousDatabaseRefresh` | not listed | `odb:StartAutonomousDatabaseRefresh` |
| `StartDbNode` | not listed | `odb:StartDbNode` |
| `StopAutonomousDatabase` | not listed | `odb:StopAutonomousDatabase` |
| `StopDbNode` | not listed | `odb:StopDbNode` |
| `SwitchoverAutonomousDatabase` | not listed | `odb:SwitchoverAutonomousDatabase` |
| `TagResource` | not listed | `odb:TagResource` |
| `UntagResource` | not listed | `odb:UntagResource` |
| `UpdateAutonomousDatabase` | not listed | `odb:UpdateAutonomousDatabase` |
| `UpdateAutonomousDatabaseBackup` | not listed | `odb:UpdateAutonomousDatabaseBackup` |
| `UpdateCloudAutonomousVmCluster` | not listed | `odb:UpdateCloudAutonomousVmCluster` |
| `UpdateCloudExadataInfrastructure` | not listed | `odb:UpdateCloudExadataInfrastructure` |
| `UpdateCloudExadataInfrastructureStorageCapacity` | not listed | `odb:UpdateCloudExadataInfrastructureStorageCapacity` |
| `UpdateCloudVmCluster` | not listed | `odb:UpdateCloudVmCluster` |
| `UpdateExadbVmCluster` | not listed | `odb:UpdateExadbVmCluster` |
| `UpdateExascaleCloudExadataInfrastructure` | not listed | `odb:UpdateExascaleCloudExadataInfrastructure` |
| `UpdateExascaleDbStorageVault` | not listed | `odb:UpdateExascaleDbStorageVault` |
| `UpdateOdbNetwork` | not listed | `odb:UpdateOdbNetwork` |
| `UpdateOdbPeeringConnection` | not listed | `odb:UpdateOdbPeeringConnection` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_odb.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/odb/latest/UserGuide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/odb/latest/UserGuide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 85 entries for this prefix (the rows of "API operations and the actions they authorize"). For 3 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
