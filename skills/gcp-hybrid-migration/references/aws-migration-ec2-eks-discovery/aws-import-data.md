---
source: https://docs.cloud.google.com/migration-center/docs/aws-import-data
---

# Import AWS data into Migration Center

Preview. Migration Center imports asset, performance and usage data from AWS by running an AWS discovery in the Console. The collected information is imported automatically for assessment. This product or feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA features are available "as is" and might have limited support.

## Signature / Usage

### Before you begin

1. Enable the Cloud Run Admin API on the project.
2. Have an AWS access key ID and secret access key.
3. Create a Secret Manager secret for the AWS secret access key.
4. Create a dedicated service account to run the AWS discovery.
5. Grant the service account `migrationcenter.admin` (listed as a permission in the source) and Secret Manager Secret Accessor (`roles/secretmanager.secretAccessor`).

### Run AWS discovery

In the Console: Data import, then Add data, then AWS discovery. Enter the AWS access key ID (field "AWS account ID"), the secret access key ("AWS account secret"), optionally an AWS region (all enabled regions if empty), then Start AWS discovery. View the results on the Assets page and click Refresh.

Snippet taken from https://docs.cloud.google.com/migrate/containers/docs/mcdc-aws-collection-tutorial (the same discovery from the `mcdc` CLI):

```bash
./mcdc discover aws -r REGION
```

## Options / Props

### Supported services

| Level | Services |
|-------|----------|
| Supported | Amazon EC2, Amazon RDS (Microsoft SQL Server, MySQL, PostgreSQL) |
| Preview | CloudFront, DynamoDB, ECS, EFS, EKS, Redshift, Route53, S3, VPC, API Gateway, ALB, AppSync, Lambda, Batch, ECR, EC2 Auto Scaling, EBS, VPC Internet Gateway, VPC NAT Gateway, SNS, Athena workgroups, Data Firehose, ElastiCache, EMR, Kinesis Data Streams, Glue, EIP, ELB, ENI |

### Data collected

| Asset type | Data collected |
|---|---|
| Amazon EC2 | Instance details (ID, type, state), owner discount ID, instance type details (CPU, memory), tags, operating system information (from SSM), block device mappings and volume details, performance metrics (CPU utilization, network I/O, disk I/O) |
| Amazon RDS | Database instance details (identifier, class, status), engine and engine version, allocated storage, tags, performance metrics (CPU utilization, network throughput, IOPS, free storage), performance insights (free memory) |
| Amazon S3 | Bucket details (name, ARN, region, creation date), tags, versioning status, lifecycle rules, performance metrics (bucket size by storage class, number of objects) |
| Amazon EKS | Per cluster: details (name, ARN, version, status, endpoint), tags, role ARN, VPC configuration, logging configuration, launch types (EC2 or Fargate). Per managed node group: details (name, ARN, AMI type, instance types, disk size), scaling configuration (min, max, selected size), associated auto scaling groups. Per Fargate profile: details (name, pod execution role ARN), subnets, selectors (namespace, labels) |
| Amazon ECS | Per cluster: details (name, ARN, status), tags, number of services and tasks, registered container instances. Per service: details (name, ARN, launch type), task definition, scheduling strategy, deployment configuration, load balancer information. Per task: details (ARN, last status, selected status), CPU and memory, container information |
| Amazon Elastic Load Balancing (ELB) | Per load balancer (version 1 and 2): details (name, ARN/ID, DNS name, type, scheme), tags, VPC and availability zones, listeners and rules, target groups and target health, instance health (classic ELBs) |
| Amazon Lambda | Per function: configuration (name, ARN, runtime, role, handler, timeout), tags, memory size and ephemeral storage, package type and code size, architectures, layers, environment variables, tracing configuration, event source mappings, concurrency settings |
| Amazon CloudFront | Per distribution: details (ID, ARN, domain name, status, enabled), tags, aliases (CNAMEs), origins and origin groups, cache behaviors, price class, HTTP version, IPv6 enabled |
| Amazon EFS | Per file system: details (ID, ARN, name, creation time), tags, total size (standard and infrequent access), performance and throughput mode, encryption status, lifecycle policies, backup policy, replication configurations, mount targets and access points |
| Amazon Redshift | Per provisioned cluster: details (identifier, ARN, status, version), tags, node type and count, database name, VPC and IAM roles, encryption status, snapshot and aqua configuration. Per serverless workgroup: details (name, ARN, status, base RPU), tags, namespace information (database name, IAM roles, KMS key), VPC endpoint, snapshot copy configurations |
| Amazon VPC | Per VPC: details (ID, ARN, state, CIDR block, tenancy), tags, DHCP options ID, associated subnets, associated network ACLs |
| Amazon DynamoDB | Table details (name, ARN, creation time, status, size bytes, item count, class), tags, billing mode, provisioned throughput, streams information, replicas, continuous backups and point-in-time recovery status |
| Amazon NAT Gateway | Details (ID, ARN, creation time, state), tags, VPC ID and Subnet ID, connectivity type, associated addresses |
| Amazon Route53 | Hosted Zone details (name, ID, ARN, private zone, comment, record set count), tags, caller reference, linked service, name servers, VPC associations, resource record sets |
| Amazon ECR | Repository details (Name, ARN, Registry ID, URL), tags, image scanning configuration, encryption configuration (type, KMS key), image tag mutability settings |
| Elastic IP Address (EIP) | Allocation and Association IDs, tags, public and private IP addresses, domain (VPC or Standard), associated instance and network interface IDs, public and private DNS names, network border group and IP pools |
| Elastic Network Interface (ENI) | Interface details (ID, ARN, type, description, status), tags, VPC and Subnet IDs, MAC address and private IP addresses, associated Security Groups, IPv6 addresses and primary IPv6 status, attachment details (ID, device index, instance ID), source or destination check status |
| Amazon Elastic Block Store (EBS) | Volume details (ID, ARN, type, size, status), tags, Availability Zone, encryption status and KMS key ID, performance metrics (IOPS, throughput), snapshot ID and create time, multi-attach and channel information |
| Amazon EC2 Auto Scaling | Group details (Name, ARN, status), tags (including propagation settings), scaling configuration (min, max, size), VPC Zone identifiers and availability zones, launch template and mixed instances policy, health check configuration (type, grace period), associated load balancers and target groups, termination policies and suspended processes, warm pool configuration |
| Amazon Batch | Compute Environment details (Name, ARN, type, state, status), tags, ECS Cluster and Service Role ARNs, compute resources (instance types, allocation strategy, vCPU limits), network configuration (subnets, security groups), EC2 configuration and launch templates, EKS configuration and update policies |
| Amazon AppSync | API details (ID, name, ARN, type, visibility), tags, authentication configuration (type, additional providers), Lambda authorizer and user pool configurations, logging and tracing (X-ray) settings, limits (query depth, resolver count), endpoint URIs |
| Amazon Simple Notification Service (SNS) | Topic details (name, ARN, display name, owner), tags, attributes (policy, delivery policy), encryption (KMS Key ID), FIFO topic and deduplication status, feedback configuration for various protocols (Lambda, SQS, and HTTP), tracing configuration |
| Amazon API Gateway | Rest API details (ID, name, ARN, description), tags, endpoint configuration (types, VPC endpoints), API key source and binary media types, execution ARN and root resource ID, compression settings and policy |
| Amazon Internet Gateway | Gateway details (ID, ARN, Owner ID), tags, associated VPC ID |
| Amazon Application Load Balancer (ALB) | Load balancer details (name, ARN, scheme, status), tags, VPC and Subnet mappings, associated Security Groups, DNS Name and canonical Hosted Zone ID, IP Address Type (IPv4, dualstack), attributes (idle timeout, deletion protection, HTTP/2 settings), access and connection logging configuration, Web Application Firewall (WAF) and routing behaviors |
| Amazon Athena workgroups | Workgroup details (name, ARN, description, state), tags, configuration (query result S3 bucket and expected owner, query result encryption configuration (option, KMS key ARN), engine version (selected, effective), workgroup settings (bytes scanned cutoff, enforce workgroup configuration, requester pays, publish CloudWatch metrics)) |
| Amazon ElastiCache | Cluster details (ID, ARN, engine, version, node type, status), tags, number of cache nodes, port and configuration endpoint, subnet group and parameter group names, security groups, maintenance and snapshot windows, snapshot retention limit, network type, transit encryption status, log delivery configuration (destination, log type, format), notification topic ARN, replication group ID |
| Amazon Elastic MapReduce (EMR) | Cluster details (ID, ARN, name, state, release label), tags, primary public DNS, service and Auto Scaling roles, log URI, applications installed, Kerberos attributes (realm, domain join info), placement groups (instance role, strategy), EC2 attributes (key name, subnet ID, security groups, instance profile), step concurrency level, primary and core instance group configurations (instance type, count, bid price, EBS volume details) |
| Amazon Data Firehose | Delivery stream details (name, ARN, region, version ID), tags, destination type and configuration details (S3, Redshift, Elasticsearch, Splunk, HTTP, Snowflake), server-side encryption configuration (status, key ARN, key type), Kinesis Stream source configuration (Kinesis stream ARN, role ARN) |
| AWS Glue | Job details (name, ARN, description, role ARN, Glue version, job mode), tags, command configuration (command name, script location, python version, runtime), execution characteristics (max capacity, max retries, timeout, worker type, number of workers, execution class, max concurrent runs), security configuration, maintenance window and job run queuing status, connections used by the job, default arguments and non-overridable arguments, notification properties (notify delay after), source control details (provider, repository, owner, branch, folder, last commit ID, auth strategy) |
| Amazon Kinesis Data Streams (KDS) | Stream details (name, ARN), tags, stream mode (ON_DEMAND or PROVISIONED), shard count, retention period (in hours), encryption type (KMS or NONE) and KMS key ID, shard-level metrics enabled for enhanced monitoring, warm throughput, maximum record size |

Metrics cover the last 30 days, except database memory usage: AWS keeps only up to 7 days by default, so only the last 7 days are collected.

## Notes

- Preview feature (Pre-GA Offerings Terms).
- The source has no code; the block above is borrowed. It also shows only Console steps.
- Secrets: keep the AWS secret access key in Secret Manager; the service account reads it through `roles/secretmanager.secretAccessor`.
- Source: https://docs.cloud.google.com/migration-center/docs/aws-import-data (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/migrate/containers/docs/mcdc-aws-collection-tutorial
- Distance line: `gcp-security` holds Secret Manager; `gcp-foundation` holds service accounts and IAM.

## Related

- [discover-aws-assets.md](./discover-aws-assets.md)
- [mcdc-aws-collection-tutorial.md](./mcdc-aws-collection-tutorial.md)
