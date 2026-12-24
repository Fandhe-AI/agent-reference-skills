---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lightsail.html
---

# Amazon Lightsail IAM actions, resources and condition keys (`lightsail`)

## Signature / Usage

Use `lightsail:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `lightsail` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/lightsail/latest/userguide/security_iam_resource-based-policy-examples.html (lines 120-193 of its Markdown twin https://docs.aws.amazon.com/lightsail/latest/userguide/security_iam_resource-based-policy-examples.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 3 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "VisualEditor0",
            "Effect": "Allow",
            "Action": [
                "lightsail:GetActiveNames",
                "lightsail:GetAlarms",
                "lightsail:GetAutoSnapshots",
                "lightsail:GetBlueprints",
                "lightsail:GetBundles",
                "lightsail:GetCertificates",
                "lightsail:GetCloudFormationStackRecords",
                "lightsail:GetContactMethods",
                "lightsail:GetDisk",
                "lightsail:GetDisks",
                "lightsail:GetDiskSnapshot",
                "lightsail:GetDiskSnapshots",
                "lightsail:GetDistributionBundles",
                "lightsail:GetDistributionLatestCacheReset",
                "lightsail:GetDistributionMetricData",
                "lightsail:GetDistributions",
                "lightsail:GetDomain",
                "lightsail:GetDomains",
                "lightsail:GetExportSnapshotRecords",
                "lightsail:GetInstance",
                "lightsail:GetInstanceAccessDetails",
                "lightsail:GetInstanceMetricData",
                "lightsail:GetInstancePortStates",
                "lightsail:GetInstances",
                "lightsail:GetInstanceSnapshot",
                "lightsail:GetInstanceSnapshots",
                "lightsail:GetInstanceState",
                "lightsail:GetKeyPair",
                "lightsail:GetKeyPairs",
                "lightsail:GetLoadBalancer",
                "lightsail:GetLoadBalancerMetricData",
                "lightsail:GetLoadBalancers",
                "lightsail:GetLoadBalancerTlsCertificates",
                "lightsail:GetOperation",
                "lightsail:GetOperations",
                "lightsail:GetOperationsForResource",
                "lightsail:GetRegions",
                "lightsail:GetRelationalDatabase",
                "lightsail:GetRelationalDatabaseBlueprints",
                "lightsail:GetRelationalDatabaseBundles",
                "lightsail:GetRelationalDatabaseEvents",
                "lightsail:GetRelationalDatabaseLogEvents",
                "lightsail:GetRelationalDatabaseLogStreams",
                "lightsail:GetRelationalDatabaseMetricData",
                "lightsail:GetRelationalDatabaseParameters",
                "lightsail:GetRelationalDatabases",
                "lightsail:GetRelationalDatabaseSnapshot",
                "lightsail:GetRelationalDatabaseSnapshots",
                "lightsail:GetStaticIp",
                "lightsail:GetStaticIps",
                "lightsail:IsVpcPeered"
            ],
            "Resource": "*"
        },
        {
            "Sid": "VisualEditor2",
            "Effect": "Allow",
            "Action": [
                "lightsail:RebootRelationalDatabase",
                "lightsail:StartRelationalDatabase",
                "lightsail:StopRelationalDatabase",
                "lightsail:UpdateRelationalDatabase"
            ],
            "Resource": "arn:aws:lightsail:us-east-2:123456789012:RelationalDatabase/244ad76f-8aad-4741-809f-12345EXAMPLE"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `lightsail:AllocateStaticIp` | Grants permission to create a static IP address that can be attached to an instance | Write | not listed | not listed |
| `lightsail:AttachCertificateToDistribution` | Grants permission to attach an SSL/TLS certificate to your Amazon Lightsail content delivery network (CDN) distribution | Write | Certificate\*, Distribution\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:AttachDisk` | Grants permission to attach a disk to an instance | Write | Disk\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:AttachInstancesToLoadBalancer` | Grants permission to attach one or more instances to a load balancer | Write | LoadBalancer\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:AttachLoadBalancerTlsCertificate` | Grants permission to attach a TLS certificate to a load balancer | Write | LoadBalancer\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:AttachStaticIp` | Grants permission to attach a static IP address to an instance | Write | Instance\*, StaticIp\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:CloseInstancePublicPorts` | Grants permission to close a public port of an instance | Write | Instance\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:CopySnapshot` | Grants permission to copy a snapshot from one AWS Region to another in Amazon Lightsail | Write | not listed | not listed |
| `lightsail:CreateBucket` | Grants permission to create an Amazon Lightsail bucket | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `lightsail:CreateBucketAccessKey` | Grants permission to create a new access key for the specified bucket | Write | Bucket\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:CreateCertificate` | Grants permission to create an SSL/TLS certificate | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `lightsail:CreateCloudFormationStack` | Grants permission to create a new Amazon EC2 instance from an exported Amazon Lightsail snapshot | Write | not listed | not listed |
| `lightsail:CreateContactMethod` | Grants permission to create an email or SMS text message contact method | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `lightsail:CreateContainerService` | Grants permission to create an Amazon Lightsail container service | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `lightsail:CreateContainerServiceDeployment` | Grants permission to create a deployment for your Amazon Lightsail container service | Write | ContainerService\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:CreateContainerServiceRegistryLogin` | Grants permission to create a temporary set of log in credentials that you can use to log in to the Docker process on your local machine | Write | not listed | not listed |
| `lightsail:CreateDisk` | Grants permission to create a disk | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `lightsail:CreateDiskFromSnapshot` | Grants permission to create a disk from snapshot | Write | DiskSnapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lightsail:CreateDiskSnapshot` | Grants permission to create a disk snapshot | Write | Disk, Instance | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lightsail:CreateDistribution` | Grants permission to create an Amazon Lightsail content delivery network (CDN) distribution | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `lightsail:CreateDomain` | Grants permission to create a domain resource for the specified domain name | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `lightsail:CreateDomainEntry` | Grants permission to create one or more DNS record entries for a domain resource: Address (A), canonical name (CNAME), mail exchanger (MX), name server (NS), start of authority (SOA), service locator (SRV), or text (TXT) | Write | Domain\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:CreateGUISessionAccessDetails` | Grants permission to create URLs that are used to access an instance's graphical user interface (GUI) session | Write | Instance\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:CreateInstanceSnapshot` | Grants permission to create an instance snapshot | Write | Instance\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lightsail:CreateInstances` | Grants permission to create one or more instances | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `lightsail:CreateInstancesFromSnapshot` | Grants permission to create one or more instances based on an instance snapshot | Write | InstanceSnapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lightsail:CreateKeyPair` | Grants permission to create a key pair used to authenticate and connect to an instance | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `lightsail:CreateLoadBalancer` | Grants permission to create a load balancer | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `lightsail:CreateLoadBalancerTlsCertificate` | Grants permission to create a load balancer TLS certificate | Write | LoadBalancer\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:CreateRelationalDatabase` | Grants permission to create a new relational database | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `lightsail:CreateRelationalDatabaseFromSnapshot` | Grants permission to create a new relational database from a snapshot | Write | RelationalDatabaseSnapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lightsail:CreateRelationalDatabaseSnapshot` | Grants permission to create a relational database snapshot | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `lightsail:DeleteAlarm` | Grants permission to delete an alarm | Write | Alarm\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:DeleteAutoSnapshot` | Grants permission to delete an automatic snapshot of an instance or disk | Write | not listed | not listed |
| `lightsail:DeleteBucket` | Grants permission to delete an Amazon Lightsail bucket | Write | Bucket\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:DeleteBucketAccessKey` | Grants permission to delete an access key for the specified Amazon Lightsail bucket | Write | Bucket\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:DeleteCertificate` | Grants permission to delete an SSL/TLS certificate | Write | Certificate\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:DeleteContactMethod` | Grants permission to delete a contact method | Write | not listed | not listed |
| `lightsail:DeleteContainerImage` | Grants permission to delete a container image that is registered to your Amazon Lightsail container service | Write | ContainerService\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:DeleteContainerService` | Grants permission to delete your Amazon Lightsail container service | Write | ContainerService\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:DeleteDisk` | Grants permission to delete a disk | Write | Disk\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:DeleteDiskSnapshot` | Grants permission to delete a disk snapshot | Write | DiskSnapshot\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:DeleteDistribution` | Grants permission to delete your Amazon Lightsail content delivery network (CDN) distribution | Write | Distribution\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:DeleteDomain` | Grants permission to delete a domain resource and all of its DNS records | Write | Domain\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:DeleteDomainEntry` | Grants permission to delete a DNS record entry for a domain resource | Write | Domain\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:DeleteInstance` | Grants permission to delete an instance | Write | Instance\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:DeleteInstanceSnapshot` | Grants permission to delete an instance snapshot | Write | InstanceSnapshot\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:DeleteKeyPair` | Grants permission to delete a key pair used to authenticate and connect to an instance | Write | KeyPair\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:DeleteKnownHostKeys` | Grants permission to delete the known host key or certificate used by the Amazon Lightsail browser-based SSH or RDP clients to authenticate an instance | Write | Instance\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:DeleteLoadBalancer` | Grants permission to delete a load balancer | Write | LoadBalancer\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:DeleteLoadBalancerTlsCertificate` | Grants permission to delete a load balancer TLS certificate | Write | LoadBalancer\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:DeleteRelationalDatabase` | Grants permission to delete a relational database | Write | RelationalDatabase\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:DeleteRelationalDatabaseSnapshot` | Grants permission to delete a relational database snapshot | Write | RelationalDatabaseSnapshot\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:DetachCertificateFromDistribution` | Grants permission to detach an SSL/TLS certificate from your Amazon Lightsail content delivery network (CDN) distribution | Write | Distribution\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:DetachDisk` | Grants permission to detach a disk from an instance | Write | Disk\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:DetachInstancesFromLoadBalancer` | Grants permission to detach one or more instances from a load balancer | Write | LoadBalancer\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:DetachStaticIp` | Grants permission to detach a static IP from an instance to which it is attached | Write | StaticIp\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:DisableAddOn` | Grants permission to disable an add-on for an Amazon Lightsail resource | Write | not listed | not listed |
| `lightsail:DownloadDefaultKeyPair` | Grants permission to download the default key pair used to authenticate and connect to instances in a specific AWS Region | Write | not listed | not listed |
| `lightsail:EnableAddOn` | Grants permission to enable or modify an add-on for an Amazon Lightsail resource | Write | not listed | not listed |
| `lightsail:ExportSnapshot` | Grants permission to export an Amazon Lightsail snapshot to Amazon EC2 | Write | DiskSnapshot, InstanceSnapshot | `aws:ResourceTag/${TagKey}` |
| `lightsail:GetActiveNames` | Grants permission to get the names of all active (not deleted) resources | Read | not listed | not listed |
| `lightsail:GetAlarms` | Grants permission to view information about the configured alarms | Read | not listed | not listed |
| `lightsail:GetAutoSnapshots` | Grants permission to view the available automatic snapshots for an instance or disk | Read | not listed | not listed |
| `lightsail:GetBlueprints` | Grants permission to get a list of instance images, or blueprints. You can use a blueprint to create a new instance already running a specific operating system, as well as a pre-installed application or development stack. The software that runs on your instance depends on the blueprint you define when creating the instance | Read | not listed | not listed |
| `lightsail:GetBucketAccessKeys` | Grants permission to get the existing access key IDs for the specified Amazon Lightsail bucket | Read | not listed | not listed |
| `lightsail:GetBucketBundles` | Grants permission to get the bundles that can be applied to an Amazon Lightsail bucket | Read | not listed | not listed |
| `lightsail:GetBucketMetricData` | Grants permission to get the data points of a specific metric for an Amazon Lightsail bucket | Read | not listed | not listed |
| `lightsail:GetBuckets` | Grants permission to get information about one or more Amazon Lightsail buckets | Read | not listed | not listed |
| `lightsail:GetBundles` | Grants permission to get a list of instance bundles. You can use a bundle to create a new instance with a set of performance specifications, such as CPU count, disk size, RAM size, and network transfer allowance. The cost of your instance depends on the bundle you define when creating the instance | Read | not listed | not listed |
| `lightsail:GetCertificates` | Grants permission to view information about one or more Amazon Lightsail SSL/TLS certificates | Read | not listed | not listed |
| `lightsail:GetCloudFormationStackRecords` | Grants permission to get information about all CloudFormation stacks used to create Amazon EC2 resources from exported Amazon Lightsail snapshots | Read | not listed | not listed |
| `lightsail:GetContactMethods` | Grants permission to view information about the configured contact methods | Read | not listed | not listed |
| `lightsail:GetContainerAPIMetadata` | Grants permission to view information about Amazon Lightsail containers, such as the current version of the Lightsail Control (lightsailctl) plugin | Read | not listed | not listed |
| `lightsail:GetContainerImages` | Grants permission to view the container images that are registered to your Amazon Lightsail container service | Read | not listed | not listed |
| `lightsail:GetContainerLog` | Grants permission to view the log events of a container of your Amazon Lightsail container service | Read | not listed | not listed |
| `lightsail:GetContainerServiceDeployments` | Grants permission to view the deployments for your Amazon Lightsail container service | Read | not listed | not listed |
| `lightsail:GetContainerServiceMetricData` | Grants permission to view the data points of a specific metric of your Amazon Lightsail container service | Read | not listed | not listed |
| `lightsail:GetContainerServicePowers` | Grants permission to view the list of powers that can be specified for your Amazon Lightsail container services | Read | not listed | not listed |
| `lightsail:GetContainerServices` | Grants permission to view information about one or more of your Amazon Lightsail container services | Read | not listed | not listed |
| `lightsail:GetCostEstimate` | Grants permission to get the information about the cost estimate for a specified resource | Read | Disk, Instance | `aws:ResourceTag/${TagKey}` |
| `lightsail:GetDisk` | Grants permission to get information about a disk | Read | not listed | not listed |
| `lightsail:GetDiskSnapshot` | Grants permission to get information about a disk snapshot | Read | not listed | not listed |
| `lightsail:GetDiskSnapshots` | Grants permission to get information about all disk snapshots | Read | not listed | not listed |
| `lightsail:GetDisks` | Grants permission to get information about all disks | Read | not listed | not listed |
| `lightsail:GetDistributionBundles` | Grants permission to view the list of bundles that can be applied to you Amazon Lightsail content delivery network (CDN) distributions | Read | not listed | not listed |
| `lightsail:GetDistributionLatestCacheReset` | Grants permission to view the timestamp and status of the last cache reset of a specific Amazon Lightsail content delivery network (CDN) distribution | Read | not listed | not listed |
| `lightsail:GetDistributionMetricData` | Grants permission to view the data points of a specific metric for an Amazon Lightsail content delivery network (CDN) distribution | Read | not listed | not listed |
| `lightsail:GetDistributions` | Grants permission to view information about one or more of your Amazon Lightsail content delivery network (CDN) distributions | Read | not listed | not listed |
| `lightsail:GetDomain` | Grants permission to get DNS records for a domain resource | Read | not listed | not listed |
| `lightsail:GetDomains` | Grants permission to get DNS records for all domain resources | Read | not listed | not listed |
| `lightsail:GetExportSnapshotRecords` | Grants permission to get information about all records of exported Amazon Lightsail snapshots to Amazon EC2 | Read | not listed | not listed |
| `lightsail:GetInstance` | Grants permission to get information about an instance | Read | not listed | not listed |
| `lightsail:GetInstanceAccessDetails` | Grants permission to get temporary keys you can use to authenticate and connect to an instance | Write | Instance\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:GetInstanceMetricData` | Grants permission to get the data points for the specified metric of an instance | Read | not listed | not listed |
| `lightsail:GetInstancePortStates` | Grants permission to get the port states of an instance | Read | not listed | not listed |
| `lightsail:GetInstanceSnapshot` | Grants permission to get information about an instance snapshot | Read | not listed | not listed |
| `lightsail:GetInstanceSnapshots` | Grants permission to get information about all instance snapshots | Read | not listed | not listed |
| `lightsail:GetInstanceState` | Grants permission to get the state of an instance | Read | not listed | not listed |
| `lightsail:GetInstances` | Grants permission to get information about all instances | Read | not listed | not listed |
| `lightsail:GetKeyPair` | Grants permission to get information about a key pair | Read | not listed | not listed |
| `lightsail:GetKeyPairs` | Grants permission to get information about all key pairs | Read | not listed | not listed |
| `lightsail:GetLoadBalancer` | Grants permission to get information about a load balancer | Read | not listed | not listed |
| `lightsail:GetLoadBalancerMetricData` | Grants permission to get the data points for the specified metric of a load balancer | Read | not listed | not listed |
| `lightsail:GetLoadBalancerTlsCertificates` | Grants permission to get information about a load balancer's TLS certificates | Read | not listed | not listed |
| `lightsail:GetLoadBalancerTlsPolicies` | Grants permission to get a list of TLS security policies that you can apply to Lightsail load balancers | Read | not listed | not listed |
| `lightsail:GetLoadBalancers` | Grants permission to get information about load balancers | Read | not listed | not listed |
| `lightsail:GetOperation` | Grants permission to get information about an operation. Operations include events such as when you create an instance, allocate a static IP, attach a static IP, and so on | Read | not listed | not listed |
| `lightsail:GetOperations` | Grants permission to get information about all operations. Operations include events such as when you create an instance, allocate a static IP, attach a static IP, and so on | Read | not listed | not listed |
| `lightsail:GetOperationsForResource` | Grants permission to get operations for a resource | Read | not listed | not listed |
| `lightsail:GetRegions` | Grants permission to get a list of all valid AWS Regions for Amazon Lightsail | Read | not listed | not listed |
| `lightsail:GetRelationalDatabase` | Grants permission to get information about a relational database | Read | not listed | not listed |
| `lightsail:GetRelationalDatabaseBlueprints` | Grants permission to get a list of relational database images, or blueprints. You can use a blueprint to create a new database running a specific database engine. The database engine that runs on your database depends on the blueprint you define when creating the relational database | Read | not listed | not listed |
| `lightsail:GetRelationalDatabaseBundles` | Grants permission to get a list of relational database bundles. You can use a bundle to create a new database with a set of performance specifications, such as CPU count, disk size, RAM size, network transfer allowance, and standard of high availability. The cost of your database depends on the bundle you define when creating the relational database | Read | not listed | not listed |
| `lightsail:GetRelationalDatabaseEvents` | Grants permission to get events for a relational database | Read | not listed | not listed |
| `lightsail:GetRelationalDatabaseLogEvents` | Grants permission to get events for the specified log stream of a relational database | Read | not listed | not listed |
| `lightsail:GetRelationalDatabaseLogStreams` | Grants permission to get the log streams available for a relational database | Read | not listed | not listed |
| `lightsail:GetRelationalDatabaseMasterUserPassword` | Grants permission to get the master user password of a relational database | Write | RelationalDatabase\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:GetRelationalDatabaseMetricData` | Grants permission to get the data points for the specified metric of a relational database | Read | not listed | not listed |
| `lightsail:GetRelationalDatabaseParameters` | Grants permission to get the parameters of a relational database | Read | not listed | not listed |
| `lightsail:GetRelationalDatabaseSnapshot` | Grants permission to get information about a relational database snapshot | Read | not listed | not listed |
| `lightsail:GetRelationalDatabaseSnapshots` | Grants permission to get information about all relational database snapshots | Read | not listed | not listed |
| `lightsail:GetRelationalDatabases` | Grants permission to get information about all relational databases | Read | not listed | not listed |
| `lightsail:GetSetupHistory` | Grants permission to get detailed information for setup requests that were run on the specified resource | Read | Instance | `aws:ResourceTag/${TagKey}` |
| `lightsail:GetStaticIp` | Grants permission to get information about a static IP | Read | not listed | not listed |
| `lightsail:GetStaticIps` | Grants permission to get information about all static IPs | Read | not listed | not listed |
| `lightsail:ImportKeyPair` | Grants permission to import a public key from a key pair | Write | not listed | not listed |
| `lightsail:IsVpcPeered` | Grants permission to get a boolean value indicating whether the Amazon Lightsail virtual private cloud (VPC) is peered | Read | not listed | not listed |
| `lightsail:OpenInstancePublicPorts` | Grants permission to add, or open a public port of an instance | Write | Instance\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:PeerVpc` | Grants permission to try to peer the Amazon Lightsail virtual private cloud (VPC) with the default VPC | Write | not listed | not listed |
| `lightsail:PutAlarm` | Grants permission to creates or update an alarm, and associate it with the specified metric | Write | Alarm\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lightsail:PutInstancePublicPorts` | Grants permission to set the specified open ports for an instance, and closes all ports for every protocol not included in the request | Write | Instance\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:RebootInstance` | Grants permission to reboot an instance that is in a running state | Write | Instance\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:RebootRelationalDatabase` | Grants permission to reboot a relational database that is in a running state | Write | RelationalDatabase\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:RegisterContainerImage` | Grants permission to register a container image to your Amazon Lightsail container service | Write | ContainerService\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:ReleaseStaticIp` | Grants permission to delete a static IP | Write | StaticIp\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:ResetDistributionCache` | Grants permission to delete currently cached content from your Amazon Lightsail content delivery network (CDN) distribution | Write | Distribution\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:SendContactMethodVerification` | Grants permission to send a verification request to an email contact method to ensure it's owned by the requester | Write | not listed | not listed |
| `lightsail:SetIpAddressType` | Grants permission to set the IP address type for a Amazon Lightsail resource | Write | Distribution, Instance, LoadBalancer | `aws:ResourceTag/${TagKey}` |
| `lightsail:SetResourceAccessForBucket` | Grants permission to set the Amazon Lightsail resources that can access the specified Amazon Lightsail bucket | Write | Bucket\*, Instance\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:SetupInstanceHttps` | Grants permission to create an SSL/TLS certificate and install it on a specified instance | Write | Instance\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:StartGUISession` | Grants permission to initiate a graphical user interface (GUI) session used to access an instance's operating system or application | Write | Instance\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:StartInstance` | Grants permission to start an instance that is in a stopped state | Write | Instance\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:StartRelationalDatabase` | Grants permission to start a relational database that is in a stopped state | Write | RelationalDatabase\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:StopGUISession` | Grants permission to terminate a graphical user interface (GUI) session used to access an instance's operating system or application | Write | Instance\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:StopInstance` | Grants permission to stop an instance that is in a running state | Write | Instance\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:StopRelationalDatabase` | Grants permission to stop a relational database that is in a running state | Write | RelationalDatabase\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:TagResource` | Grants permission to tag a resource | Tagging, Write | Alarm, Bucket, Certificate, ContactMethod, ContainerService, Disk, DiskSnapshot, Distribution, Domain, Instance, InstanceSnapshot, KeyPair, LoadBalancer, RelationalDatabase, RelationalDatabaseSnapshot, StaticIp | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lightsail:TestAlarm` | Grants permission to test an alarm by displaying a banner on the Amazon Lightsail console or if a notification trigger is configured for the specified alarm, by sending a notification to the notification protocol | Write | Alarm\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:UnpeerVpc` | Grants permission to try to unpeer the Amazon Lightsail virtual private cloud (VPC) from the default VPC | Write | not listed | not listed |
| `lightsail:UntagResource` | Grants permission to untag a resource | Tagging, Write | Alarm, Bucket, Certificate, ContactMethod, ContainerService, Disk, DiskSnapshot, Distribution, Domain, Instance, InstanceSnapshot, KeyPair, LoadBalancer, RelationalDatabase, RelationalDatabaseSnapshot, StaticIp | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lightsail:UpdateBucket` | Grants permission to update an existing Amazon Lightsail bucket | Write | Bucket\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:UpdateBucketBundle` | Grants permission to update the bundle, or storage plan, of an existing Amazon Lightsail bucket | Write | Bucket\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:UpdateContainerService` | Grants permission to update the configuration of your Amazon Lightsail container service, such as its power, scale, and public domain names | Write | ContainerService\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:UpdateDistribution` | Grants permission to update an existing Amazon Lightsail content delivery network (CDN) distribution or its configuration | Write | Distribution\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:UpdateDistributionBundle` | Grants permission to update the bundle of your Amazon Lightsail content delivery network (CDN) distribution | Write | Distribution\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:UpdateDomainEntry` | Grants permission to update a domain recordset after it is created | Write | Domain\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:UpdateInstanceMetadataOptions` | Grants permission to update metadata options for an instance | Write | Instance\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:UpdateLoadBalancerAttribute` | Grants permission to update a load balancer attribute, such as the health check path and session stickiness | Write | LoadBalancer\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:UpdateRelationalDatabase` | Grants permission to update a relational database | Write | RelationalDatabase\* | `aws:ResourceTag/${TagKey}` |
| `lightsail:UpdateRelationalDatabaseParameters` | Grants permission to update the parameters of a relational database | Write | RelationalDatabase\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `Alarm` | `arn:${Partition}:lightsail:${Region}:${Account}:Alarm/${Id}` | `aws:ResourceTag/${TagKey}` |
| `Bucket` | `arn:${Partition}:lightsail:${Region}:${Account}:Bucket/${Id}` | `aws:ResourceTag/${TagKey}` |
| `Certificate` | `arn:${Partition}:lightsail:${Region}:${Account}:Certificate/${Id}` | `aws:ResourceTag/${TagKey}` |
| `CloudFormationStackRecord` | `arn:${Partition}:lightsail:${Region}:${Account}:CloudFormationStackRecord/${Id}` | not listed |
| `ContactMethod` | `arn:${Partition}:lightsail:${Region}:${Account}:ContactMethod/${Id}` | `aws:ResourceTag/${TagKey}` |
| `ContainerService` | `arn:${Partition}:lightsail:${Region}:${Account}:ContainerService/${Id}` | `aws:ResourceTag/${TagKey}` |
| `Disk` | `arn:${Partition}:lightsail:${Region}:${Account}:Disk/${Id}` | `aws:ResourceTag/${TagKey}` |
| `DiskSnapshot` | `arn:${Partition}:lightsail:${Region}:${Account}:DiskSnapshot/${Id}` | `aws:ResourceTag/${TagKey}` |
| `Distribution` | `arn:${Partition}:lightsail:${Region}:${Account}:Distribution/${Id}` | `aws:ResourceTag/${TagKey}` |
| `Domain` | `arn:${Partition}:lightsail:${Region}:${Account}:Domain/${Id}` | `aws:ResourceTag/${TagKey}` |
| `ExportSnapshotRecord` | `arn:${Partition}:lightsail:${Region}:${Account}:ExportSnapshotRecord/${Id}` | not listed |
| `Instance` | `arn:${Partition}:lightsail:${Region}:${Account}:Instance/${Id}` | `aws:ResourceTag/${TagKey}` |
| `InstanceSnapshot` | `arn:${Partition}:lightsail:${Region}:${Account}:InstanceSnapshot/${Id}` | `aws:ResourceTag/${TagKey}` |
| `KeyPair` | `arn:${Partition}:lightsail:${Region}:${Account}:KeyPair/${Id}` | `aws:ResourceTag/${TagKey}` |
| `LoadBalancer` | `arn:${Partition}:lightsail:${Region}:${Account}:LoadBalancer/${Id}` | `aws:ResourceTag/${TagKey}` |
| `RelationalDatabase` | `arn:${Partition}:lightsail:${Region}:${Account}:RelationalDatabase/${Id}` | `aws:ResourceTag/${TagKey}` |
| `RelationalDatabaseSnapshot` | `arn:${Partition}:lightsail:${Region}:${Account}:RelationalDatabaseSnapshot/${Id}` | `aws:ResourceTag/${TagKey}` |
| `StaticIp` | `arn:${Partition}:lightsail:${Region}:${Account}:StaticIp/${Id}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag key and value pair that is allowed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key and value pair of a resource | String |
| `aws:TagKeys` | Filters access by a list of tag keys that are allowed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AllocateStaticIp` | not listed | `lightsail:AllocateStaticIp` |
| `AttachCertificateToDistribution` | not listed | `lightsail:AttachCertificateToDistribution` |
| `AttachDisk` | not listed | `lightsail:AttachDisk` |
| `AttachInstancesToLoadBalancer` | not listed | `lightsail:AttachInstancesToLoadBalancer` |
| `AttachLoadBalancerTlsCertificate` | not listed | `lightsail:AttachLoadBalancerTlsCertificate` |
| `AttachStaticIp` | not listed | `lightsail:AttachStaticIp` |
| `CloseInstancePublicPorts` | not listed | `lightsail:CloseInstancePublicPorts` |
| `CopySnapshot` | not listed | `lightsail:CopySnapshot` |
| `CreateBucket` | not listed | `lightsail:CreateBucket`, `lightsail:TagResource` |
| `CreateBucketAccessKey` | not listed | `lightsail:CreateBucketAccessKey` |
| `CreateCertificate` | not listed | `lightsail:CreateCertificate`, `lightsail:TagResource` |
| `CreateCloudFormationStack` | not listed | `lightsail:CreateCloudFormationStack` |
| `CreateContactMethod` | not listed | `lightsail:CreateContactMethod`, `lightsail:TagResource` |
| `CreateContainerService` | not listed | `lightsail:CreateContainerService`, `lightsail:TagResource` |
| `CreateContainerServiceDeployment` | not listed | `lightsail:CreateContainerServiceDeployment` |
| `CreateContainerServiceRegistryLogin` | not listed | `lightsail:CreateContainerServiceRegistryLogin` |
| `CreateDisk` | not listed | `lightsail:CreateDisk`, `lightsail:TagResource` |
| `CreateDiskFromSnapshot` | not listed | `lightsail:CreateDiskFromSnapshot`, `lightsail:TagResource` |
| `CreateDiskSnapshot` | not listed | `lightsail:CreateDiskSnapshot`, `lightsail:TagResource` |
| `CreateDistribution` | not listed | `lightsail:AttachCertificateToDistribution`, `lightsail:CreateDistribution`, `lightsail:TagResource` |
| `CreateDomain` | not listed | `lightsail:CreateDomain`, `lightsail:TagResource` |
| `CreateDomainEntry` | not listed | `lightsail:CreateDomainEntry` |
| `CreateGUISessionAccessDetails` | not listed | `lightsail:CreateGUISessionAccessDetails` |
| `CreateInstanceSnapshot` | not listed | `lightsail:CreateInstanceSnapshot`, `lightsail:TagResource` |
| `CreateInstances` | not listed | `lightsail:CreateInstances`, `lightsail:TagResource` |
| `CreateInstancesFromSnapshot` | not listed | `lightsail:CreateInstancesFromSnapshot`, `lightsail:TagResource` |
| `CreateKeyPair` | not listed | `lightsail:CreateKeyPair`, `lightsail:TagResource` |
| `CreateLoadBalancer` | not listed | `lightsail:CreateLoadBalancer`, `lightsail:TagResource` |
| `CreateLoadBalancerTlsCertificate` | not listed | `lightsail:CreateLoadBalancerTlsCertificate` |
| `CreateRelationalDatabase` | not listed | `lightsail:CreateRelationalDatabase`, `lightsail:TagResource` |
| `CreateRelationalDatabaseFromSnapshot` | not listed | `lightsail:CreateRelationalDatabaseFromSnapshot`, `lightsail:TagResource` |
| `CreateRelationalDatabaseSnapshot` | not listed | `lightsail:CreateRelationalDatabaseSnapshot`, `lightsail:TagResource` |
| `CreateSubdomain` | not listed | `lightsail:TagResource` |
| `DeleteAlarm` | not listed | `lightsail:DeleteAlarm` |
| `DeleteAutoSnapshot` | not listed | `lightsail:DeleteAutoSnapshot` |
| `DeleteBucket` | not listed | `lightsail:DeleteBucket` |
| `DeleteBucketAccessKey` | not listed | `lightsail:DeleteBucketAccessKey` |
| `DeleteCertificate` | not listed | `lightsail:DeleteCertificate` |
| `DeleteContactMethod` | not listed | `lightsail:DeleteContactMethod` |
| `DeleteContainerImage` | not listed | `lightsail:DeleteContainerImage` |
| `DeleteContainerService` | not listed | `lightsail:DeleteContainerService` |
| `DeleteDisk` | not listed | `lightsail:DeleteDisk` |
| `DeleteDiskSnapshot` | not listed | `lightsail:DeleteDiskSnapshot` |
| `DeleteDistribution` | not listed | `lightsail:DeleteDistribution` |
| `DeleteDomain` | not listed | `lightsail:DeleteDomain` |
| `DeleteDomainEntry` | not listed | `lightsail:DeleteDomainEntry` |
| `DeleteInstance` | not listed | `lightsail:DeleteInstance` |
| `DeleteInstanceSnapshot` | not listed | `lightsail:DeleteInstanceSnapshot` |
| `DeleteKeyPair` | not listed | `lightsail:DeleteKeyPair` |
| `DeleteKnownHostKeys` | not listed | `lightsail:DeleteKnownHostKeys` |
| `DeleteLoadBalancer` | not listed | `lightsail:DeleteLoadBalancer` |
| `DeleteLoadBalancerTlsCertificate` | not listed | `lightsail:DeleteLoadBalancerTlsCertificate` |
| `DeleteRelationalDatabase` | not listed | `lightsail:DeleteRelationalDatabase` |
| `DeleteRelationalDatabaseSnapshot` | not listed | `lightsail:DeleteRelationalDatabaseSnapshot` |
| `DetachCertificateFromDistribution` | not listed | `lightsail:DetachCertificateFromDistribution` |
| `DetachDisk` | not listed | `lightsail:DetachDisk` |
| `DetachInstancesFromLoadBalancer` | not listed | `lightsail:DetachInstancesFromLoadBalancer` |
| `DetachStaticIp` | not listed | `lightsail:DetachStaticIp` |
| `DisableAddOn` | not listed | `lightsail:DisableAddOn` |
| `DownloadDefaultKeyPair` | not listed | `lightsail:DownloadDefaultKeyPair` |
| `EnableAddOn` | not listed | `lightsail:EnableAddOn` |
| `ExportSnapshot` | not listed | `lightsail:ExportSnapshot` |
| `GetActiveNames` | not listed | `lightsail:GetActiveNames` |
| `GetAlarms` | not listed | `lightsail:GetAlarms` |
| `GetAutoSnapshots` | not listed | `lightsail:GetAutoSnapshots` |
| `GetBlueprints` | not listed | `lightsail:GetBlueprints` |
| `GetBucketAccessKeys` | not listed | `lightsail:GetBucketAccessKeys` |
| `GetBucketBundles` | not listed | `lightsail:GetBucketBundles` |
| `GetBucketMetricData` | not listed | `lightsail:GetBucketMetricData` |
| `GetBuckets` | not listed | `lightsail:GetBuckets` |
| `GetBundles` | not listed | `lightsail:GetBundles` |
| `GetCertificates` | not listed | `lightsail:GetCertificates` |
| `GetCloudFormationStackRecords` | not listed | `lightsail:GetCloudFormationStackRecords` |
| `GetContactMethods` | not listed | `lightsail:GetContactMethods` |
| `GetContainerAPIMetadata` | not listed | `lightsail:GetContainerAPIMetadata` |
| `GetContainerImages` | not listed | `lightsail:GetContainerImages` |
| `GetContainerLog` | not listed | `lightsail:GetContainerLog` |
| `GetContainerServiceDeployments` | not listed | `lightsail:GetContainerServiceDeployments` |
| `GetContainerServiceMetricData` | not listed | `lightsail:GetContainerServiceMetricData` |
| `GetContainerServicePowers` | not listed | `lightsail:GetContainerServicePowers` |
| `GetContainerServices` | not listed | `lightsail:GetContainerServices` |
| `GetCostEstimate` | not listed | `lightsail:GetCostEstimate` |
| `GetDisk` | not listed | `lightsail:GetDisk` |
| `GetDiskSnapshot` | not listed | `lightsail:GetDiskSnapshot` |
| `GetDiskSnapshots` | not listed | `lightsail:GetDiskSnapshots` |
| `GetDisks` | not listed | `lightsail:GetDisks` |
| `GetDistributionBundles` | not listed | `lightsail:GetDistributionBundles` |
| `GetDistributionLatestCacheReset` | not listed | `lightsail:GetDistributionLatestCacheReset` |
| `GetDistributionMetricData` | not listed | `lightsail:GetDistributionMetricData` |
| `GetDistributions` | not listed | `lightsail:GetDistributions` |
| `GetDomain` | not listed | `lightsail:GetDomain` |
| `GetDomains` | not listed | `lightsail:GetDomains` |
| `GetExportSnapshotRecords` | not listed | `lightsail:GetExportSnapshotRecords` |
| `GetInstance` | not listed | `lightsail:GetInstance` |
| `GetInstanceAccessDetails` | not listed | `lightsail:GetInstanceAccessDetails` |
| `GetInstanceMetricData` | not listed | `lightsail:GetInstanceMetricData` |
| `GetInstancePortStates` | not listed | `lightsail:GetInstancePortStates` |
| `GetInstanceSnapshot` | not listed | `lightsail:GetInstanceSnapshot` |
| `GetInstanceSnapshots` | not listed | `lightsail:GetInstanceSnapshots` |
| `GetInstanceState` | not listed | `lightsail:GetInstanceState` |
| `GetInstances` | not listed | `lightsail:GetInstances` |
| `GetKeyPair` | not listed | `lightsail:GetKeyPair` |
| `GetKeyPairs` | not listed | `lightsail:GetKeyPairs` |
| `GetLoadBalancer` | not listed | `lightsail:GetLoadBalancer` |
| `GetLoadBalancerMetricData` | not listed | `lightsail:GetLoadBalancerMetricData` |
| `GetLoadBalancerTlsCertificates` | not listed | `lightsail:GetLoadBalancerTlsCertificates` |
| `GetLoadBalancerTlsPolicies` | not listed | `lightsail:GetLoadBalancerTlsPolicies` |
| `GetLoadBalancers` | not listed | `lightsail:GetLoadBalancers` |
| `GetOperation` | not listed | `lightsail:GetOperation` |
| `GetOperations` | not listed | `lightsail:GetOperations` |
| `GetOperationsForResource` | not listed | `lightsail:GetOperationsForResource` |
| `GetRegions` | not listed | `lightsail:GetRegions` |
| `GetRelationalDatabase` | not listed | `lightsail:GetRelationalDatabase` |
| `GetRelationalDatabaseBlueprints` | not listed | `lightsail:GetRelationalDatabaseBlueprints` |
| `GetRelationalDatabaseBundles` | not listed | `lightsail:GetRelationalDatabaseBundles` |
| `GetRelationalDatabaseEvents` | not listed | `lightsail:GetRelationalDatabaseEvents` |
| `GetRelationalDatabaseLogEvents` | not listed | `lightsail:GetRelationalDatabaseLogEvents` |
| `GetRelationalDatabaseLogStreams` | not listed | `lightsail:GetRelationalDatabaseLogStreams` |
| `GetRelationalDatabaseMasterUserPassword` | not listed | `lightsail:GetRelationalDatabaseMasterUserPassword` |
| `GetRelationalDatabaseMetricData` | not listed | `lightsail:GetRelationalDatabaseMetricData` |
| `GetRelationalDatabaseParameters` | not listed | `lightsail:GetRelationalDatabaseParameters` |
| `GetRelationalDatabaseSnapshot` | not listed | `lightsail:GetRelationalDatabaseSnapshot` |
| `GetRelationalDatabaseSnapshots` | not listed | `lightsail:GetRelationalDatabaseSnapshots` |
| `GetRelationalDatabases` | not listed | `lightsail:GetRelationalDatabases` |
| `GetSetupHistory` | not listed | `lightsail:GetSetupHistory` |
| `GetStaticIp` | not listed | `lightsail:GetStaticIp` |
| `GetStaticIps` | not listed | `lightsail:GetStaticIps` |
| `ImportKeyPair` | not listed | `lightsail:ImportKeyPair` |
| `IsVpcPeered` | not listed | `lightsail:IsVpcPeered` |
| `OpenInstancePublicPorts` | not listed | `lightsail:OpenInstancePublicPorts` |
| `PeerVpc` | not listed | `lightsail:PeerVpc` |
| `PutAlarm` | not listed | `lightsail:PutAlarm`, `lightsail:TagResource` |
| `PutInstancePublicPorts` | not listed | `lightsail:PutInstancePublicPorts` |
| `RebootInstance` | not listed | `lightsail:RebootInstance` |
| `RebootRelationalDatabase` | not listed | `lightsail:RebootRelationalDatabase` |
| `RegisterContainerImage` | not listed | `lightsail:RegisterContainerImage` |
| `ReleaseStaticIp` | not listed | `lightsail:ReleaseStaticIp` |
| `ResetDistributionCache` | not listed | `lightsail:ResetDistributionCache` |
| `SendContactMethodVerification` | not listed | `lightsail:SendContactMethodVerification` |
| `SetIpAddressType` | not listed | `lightsail:SetIpAddressType` |
| `SetResourceAccessForBucket` | not listed | `lightsail:SetResourceAccessForBucket` |
| `SetupInstanceHttps` | not listed | `lightsail:SetupInstanceHttps` |
| `StartGUISession` | not listed | `lightsail:StartGUISession` |
| `StartInstance` | not listed | `lightsail:StartInstance` |
| `StartRelationalDatabase` | not listed | `lightsail:StartRelationalDatabase` |
| `StopGUISession` | not listed | `lightsail:StopGUISession` |
| `StopInstance` | not listed | `lightsail:StopInstance` |
| `StopRelationalDatabase` | not listed | `lightsail:StopRelationalDatabase` |
| `TagResource` | not listed | `lightsail:TagResource` |
| `TestAlarm` | not listed | `lightsail:TestAlarm` |
| `UnpeerVpc` | not listed | `lightsail:UnpeerVpc` |
| `UntagResource` | not listed | `lightsail:UntagResource` |
| `UpdateBucket` | not listed | `lightsail:UpdateBucket` |
| `UpdateBucketBundle` | not listed | `lightsail:UpdateBucketBundle` |
| `UpdateContainerService` | not listed | `lightsail:UpdateContainerService` |
| `UpdateDistribution` | not listed | `lightsail:UpdateDistribution` |
| `UpdateDistributionBundle` | not listed | `lightsail:UpdateDistributionBundle` |
| `UpdateDomainEntry` | not listed | `lightsail:UpdateDomainEntry` |
| `UpdateInstanceMetadataOptions` | not listed | `lightsail:UpdateInstanceMetadataOptions` |
| `UpdateLoadBalancerAttribute` | not listed | `lightsail:UpdateLoadBalancerAttribute` |
| `UpdateRelationalDatabase` | not listed | `lightsail:UpdateRelationalDatabase` |
| `UpdateRelationalDatabaseParameters` | not listed | `lightsail:UpdateRelationalDatabaseParameters` |
| `UpdateSubdomainAssociation` | not listed | `lightsail:AttachCertificateToDistribution`, `lightsail:DetachCertificateFromDistribution` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lightsail.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/lightsail/latest/userguide/security_iam_resource-based-policy-examples.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/lightsail/latest/userguide/security_iam_resource-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 120-193 the Markdown twin wraps 3 placeholder values of the policy example in double curly braces (for example `{{us-east-2}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
