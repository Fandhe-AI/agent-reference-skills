---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_redshift.html
---

# Amazon Redshift IAM actions, resources and condition keys (`redshift`)

## Signature / Usage

Use `redshift:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `redshift` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/redshift/latest/mgmt/redshift-iam-authentication-access-control.html (lines 270-283 of its Markdown twin https://docs.aws.amazon.com/redshift/latest/mgmt/redshift-iam-authentication-access-control.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": {
        "Sid":"AllowModifyTestCluster",
        "Effect": "Allow",
        "Action": "redshift:ModifyCluster",
        "Resource": "arn:aws:redshift:us-west-2:123456789012:cluster:*",
        "Condition": {
            "StringEquals": {
                "aws:ResourceTag/environment": "test"
            }
        }
    }
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `redshift:AcceptReservedNodeExchange` | Grants permission to exchange a DC1 reserved node for a DC2 reserved node with no changes to the configuration | Write | not listed | not listed |
| `redshift:AddPartner` | Grants permission to add a partner integration to a cluster | Write | not listed | not listed |
| `redshift:AssociateDataShareConsumer` | Grants permission to associate a consumer to a datashare | Write | datashare\* | `aws:ResourceTag/${TagKey}`, `redshift:AllowWrites`, `redshift:ConsumerArn` |
| `redshift:AuthorizeClusterSecurityGroupIngress` | Grants permission to add an inbound (ingress) rule to an Amazon Redshift security group | Write | securitygroup\*, securitygroupingress-ec2securitygroup\* | `aws:ResourceTag/${TagKey}` |
| `redshift:AuthorizeDataShare` | Grants permission to authorize the specified datashare consumer to consume a datashare | Permissions management, Write | datashare\* | `aws:ResourceTag/${TagKey}`, `redshift:AllowWrites`, `redshift:ConsumerIdentifier` |
| `redshift:AuthorizeEndpointAccess` | Grants permission to authorize endpoint related activities for redshift-managed vpc endpoint | Permissions management, Write | cluster | `aws:ResourceTag/${TagKey}` |
| `redshift:AuthorizeSnapshotAccess` | Grants permission to the specified AWS account to restore a snapshot | Permissions management, Write | cluster, snapshot\* | `aws:ResourceTag/${TagKey}` |
| `redshift:BatchDeleteClusterSnapshots` | Grants permission to delete snapshots in a batch of size upto 100 | Write | snapshot\* | `aws:ResourceTag/${TagKey}` |
| `redshift:BatchModifyClusterSnapshots` | Grants permission to modify settings for a list of snapshots | Write | snapshot\* | `aws:ResourceTag/${TagKey}` |
| `redshift:CancelResize` | Grants permission to cancel a resize operation | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:CopyClusterSnapshot` | Grants permission to copy a cluster snapshot | Write | cluster, snapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `redshift:CreateAuthenticationProfile` | Grants permission to create an Amazon Redshift authentication profile | Write | not listed | not listed |
| `redshift:CreateCluster` | Grants permission to create a cluster | Write | cluster\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `redshift:CreateClusterParameterGroup` | Grants permission to create an Amazon Redshift parameter group | Write | parametergroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `redshift:CreateClusterSecurityGroup` | Grants permission to create an Amazon Redshift security group | Write | securitygroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `redshift:CreateClusterSnapshot` | Grants permission to create a manual snapshot of the specified cluster | Write | cluster, snapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `redshift:CreateClusterSubnetGroup` | Grants permission to create an Amazon Redshift subnet group | Write | subnetgroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `redshift:CreateClusterUser` | Grants permission to automatically create the specified Amazon Redshift user if it does not exist | Permissions management, Write | dbuser\* | `redshift:DbUser` |
| `redshift:CreateCustomDomainAssociation` | Grants permission to create a custom domain name for a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:CreateEndpointAccess` | Grants permission to create a redshift-managed vpc endpoint | Write | cluster | `aws:ResourceTag/${TagKey}` |
| `redshift:CreateEventSubscription` | Grants permission to create an Amazon Redshift event notification subscription | Write | eventsubscription\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `redshift:CreateHsmClientCertificate` | Grants permission to create an HSM client certificate that a cluster uses to connect to an HSM | Write | hsmclientcertificate\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `redshift:CreateHsmConfiguration` | Grants permission to create an HSM configuration that contains information required by a cluster to store and use database encryption keys in a hardware security module (HSM) | Write | hsmconfiguration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `redshift:CreateIntegration` | Grants permission to create an Amazon Redshift zero-ETL integration | Write | integration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `redshift:IntegrationSourceArn`, `redshift:IntegrationTargetArn` |
| `redshift:CreateRedshiftIdcApplication` | Grants permission to create a redshift idc application | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `redshift:CreateScheduledAction` | Grants permission to create an Amazon Redshift scheduled action | Write | not listed | not listed |
| `redshift:CreateSnapshotCopyGrant` | Grants permission to create a snapshot copy grant and encrypt copied snapshots in a destination AWS Region | Permissions management, Write | snapshotcopygrant\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `redshift:CreateSnapshotSchedule` | Grants permission to create a snapshot schedule | Write | snapshotschedule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `redshift:CreateTags` | Grants permission to add one or more tags to a specified resource | Tagging, Write | cluster, eventsubscription, hsmclientcertificate, hsmconfiguration, integration, parametergroup, qev2idcapplication, redshiftidcapplication, securitygroup, securitygroupingress-cidr, securitygroupingress-ec2securitygroup, snapshot, snapshotcopygrant, snapshotschedule, subnetgroup, usagelimit | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `redshift:CreateUsageLimit` | Grants permission to create a usage limit | Write | cluster, usagelimit\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `redshift:DeauthorizeDataShare` | Grants permission to remove permission from the specified datashare consumer to consume a datashare | Permissions management, Write | datashare\* | `aws:ResourceTag/${TagKey}`, `redshift:ConsumerIdentifier` |
| `redshift:DeleteAuthenticationProfile` | Grants permission to delete an Amazon Redshift authentication profile | Write | not listed | not listed |
| `redshift:DeleteCluster` | Grants permission to delete a previously provisioned cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:DeleteClusterParameterGroup` | Grants permission to delete an Amazon Redshift parameter group | Write | parametergroup\* | `aws:ResourceTag/${TagKey}` |
| `redshift:DeleteClusterSecurityGroup` | Grants permission to delete an Amazon Redshift security group | Write | securitygroup\* | `aws:ResourceTag/${TagKey}` |
| `redshift:DeleteClusterSnapshot` | Grants permission to delete a manual snapshot | Write | cluster, snapshot\* | `aws:ResourceTag/${TagKey}` |
| `redshift:DeleteClusterSubnetGroup` | Grants permission to delete a cluster subnet group | Write | subnetgroup\* | `aws:ResourceTag/${TagKey}` |
| `redshift:DeleteCustomDomainAssociation` | Grants permission to delete a custom domain name for a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:DeleteEndpointAccess` | Grants permission to delete a redshift-managed vpc endpoint | Write | not listed | not listed |
| `redshift:DeleteEventSubscription` | Grants permission to delete an Amazon Redshift event notification subscription | Write | eventsubscription\* | `aws:ResourceTag/${TagKey}` |
| `redshift:DeleteHsmClientCertificate` | Grants permission to delete an HSM client certificate | Write | hsmclientcertificate\* | `aws:ResourceTag/${TagKey}` |
| `redshift:DeleteHsmConfiguration` | Grants permission to delete an Amazon Redshift HSM configuration | Write | hsmconfiguration\* | `aws:ResourceTag/${TagKey}` |
| `redshift:DeleteIntegration` | Grants permission to delete an Amazon Redshift zero-ETL integration | Write | integration\* | `aws:ResourceTag/${TagKey}` |
| `redshift:DeletePartner` | Grants permission to delete a partner integration from a cluster | Write | cluster | `aws:ResourceTag/${TagKey}` |
| `redshift:DeleteRedshiftIdcApplication` | Grants permission to delete a redshift idc application | Write | redshiftidcapplication\* | `aws:ResourceTag/${TagKey}` |
| `redshift:DeleteResourcePolicy` | Grants permission to delete the resource policy for a specified resource | Permissions management, Write | namespace\* | not listed |
| `redshift:DeleteScheduledAction` | Grants permission to delete an Amazon Redshift scheduled action | Write | not listed | not listed |
| `redshift:DeleteSnapshotCopyGrant` | Grants permission to delete a snapshot copy grant | Write | snapshotcopygrant\* | `aws:ResourceTag/${TagKey}` |
| `redshift:DeleteSnapshotSchedule` | Grants permission to delete a snapshot schedule | Write | snapshotschedule\* | `aws:ResourceTag/${TagKey}` |
| `redshift:DeleteTags` | Grants permission to delete a tag or tags from a resource | Tagging, Write | cluster, eventsubscription, hsmclientcertificate, hsmconfiguration, integration, parametergroup, qev2idcapplication, redshiftidcapplication, securitygroup, securitygroupingress-cidr, securitygroupingress-ec2securitygroup, snapshot, snapshotcopygrant, snapshotschedule, subnetgroup, usagelimit | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `redshift:DeleteUsageLimit` | Grants permission to delete a usage limit | Write | usagelimit\* | `aws:ResourceTag/${TagKey}` |
| `redshift:DeregisterNamespace` | Grants permission to deregister the specified namespace from a consumer | Write | not listed | not listed |
| `redshift:DescribeAccountAttributes` | Grants permission to describe attributes attached to the specified AWS account | Read | not listed | not listed |
| `redshift:DescribeAuthenticationProfiles` | Grants permission to describe created Amazon Redshift authentication profiles | Read | not listed | not listed |
| `redshift:DescribeClusterDbRevisions` | Grants permission to describe database revisions for a cluster | List | not listed | not listed |
| `redshift:DescribeClusterParameterGroups` | Grants permission to describe Amazon Redshift parameter groups, including parameter groups you created and the default parameter group | Read | not listed | not listed |
| `redshift:DescribeClusterParameters` | Grants permission to describe parameters contained within an Amazon Redshift parameter group | Read | parametergroup\* | `aws:ResourceTag/${TagKey}` |
| `redshift:DescribeClusterSecurityGroups` | Grants permission to describe Amazon Redshift security groups | Read | not listed | not listed |
| `redshift:DescribeClusterSnapshots` | Grants permission to describe one or more snapshot objects, which contain metadata about your cluster snapshots | Read | cluster | `aws:ResourceTag/${TagKey}` |
| `redshift:DescribeClusterSubnetGroups` | Grants permission to describe one or more cluster subnet group objects, which contain metadata about your cluster subnet groups | Read | not listed | not listed |
| `redshift:DescribeClusterTracks` | Grants permission to describe available maintenance tracks | List | not listed | not listed |
| `redshift:DescribeClusterVersions` | Grants permission to describe available Amazon Redshift cluster versions | Read | not listed | not listed |
| `redshift:DescribeClusters` | Grants permission to describe properties of provisioned clusters | List | cluster | `aws:ResourceTag/${TagKey}` |
| `redshift:DescribeCustomDomainAssociations` | Grants permission to describe custom domain names for a cluster | List | not listed | not listed |
| `redshift:DescribeDataShares` | Grants permission to describe datashares created and consumed by your clusters | Read | not listed | not listed |
| `redshift:DescribeDataSharesForConsumer` | Grants permission to describe only datashares consumed by your clusters | Read | not listed | not listed |
| `redshift:DescribeDataSharesForProducer` | Grants permission to describe only datashares created by your clusters | Read | not listed | not listed |
| `redshift:DescribeDefaultClusterParameters` | Grants permission to describe parameter settings for a parameter group family | Read | not listed | not listed |
| `redshift:DescribeEndpointAccess` | Grants permission to describe redshift-managed vpc endpoints | Read | cluster | `aws:ResourceTag/${TagKey}` |
| `redshift:DescribeEndpointAuthorization` | Grants permission to authorize describe activity for redshift-managed vpc endpoint | List | cluster | `aws:ResourceTag/${TagKey}` |
| `redshift:DescribeEventCategories` | Grants permission to describe event categories for all event source types, or for a specified source type | Read | not listed | not listed |
| `redshift:DescribeEventSubscriptions` | Grants permission to describe Amazon Redshift event notification subscriptions for the specified AWS account | Read | not listed | not listed |
| `redshift:DescribeEvents` | Grants permission to describe events related to clusters, security groups, snapshots, and parameter groups for the past 14 days | List | not listed | not listed |
| `redshift:DescribeHsmClientCertificates` | Grants permission to describe HSM client certificates | Read | not listed | not listed |
| `redshift:DescribeHsmConfigurations` | Grants permission to describe Amazon Redshift HSM configurations | Read | not listed | not listed |
| `redshift:DescribeInboundIntegrations` | Grants permission to list the inbound integrations | List | not listed | `redshift:InboundIntegrationArn` |
| `redshift:DescribeIntegrations` | Grants permission to describe an Amazon Redshift zero-ETL integration | List | integration\* | `aws:ResourceTag/${TagKey}` |
| `redshift:DescribeLoggingStatus` | Grants permission to describe whether information, such as queries and connection attempts, is being logged for a cluster | Read | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:DescribeNodeConfigurationOptions` | Grants permission to describe properties of possible node configurations such as node type, number of nodes, and disk usage for the specified action type | List | cluster | `aws:ResourceTag/${TagKey}` |
| `redshift:DescribeOrderableClusterOptions` | Grants permission to describe orderable cluster options | Read | not listed | not listed |
| `redshift:DescribePartners` | Grants permission to retrieve information about the partner integrations defined for a cluster | Read | cluster | `aws:ResourceTag/${TagKey}` |
| `redshift:DescribeRedshiftIdcApplications` | Grants permission to describe redshift idc applications | List | not listed | not listed |
| `redshift:DescribeReservedNodeExchangeStatus` | Grants permission to describe exchange status details and associated metadata for a reserved-node exchange. Statuses include such values as in progress and requested | Read | not listed | not listed |
| `redshift:DescribeReservedNodeOfferings` | Grants permission to describe available reserved node offerings by Amazon Redshift | Read | not listed | not listed |
| `redshift:DescribeReservedNodes` | Grants permission to describe the reserved nodes | Read | not listed | not listed |
| `redshift:DescribeResize` | Grants permission to describe the last resize operation for a cluster | Read | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:DescribeScheduledActions` | Grants permission to describe created Amazon Redshift scheduled actions | Read | not listed | not listed |
| `redshift:DescribeSnapshotCopyGrants` | Grants permission to describe snapshot copy grants owned by the specified AWS account in the destination AWS Region | Read | not listed | not listed |
| `redshift:DescribeSnapshotSchedules` | Grants permission to describe snapshot schedules | Read | cluster, snapshotschedule\* | `aws:ResourceTag/${TagKey}` |
| `redshift:DescribeStorage` | Grants permission to describe account level backups storage size and provisional storage | Read | not listed | not listed |
| `redshift:DescribeTableRestoreStatus` | Grants permission to describe status of one or more table restore requests made using the RestoreTableFromClusterSnapshot API action | Read | cluster | `aws:ResourceTag/${TagKey}` |
| `redshift:DescribeTags` | Grants permission to describe tags | Read | cluster, eventsubscription, hsmclientcertificate, hsmconfiguration, integration, parametergroup, qev2idcapplication, redshiftidcapplication, securitygroup, securitygroupingress-cidr, securitygroupingress-ec2securitygroup, snapshot, snapshotcopygrant, snapshotschedule, subnetgroup, usagelimit | `aws:ResourceTag/${TagKey}` |
| `redshift:DescribeUsageLimits` | Grants permission to describe usage limits | Read | cluster, usagelimit\* | `aws:ResourceTag/${TagKey}` |
| `redshift:DisableLogging` | Grants permission to disable logging information, such as queries and connection attempts, for a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:DisableSnapshotCopy` | Grants permission to disable the automatic copy of snapshots for a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:DisassociateDataShareConsumer` | Grants permission to disassociate a consumer from a datashare | Write | datashare\* | `aws:ResourceTag/${TagKey}`, `redshift:ConsumerArn` |
| `redshift:EnableLogging` | Grants permission to enable logging information, such as queries and connection attempts, for a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:EnableSnapshotCopy` | Grants permission to enable the automatic copy of snapshots for a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:FailoverPrimaryCompute` | Grants permission to failover the primary compute of an Multi-AZ cluster to another AZ | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:GetClusterCredentials` | Grants permission to get temporary credentials to access an Amazon Redshift database by the specified AWS account | Write | dbname, dbuser\* | `redshift:DbName`, `redshift:DbUser`, `redshift:DurationSeconds` |
| `redshift:GetClusterCredentialsWithIAM` | Grants permission to get enhanced temporary credentials to access an Amazon Redshift database by the specified AWS account | Write | dbname | `redshift:DbName`, `redshift:DurationSeconds` |
| `redshift:GetIdentityCenterAuthToken` | Grants permission to get an authorized token for Identity Center users to access Redshift clusters | Read | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:GetReservedNodeExchangeConfigurationOptions` | Grants permission to get the configuration options for the reserved-node exchange | Read | cluster | `aws:ResourceTag/${TagKey}` |
| `redshift:GetReservedNodeExchangeOfferings` | Grants permission to get an array of DC2 ReservedNodeOfferings that matches the payment type, term, and usage price of the given DC1 reserved node | Read | not listed | not listed |
| `redshift:GetResourcePolicy` | Grants permission to get the resource policy for a specified resource | Read | namespace\* | not listed |
| `redshift:JoinGroup` | Grants permission to join the specified Amazon Redshift group | Permissions management, Write | dbgroup\* | not listed |
| `redshift:ListRecommendations` | Grants permission to list Advisor recommendations | List | cluster | `aws:ResourceTag/${TagKey}` |
| `redshift:ModifyAccountAttributes` | Grants permission to modify the account-level settings for Amazon Redshift and Amazon Redshift Serverless in the current AWS Region | Permissions management, Write | not listed | not listed |
| `redshift:ModifyAquaConfiguration` | Grants permission to modify the AQUA configuration of a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:ModifyAuthenticationProfile` | Grants permission to modify an existing Amazon Redshift authentication profile | Write | not listed | not listed |
| `redshift:ModifyCluster` | Grants permission to modify the settings of a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:ModifyClusterDbRevision` | Grants permission to modify the database revision of a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:ModifyClusterIamRoles` | Grants permission to modify the list of AWS Identity and Access Management (IAM) roles that can be used by a cluster to access other AWS services | Permissions management, Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:ModifyClusterMaintenance` | Grants permission to modify the maintenance settings of a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:ModifyClusterParameterGroup` | Grants permission to modify the parameters of a parameter group | Write | parametergroup\* | `aws:ResourceTag/${TagKey}` |
| `redshift:ModifyClusterSnapshot` | Grants permission to modify the settings of a snapshot | Write | snapshot\* | `aws:ResourceTag/${TagKey}` |
| `redshift:ModifyClusterSnapshotSchedule` | Grants permission to modify a snapshot schedule for a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:ModifyClusterSubnetGroup` | Grants permission to modify a cluster subnet group to include the specified list of VPC subnets | Write | subnetgroup\* | `aws:ResourceTag/${TagKey}` |
| `redshift:ModifyCustomDomainAssociation` | Grants permission to modify a custom domain name for a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:ModifyEndpointAccess` | Grants permission to modify a redshift-managed vpc endpoint | Write | not listed | not listed |
| `redshift:ModifyEventSubscription` | Grants permission to modify an existing Amazon Redshift event notification subscription | Write | eventsubscription\* | `aws:ResourceTag/${TagKey}` |
| `redshift:ModifyIntegration` | Grants permission to modify an Amazon Redshift zero-ETL integration | Write | integration\* | `aws:ResourceTag/${TagKey}` |
| `redshift:ModifyLakehouseConfiguration` | Grants permission to manage Amazon Redshift federated permissions | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:ModifyRedshiftIdcApplication` | Grants permission to modify a redshift idc application | Write | redshiftidcapplication\* | `aws:ResourceTag/${TagKey}` |
| `redshift:ModifyScheduledAction` | Grants permission to modify an existing Amazon Redshift scheduled action | Write | not listed | not listed |
| `redshift:ModifySnapshotCopyRetentionPeriod` | Grants permission to modify the number of days to retain snapshots in the destination AWS Region after they are copied from the source AWS Region | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:ModifySnapshotSchedule` | Grants permission to modify a snapshot schedule | Write | snapshotschedule\* | `aws:ResourceTag/${TagKey}` |
| `redshift:ModifyUsageLimit` | Grants permission to modify a usage limit | Write | usagelimit\* | `aws:ResourceTag/${TagKey}` |
| `redshift:PauseCluster` | Grants permission to pause a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:PurchaseReservedNodeOffering` | Grants permission to purchase a reserved node | Write | not listed | not listed |
| `redshift:PutResourcePolicy` | Grants permission to update the resource policy for a specified resource | Permissions management, Write | namespace\* | not listed |
| `redshift:RebootCluster` | Grants permission to reboot a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:RegisterNamespace` | Grants permission to register the specified namespace to a consumer | Write | not listed | not listed |
| `redshift:RejectDataShare` | Grants permission to decline a datashare shared from another account | Permissions management, Write | datashare\* | `aws:ResourceTag/${TagKey}` |
| `redshift:ResetClusterParameterGroup` | Grants permission to set one or more parameters of a parameter group to their default values and set the source values of the parameters to "engine-default" | Write | parametergroup\* | `aws:ResourceTag/${TagKey}` |
| `redshift:ResizeCluster` | Grants permission to change the size of a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:RestoreFromClusterSnapshot` | Grants permission to create a cluster from a snapshot | Write | cluster\*, snapshot\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `redshift:RestoreTableFromClusterSnapshot` | Grants permission to create a table from a table in an Amazon Redshift cluster snapshot | Write | cluster\*, snapshot\* | `aws:ResourceTag/${TagKey}` |
| `redshift:ResumeCluster` | Grants permission to resume a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:RevokeClusterSecurityGroupIngress` | Grants permission to revoke an ingress rule in an Amazon Redshift security group for a previously authorized IP range or Amazon EC2 security group | Write | securitygroup\*, securitygroupingress-ec2securitygroup\* | `aws:ResourceTag/${TagKey}` |
| `redshift:RevokeEndpointAccess` | Grants permission to revoke access for endpoint related activities for redshift-managed vpc endpoint | Permissions management, Write | cluster | `aws:ResourceTag/${TagKey}` |
| `redshift:RevokeSnapshotAccess` | Grants permission to revoke access from the specified AWS account to restore a snapshot | Permissions management, Write | cluster, snapshot\* | `aws:ResourceTag/${TagKey}` |
| `redshift:RotateEncryptionKey` | Grants permission to rotate an encryption key for a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:UpdatePartnerStatus` | Grants permission to update the status of a partner integration | Write | cluster | `aws:ResourceTag/${TagKey}` |
| `redshift:AuthorizeInboundIntegration` | Grants permission to Amazon Redshift to continuously validate that the target namespace can receive data replicated from the source ARN | Write | namespace\* | not listed |
| `redshift:CancelQuery` | Grants permission to cancel a query through the Amazon Redshift console | Write | not listed | not listed |
| `redshift:CancelQuerySession` | Grants permission to see queries in the Amazon Redshift console | Write | cluster | `aws:ResourceTag/${TagKey}` |
| `redshift:CreateInboundIntegration` | Grants permission to the source principal to create an integration into the namespace of target data warehouse | Write | namespace\* | not listed |
| `redshift:CreateQev2IdcApplication` | Grants permission to create a qev2 idc application | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `redshift:CreateSavedQuery` | Grants permission to create saved SQL queries through the Amazon Redshift console | Write | not listed | not listed |
| `redshift:DeleteQev2IdcApplication` | Grants permission to delete a qev2 idc application | Write | qev2idcapplication\* | `aws:ResourceTag/${TagKey}` |
| `redshift:DeleteSavedQueries` | Grants permission to delete saved SQL queries through the Amazon Redshift console | Write | not listed | not listed |
| `redshift:DescribeAutonomicsDenylist` | Grants permission to describe the list of resources that are denylisted from global autonomics decisions for a specified cluster | Read | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:DescribeQev2IdcApplications` | Grants permission to describe qev2 idc applications | List | not listed | not listed |
| `redshift:DescribeQuery` | Grants permission to describe a query through the Amazon Redshift console | Read | not listed | not listed |
| `redshift:DescribeSavedQueries` | Grants permission to describe saved queries through the Amazon Redshift console | Read | not listed | not listed |
| `redshift:DescribeTable` | Grants permission to describe a table through the Amazon Redshift console | Read | not listed | not listed |
| `redshift:ExecuteQuery` | Grants permission to execute a query through the Amazon Redshift console | Write | not listed | not listed |
| `redshift:FetchResults` | Grants permission to fetch query results through the Amazon Redshift console | Read | not listed | not listed |
| `redshift:ListDatabases` | Grants permission to list databases through the Amazon Redshift console | List | not listed | not listed |
| `redshift:ListSavedQueries` | Grants permission to list saved queries through the Amazon Redshift console | List | not listed | not listed |
| `redshift:ListSchemas` | Grants permission to list schemas through the Amazon Redshift console | List | not listed | not listed |
| `redshift:ListTables` | Grants permission to list tables through the Amazon Redshift console | List | not listed | not listed |
| `redshift:ModifyAutonomicsDenylist` | Grants permission to add or remove resources from the global autonomics denylist for a specified cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `redshift:ModifyQev2IdcApplication` | Grants permission to modify a qev2 idc application | Write | qev2idcapplication\* | `aws:ResourceTag/${TagKey}` |
| `redshift:ModifySavedQuery` | Grants permission to modify an existing saved query through the Amazon Redshift console | Write | not listed | not listed |
| `redshift:ViewQueriesFromConsole` | Grants permission to view query results through the Amazon Redshift console | List | not listed | not listed |
| `redshift:ViewQueriesInConsole` | Grants permission to terminate running queries and loads through the Amazon Redshift console | List | cluster | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `cluster` | `arn:${Partition}:redshift:${Region}:${Account}:cluster:${ClusterName}` | `aws:ResourceTag/${TagKey}` |
| `datashare` | `arn:${Partition}:redshift:${Region}:${Account}:datashare:${ProducerClusterNamespace}/${DataShareName}` | `aws:ResourceTag/${TagKey}` |
| `dbgroup` | `arn:${Partition}:redshift:${Region}:${Account}:dbgroup:${ClusterName}/${DbGroup}` | not listed |
| `dbname` | `arn:${Partition}:redshift:${Region}:${Account}:dbname:${ClusterName}/${DbName}` | not listed |
| `dbuser` | `arn:${Partition}:redshift:${Region}:${Account}:dbuser:${ClusterName}/${DbUser}` | not listed |
| `eventsubscription` | `arn:${Partition}:redshift:${Region}:${Account}:eventsubscription:${EventSubscriptionName}` | `aws:ResourceTag/${TagKey}` |
| `hsmclientcertificate` | `arn:${Partition}:redshift:${Region}:${Account}:hsmclientcertificate:${HSMClientCertificateId}` | `aws:ResourceTag/${TagKey}` |
| `hsmconfiguration` | `arn:${Partition}:redshift:${Region}:${Account}:hsmconfiguration:${HSMConfigurationId}` | `aws:ResourceTag/${TagKey}` |
| `integration` | `arn:${Partition}:redshift:${Region}:${Account}:integration:${IntegrationIdentifier}` | `aws:ResourceTag/${TagKey}` |
| `namespace` | `arn:${Partition}:redshift:${Region}:${Account}:namespace:${ClusterNamespace}` | not listed |
| `parametergroup` | `arn:${Partition}:redshift:${Region}:${Account}:parametergroup:${ParameterGroupName}` | `aws:ResourceTag/${TagKey}` |
| `qev2idcapplication` | `arn:${Partition}:redshift:${Region}:${Account}:qev2idcapplication:${Qev2IdcApplicationId}` | `aws:ResourceTag/${TagKey}` |
| `redshiftidcapplication` | `arn:${Partition}:redshift:${Region}:${Account}:redshiftidcapplication:${RedshiftIdcApplicationId}` | `aws:ResourceTag/${TagKey}` |
| `securitygroup` | `arn:${Partition}:redshift:${Region}:${Account}:securitygroup:${SecurityGroupName}/ec2securitygroup/${Owner}/${Ec2SecurityGroupId}` | `aws:ResourceTag/${TagKey}` |
| `securitygroupingress-cidr` | `arn:${Partition}:redshift:${Region}:${Account}:securitygroupingress:${SecurityGroupName}/cidrip/${IpRange}` | `aws:ResourceTag/${TagKey}` |
| `securitygroupingress-ec2securitygroup` | `arn:${Partition}:redshift:${Region}:${Account}:securitygroupingress:${SecurityGroupName}/ec2securitygroup/${Owner}/${Ece2SecuritygroupId}` | `aws:ResourceTag/${TagKey}` |
| `snapshot` | `arn:${Partition}:redshift:${Region}:${Account}:snapshot:${ClusterName}/${SnapshotName}` | `aws:ResourceTag/${TagKey}` |
| `snapshotcopygrant` | `arn:${Partition}:redshift:${Region}:${Account}:snapshotcopygrant:${SnapshotCopyGrantName}` | `aws:ResourceTag/${TagKey}` |
| `snapshotschedule` | `arn:${Partition}:redshift:${Region}:${Account}:snapshotschedule:${ScheduleIdentifier}` | `aws:ResourceTag/${TagKey}` |
| `subnetgroup` | `arn:${Partition}:redshift:${Region}:${Account}:subnetgroup:${SubnetGroupName}` | `aws:ResourceTag/${TagKey}` |
| `usagelimit` | `arn:${Partition}:redshift:${Region}:${Account}:usagelimit:${UsageLimitId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by actions based on the allowed set of values for each of the tags | String |
| `aws:ResourceTag/${TagKey}` | Filters access by actions based on tag-value associated with the resource | String |
| `aws:TagKeys` | Filters access by actions based on the presence of mandatory tags in the request | ArrayOfString |
| `redshift:AllowWrites` | Filters access by the allowWrites input parameter | Bool |
| `redshift:ConsumerArn` | Filters access by the datashare consumer arn | ARN |
| `redshift:ConsumerIdentifier` | Filters access by the datashare consumer | String |
| `redshift:DbName` | Filters access by the database name | String |
| `redshift:DbUser` | Filters access by the database user name | String |
| `redshift:DurationSeconds` | Filters access by the number of seconds until a temporary credential set expires | String |
| `redshift:InboundIntegrationArn` | Filters access by the ARN of an inbound zero-ETL Integration resource | ARN |
| `redshift:IntegrationSourceArn` | Filters access by the ARN of a zero-ETL Integration source | ARN |
| `redshift:IntegrationTargetArn` | Filters access by the ARN of a zero-ETL Integration target | ARN |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptReservedNodeExchange` | not listed | `redshift:AcceptReservedNodeExchange` |
| `AddPartner` | not listed | `redshift:AddPartner`, `redshift:DeletePartner` |
| `AssociateDataShareConsumer` | not listed | `redshift:AssociateDataShareConsumer` |
| `AuthorizeClusterSecurityGroupIngress` | not listed | `redshift:AuthorizeClusterSecurityGroupIngress` |
| `AuthorizeDataShare` | not listed | `redshift:AuthorizeDataShare` |
| `AuthorizeEndpointAccess` | not listed | `redshift:AuthorizeEndpointAccess` |
| `AuthorizeSnapshotAccess` | not listed | `redshift:AuthorizeSnapshotAccess` |
| `BatchDeleteClusterSnapshots` | not listed | `redshift:BatchDeleteClusterSnapshots` |
| `BatchModifyClusterSnapshots` | not listed | `redshift:BatchModifyClusterSnapshots` |
| `CancelResize` | not listed | `redshift:CancelResize` |
| `CopyClusterSnapshot` | not listed | `redshift:CopyClusterSnapshot` |
| `CreateAuthenticationProfile` | not listed | `redshift:CreateAuthenticationProfile` |
| `CreateCluster` | not listed | `redshift:AssociateDataShareConsumer`, `redshift:CreateCluster`, `redshift:CreateTags`, `redshift:RegisterNamespace`, `iam:PassRole` |
| `CreateClusterParameterGroup` | not listed | `redshift:CreateClusterParameterGroup`, `redshift:CreateTags` |
| `CreateClusterSecurityGroup` | not listed | `redshift:CreateClusterSecurityGroup`, `redshift:CreateTags` |
| `CreateClusterSnapshot` | not listed | `redshift:CreateClusterSnapshot`, `redshift:CreateTags` |
| `CreateClusterSubnetGroup` | not listed | `redshift:CreateClusterSubnetGroup`, `redshift:CreateTags` |
| `CreateCustomDomainAssociation` | not listed | `redshift:CreateCustomDomainAssociation` |
| `CreateEndpointAccess` | not listed | `redshift:CreateEndpointAccess` |
| `CreateEventSubscription` | not listed | `redshift:CreateEventSubscription`, `redshift:CreateTags` |
| `CreateHsmClientCertificate` | not listed | `redshift:CreateHsmClientCertificate`, `redshift:CreateTags` |
| `CreateHsmConfiguration` | not listed | `redshift:CreateHsmConfiguration`, `redshift:CreateTags` |
| `CreateIntegration` | not listed | `redshift:CreateIntegration`, `redshift:CreateTags` |
| `CreateQev2IdcApplication` | not listed | `redshift:CreateQev2IdcApplication`, `redshift:CreateTags` |
| `CreateRedshiftIdcApplication` | not listed | `redshift:CreateRedshiftIdcApplication`, `redshift:CreateTags` |
| `CreateScheduledAction` | not listed | `redshift:CreateScheduledAction`, `redshift:PauseCluster`, `redshift:ResizeCluster`, `redshift:ResumeCluster`, `iam:PassRole` |
| `CreateSnapshotCopyGrant` | not listed | `redshift:CreateSnapshotCopyGrant`, `redshift:CreateTags` |
| `CreateSnapshotSchedule` | not listed | `redshift:CreateSnapshotSchedule`, `redshift:CreateTags` |
| `CreateTags` | not listed | `redshift:CreateTags`, `redshift:DeleteTags` |
| `CreateUsageLimit` | not listed | `redshift:CreateTags`, `redshift:CreateUsageLimit` |
| `DeauthorizeDataShare` | not listed | `redshift:DeauthorizeDataShare` |
| `DeleteAuthenticationProfile` | not listed | `redshift:DeleteAuthenticationProfile` |
| `DeleteCluster` | not listed | `redshift:CreateClusterSnapshot`, `redshift:DeleteCluster` |
| `DeleteClusterParameterGroup` | not listed | `redshift:DeleteClusterParameterGroup` |
| `DeleteClusterSecurityGroup` | not listed | `redshift:DeleteClusterSecurityGroup` |
| `DeleteClusterSnapshot` | not listed | `redshift:DeleteClusterSnapshot` |
| `DeleteClusterSubnetGroup` | not listed | `redshift:DeleteClusterSubnetGroup` |
| `DeleteCustomDomainAssociation` | not listed | `redshift:DeleteCustomDomainAssociation` |
| `DeleteEndpointAccess` | not listed | `redshift:DeleteEndpointAccess` |
| `DeleteEventSubscription` | not listed | `redshift:DeleteEventSubscription` |
| `DeleteHsmClientCertificate` | not listed | `redshift:DeleteHsmClientCertificate` |
| `DeleteHsmConfiguration` | not listed | `redshift:DeleteHsmConfiguration` |
| `DeleteIntegration` | not listed | `redshift:DeleteIntegration` |
| `DeletePartner` | not listed | `redshift:DeletePartner` |
| `DeleteQev2IdcApplication` | not listed | `redshift:DeleteQev2IdcApplication` |
| `DeleteRedshiftIdcApplication` | not listed | `redshift:DeleteRedshiftIdcApplication` |
| `DeleteResourcePolicy` | not listed | `redshift:DeleteResourcePolicy` |
| `DeleteScheduledAction` | not listed | `redshift:DeleteScheduledAction` |
| `DeleteSnapshotCopyGrant` | not listed | `redshift:DeleteSnapshotCopyGrant` |
| `DeleteSnapshotSchedule` | not listed | `redshift:DeleteSnapshotSchedule` |
| `DeleteTags` | not listed | `redshift:DeleteTags` |
| `DeleteUsageLimit` | not listed | `redshift:DeleteUsageLimit` |
| `DeregisterNamespace` | not listed | `redshift:DeregisterNamespace` |
| `DescribeAccountAttributes` | not listed | `redshift:DescribeAccountAttributes` |
| `DescribeAuthenticationProfiles` | not listed | `redshift:DescribeAuthenticationProfiles` |
| `DescribeClusterDbRevisions` | not listed | `redshift:DescribeClusterDbRevisions` |
| `DescribeClusterParameterGroups` | not listed | `redshift:DescribeClusterParameterGroups` |
| `DescribeClusterParameters` | not listed | `redshift:DescribeClusterParameters` |
| `DescribeClusterSecurityGroups` | not listed | `redshift:DescribeClusterSecurityGroups` |
| `DescribeClusterSnapshots` | not listed | `redshift:DescribeClusterSnapshots` |
| `DescribeClusterSubnetGroups` | not listed | `redshift:DescribeClusterSubnetGroups` |
| `DescribeClusterTracks` | not listed | `redshift:DescribeClusterTracks` |
| `DescribeClusterVersions` | not listed | `redshift:DescribeClusterVersions` |
| `DescribeClusters` | not listed | `redshift:DescribeClusters` |
| `DescribeCustomDomainAssociations` | not listed | `redshift:DescribeCustomDomainAssociations` |
| `DescribeDataShares` | not listed | `redshift:DescribeDataShares` |
| `DescribeDataSharesForConsumer` | not listed | `redshift:DescribeDataSharesForConsumer` |
| `DescribeDataSharesForProducer` | not listed | `redshift:DescribeDataSharesForProducer` |
| `DescribeDefaultClusterParameters` | not listed | `redshift:DescribeDefaultClusterParameters` |
| `DescribeEndpointAccess` | not listed | `redshift:DescribeEndpointAccess` |
| `DescribeEndpointAuthorization` | not listed | `redshift:DescribeEndpointAuthorization` |
| `DescribeEventCategories` | not listed | `redshift:DescribeEventCategories` |
| `DescribeEventSubscriptions` | not listed | `redshift:DescribeEventSubscriptions` |
| `DescribeEvents` | not listed | `redshift:DescribeEvents` |
| `DescribeHsmClientCertificates` | not listed | `redshift:DescribeHsmClientCertificates` |
| `DescribeHsmConfigurations` | not listed | `redshift:DescribeHsmConfigurations` |
| `DescribeInboundIntegrations` | not listed | `redshift:DescribeInboundIntegrations` |
| `DescribeIntegrations` | not listed | `redshift:DescribeIntegrations` |
| `DescribeLoggingStatus` | not listed | `redshift:DescribeLoggingStatus` |
| `DescribeNodeConfigurationOptions` | not listed | `redshift:DescribeNodeConfigurationOptions` |
| `DescribeOrderableClusterOptions` | not listed | `redshift:DescribeOrderableClusterOptions` |
| `DescribePartners` | not listed | `redshift:DescribePartners` |
| `DescribeQev2IdcApplications` | not listed | `redshift:DescribeQev2IdcApplications` |
| `DescribeRedshiftIdcApplications` | not listed | `redshift:DescribeRedshiftIdcApplications` |
| `DescribeReservedNodeExchangeStatus` | not listed | `redshift:DescribeReservedNodeExchangeStatus` |
| `DescribeReservedNodeOfferings` | not listed | `redshift:DescribeReservedNodeOfferings` |
| `DescribeReservedNodes` | not listed | `redshift:DescribeReservedNodes` |
| `DescribeResize` | not listed | `redshift:DescribeResize` |
| `DescribeScheduledActions` | not listed | `redshift:DescribeScheduledActions` |
| `DescribeSnapshotCopyGrants` | not listed | `redshift:DescribeSnapshotCopyGrants` |
| `DescribeSnapshotSchedules` | not listed | `redshift:DescribeSnapshotSchedules` |
| `DescribeStorage` | not listed | `redshift:DescribeStorage` |
| `DescribeTableRestoreStatus` | not listed | `redshift:DescribeTableRestoreStatus` |
| `DescribeTags` | not listed | `redshift:DescribeTags` |
| `DescribeUsageLimits` | not listed | `redshift:DescribeUsageLimits` |
| `DisableLogging` | not listed | `redshift:DisableLogging` |
| `DisableSnapshotCopy` | not listed | `redshift:DisableSnapshotCopy` |
| `DisassociateDataShareConsumer` | not listed | `redshift:DisassociateDataShareConsumer` |
| `EnableLogging` | not listed | `redshift:EnableLogging` |
| `EnableSnapshotCopy` | not listed | `redshift:EnableSnapshotCopy` |
| `FailoverPrimaryCompute` | not listed | `redshift:FailoverPrimaryCompute` |
| `GetClusterCredentials` | not listed | `redshift:CreateClusterUser`, `redshift:GetClusterCredentials`, `redshift:JoinGroup` |
| `GetClusterCredentialsWithIAM` | not listed | `redshift:GetClusterCredentialsWithIAM` |
| `GetIdentityCenterAuthToken` | not listed | `redshift:GetIdentityCenterAuthToken` |
| `GetReservedNodeExchangeConfigurationOptions` | not listed | `redshift:GetReservedNodeExchangeConfigurationOptions` |
| `GetReservedNodeExchangeOfferings` | not listed | `redshift:GetReservedNodeExchangeOfferings` |
| `GetResourcePolicy` | not listed | `redshift:GetResourcePolicy` |
| `ListRecommendations` | not listed | `redshift:ListRecommendations`, `redshift:ViewQueriesInConsole` |
| `ModifyAquaConfiguration` | not listed | `redshift:ModifyAquaConfiguration` |
| `ModifyAuthenticationProfile` | not listed | `redshift:ModifyAuthenticationProfile` |
| `ModifyCluster` | not listed | `redshift:ModifyCluster` |
| `ModifyClusterDbRevision` | not listed | `redshift:ModifyClusterDbRevision` |
| `ModifyClusterIamRoles` | not listed | `redshift:ModifyClusterIamRoles`, `iam:PassRole` |
| `ModifyClusterMaintenance` | not listed | `redshift:ModifyClusterMaintenance` |
| `ModifyClusterParameterGroup` | not listed | `redshift:ModifyClusterParameterGroup` |
| `ModifyClusterSnapshot` | not listed | `redshift:ModifyClusterSnapshot` |
| `ModifyClusterSnapshotSchedule` | not listed | `redshift:ModifyClusterSnapshotSchedule` |
| `ModifyClusterSubnetGroup` | not listed | `redshift:ModifyClusterSubnetGroup` |
| `ModifyCustomDomainAssociation` | not listed | `redshift:ModifyCustomDomainAssociation` |
| `ModifyEndpointAccess` | not listed | `redshift:ModifyEndpointAccess` |
| `ModifyEventSubscription` | not listed | `redshift:ModifyEventSubscription` |
| `ModifyIntegration` | not listed | `redshift:ModifyIntegration` |
| `ModifyLakehouseConfiguration` | not listed | `redshift:AssociateDataShareConsumer`, `redshift:DeregisterNamespace`, `redshift:ModifyLakehouseConfiguration`, `redshift:RegisterNamespace`, `iam:PassRole` |
| `ModifyQev2IdcApplication` | not listed | `redshift:ModifyQev2IdcApplication` |
| `ModifyRedshiftIdcApplication` | not listed | `redshift:ModifyRedshiftIdcApplication` |
| `ModifyScheduledAction` | not listed | `redshift:ModifyScheduledAction`, `redshift:PauseCluster`, `redshift:ResizeCluster`, `redshift:ResumeCluster`, `iam:PassRole` |
| `ModifySnapshotCopyRetentionPeriod` | not listed | `redshift:ModifySnapshotCopyRetentionPeriod` |
| `ModifySnapshotSchedule` | not listed | `redshift:ModifySnapshotSchedule` |
| `ModifyUsageLimit` | not listed | `redshift:ModifyUsageLimit` |
| `PauseCluster` | not listed | `redshift:PauseCluster` |
| `PurchaseReservedNodeOffering` | not listed | `redshift:PurchaseReservedNodeOffering` |
| `PutResourcePolicy` | not listed | `redshift:PutResourcePolicy` |
| `RebootCluster` | not listed | `redshift:RebootCluster` |
| `RegisterNamespace` | not listed | `redshift:RegisterNamespace` |
| `RejectDataShare` | not listed | `redshift:RejectDataShare` |
| `ResetClusterParameterGroup` | not listed | `redshift:ResetClusterParameterGroup` |
| `ResizeCluster` | not listed | `redshift:ResizeCluster` |
| `RestoreFromClusterSnapshot` | not listed | `redshift:AssociateDataShareConsumer`, `redshift:RegisterNamespace`, `redshift:RestoreFromClusterSnapshot`, `iam:PassRole` |
| `RestoreTableFromClusterSnapshot` | not listed | `redshift:RestoreTableFromClusterSnapshot` |
| `ResumeCluster` | not listed | `redshift:ResumeCluster` |
| `RevokeClusterSecurityGroupIngress` | not listed | `redshift:RevokeClusterSecurityGroupIngress` |
| `RevokeEndpointAccess` | not listed | `redshift:RevokeEndpointAccess` |
| `RevokeSnapshotAccess` | not listed | `redshift:RevokeSnapshotAccess` |
| `RotateEncryptionKey` | not listed | `redshift:RotateEncryptionKey` |
| `UpdatePartnerStatus` | not listed | `redshift:UpdatePartnerStatus` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_redshift.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/redshift/latest/mgmt/redshift-iam-authentication-access-control.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/redshift/latest/mgmt/redshift-iam-authentication-access-control.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 145 entries for this prefix (the rows of "API operations and the actions they authorize"). For 1 further operation of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
