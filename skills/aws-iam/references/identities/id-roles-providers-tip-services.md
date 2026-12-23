---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_services.html
---

# AWS services that support TIP

## Signature / Usage

The following AWS services have confirmed support for recording trusted identity propagation (TIP) context in AWS CloudTrail.

**Preview release**  
Agent and workload identity is in preview release for AWS Identity and Access Management (IAM) and is subject to change.

This list covers services that record TIP context from IAM federation. For the AWS services that attest agents and workloads and deliver agent and workload identities, see [Use agent and workload identity with AWS services](https://docs.aws.amazon.com/IAM/latest/UserGuide/workload-identity-use-aws-services.html).

For CloudTrail event fields, request paths, recipient accounts, safeguards, and logging examples, see [Logging TIP activity with AWS CloudTrail](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_cloudtrail.html).

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_cloudtrail.html

```json
{
  "eventSource": "sts.amazonaws.com",
  "eventName": "AssumeRoleWithSAML",
  "recipientAccountId": "111122223333",
  "userIdentity": {
    "onBehalfOf": {
      "subject": "user@example.com",
      "subjectType": "user",
      "issuer": "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef",
      "federatedProviderArn": "arn:aws:iam::111122223333:saml-provider/ExampleProvider"
    },
    "transactionContext": {
      "IdentityProvider": {
        "department": "Engineering"
      }
    }
  }
}
```

## Options / Props

### AWS services that support TIP

| AWS service | 
| --- | 
| Account access manager | 
| Agent Registry | 
| Amazon AI Operations | 
| Amazon AppFlow | 
| Amazon AppIntegrations | 
| Amazon Application Recovery Controller - Zonal Shift | 
| Amazon AppStream 2.0 | 
| Amazon ARC Region Switch | 
| Amazon Athena | 
| Amazon Aurora DSQL | 
| Amazon Braket | 
| Amazon CloudFront | 
| Amazon CloudWatch | 
| Amazon CloudWatch Application Insights | 
| Amazon CloudWatch Application Signals | 
| Amazon CloudWatch Internet Monitor | 
| Amazon CloudWatch Network Synthetic Monitor | 
| Amazon CloudWatch Observability Access Manager | 
| Amazon CloudWatch Observability Admin Service | 
| Amazon CloudWatch Synthetics | 
| Amazon CodeGuru Profiler | 
| Amazon CodeGuru Reviewer | 
| Amazon CodeGuru Security | 
| Amazon CodeWhisperer | 
| Amazon Cognito user pools | 
| Amazon Comprehend | 
| Amazon Connect Customer | 
| Amazon Connect Customer Cases | 
| Amazon Connect Customer Customer Profiles | 
| Amazon Connect Customer Outbound Campaigns | 
| Amazon Connect Health | 
| Amazon Data Lifecycle Manager | 
| Amazon DataZone | 
| Amazon Detective | 
| Amazon DevOps Guru | 
| Amazon DocumentDB Elastic Clusters | 
| Amazon DynamoDB | 
| Amazon EC2 Auto Scaling | 
| Amazon EC2 Instance Connect | 
| Amazon Elastic Block Store (Amazon EBS) | 
| Amazon Elastic Container Registry (Amazon ECR) | 
| Amazon Elastic Container Service (Amazon ECS) | 
| Amazon Elastic File System (Amazon EFS) | 
| Amazon Elastic Kubernetes Service (Amazon EKS) | 
| Amazon Elastic VMware Service | 
| Amazon EMR | 
| Amazon EMR on EKS | 
| Amazon EMR Serverless | 
| Amazon EventBridge | 
| Amazon EventBridge Pipes | 
| Amazon EventBridge Scheduler | 
| Amazon EventBridge Schemas | 
| Amazon GameLift Streams | 
| Amazon Glacier | 
| Amazon GuardDuty | 
| Amazon Inspector | 
| Amazon InspectorScan | 
| Amazon Interactive Video Service | 
| Amazon Interactive Video Service Chat | 
| Amazon Kinesis Video Streams | 
| Amazon Lightsail | 
| Amazon Location Service Maps | 
| Amazon Location Service Routes | 
| Amazon Macie | 
| Amazon Managed Blockchain Query | 
| Amazon Managed Grafana | 
| Amazon Managed Streaming for Apache Kafka (MSK) | 
| Amazon Managed Streaming for Kafka Connect | 
| Amazon Managed Workflows for Apache Airflow | 
| Amazon MQ | 
| Amazon Neptune Analytics | 
| Amazon OpenSearch Ingestion | 
| Amazon OpenSearch Serverless | 
| Amazon OpenSearch Service | 
| Amazon Pinpoint | 
| Amazon Polly | 
| Amazon Q Business | 
| Amazon Q Developer in chat applications | 
| Amazon Q in Connect | 
| Amazon RDS Data API | 
| Amazon Redshift | 
| Amazon Redshift Data API | 
| Amazon Redshift Serverless | 
| Amazon Rekognition | 
| Amazon Route 53 | 
| Amazon Route 53 Domains | 
| Amazon Route 53 Profiles | 
| Amazon Route 53 Recovery Control Config | 
| Amazon Route 53 Recovery Readiness | 
| Amazon S3 Express | 
| Amazon S3 Tables | 
| Amazon S3 Vectors | 
| Amazon SageMaker AI geospatial capabilities | 
| Amazon SageMaker Unified Studio | 
| Amazon Security Lake | 
| Amazon Simple Notification Service (Amazon SNS) | 
| Amazon Simple Storage Service (Amazon S3) | 
| Amazon Simple Workflow Service (Amazon SWF) | 
| Amazon Timestream Influxdb | 
| Amazon VPC Lattice | 
| Amazon WorkMail | 
| Amazon WorkSpaces | 
| Amazon WorkSpaces Secure Browser | 
| Amazon WorkSpaces Thin Client | 
| Application Auto Scaling | 
| AWS Account Management | 
| AWS Amplify | 
| AWS Amplify Admin | 
| AWS Amplify UI Builder | 
| AWS App Runner | 
| AWS AppSync | 
| AWS Artifact | 
| AWS Audit Manager | 
| AWS Auto Scaling | 
| AWS B2B Data Interchange | 
| AWS Backup Gateway | 
| AWS Backup Search | 
| AWS Batch | 
| AWS Billing and Cost Management | 
| AWS Billing and Cost Management Dashboards | 
| AWS Billing and Cost Management Data Exports | 
| AWS Billing and Cost Management Pricing Calculator | 
| AWS Billing and Cost Management Recommended Actions | 
| AWS Billing Conductor | 
| AWS Budget Service | 
| AWS Certificate Manager (ACM) | 
| AWS Clean Rooms | 
| AWS Clean Rooms ML | 
| AWS Cloud Map | 
| AWS Cloud9 | 
| AWS CloudTrail | 
| AWS CloudTrail Data | 
| AWS CodeBuild | 
| AWS CodeCommit | 
| AWS CodeStar Notifications | 
| AWS Context | 
| AWS Control Catalog | 
| AWS Control Tower | 
| AWS Cost and Usage Report | 
| AWS Cost Explorer | 
| AWS Data Exchange | 
| AWS DataSync | 
| AWS Deadline Cloud | 
| AWS Direct Connect | 
| AWS Directory Service | 
| AWS Directory Service Data | 
| AWS Elastic Disaster Recovery | 
| AWS Elastic Load Balancing | 
| AWS Elemental MediaConnect | 
| AWS Elemental MediaConvert | 
| AWS Elemental MediaLive | 
| AWS Elemental MediaPackage | 
| AWS Elemental MediaPackage V2 | 
| AWS Elemental MediaPackage VOD | 
| AWS Elemental MediaTailor | 
| AWS End User Messaging Social | 
| AWS Entity Resolution | 
| AWS Fault Injection Service | 
| AWS Free Tier | 
| AWS Global Accelerator | 
| AWS Glue | 
| AWS Glue DataBrew | 
| AWS Ground Station | 
| AWS Health APIs And Notifications | 
| AWS HealthImaging | 
| AWS HealthLake | 
| AWS HealthOmics | 
| AWS IAM Identity Center | 
| AWS Identity and Access Management (IAM) | 
| AWS Identity and Access Management and Access Analyzer | 
| AWS Identity and Access Management Roles Anywhere | 
| AWS Invoicing | 
| AWS IoT Core Device Advisor | 
| AWS IoT FleetWise | 
| AWS IoT Managed Integrations Service | 
| AWS IoT SiteWise | 
| AWS IoT TwinMaker | 
| AWS IoT Wireless | 
| AWS Key Management Service (AWS KMS) | 
| AWS Lake Formation | 
| AWS Lambda | 
| AWS Launch Wizard | 
| AWS License Manager Linux Subscriptions Manager | 
| AWS License Manager User Subscriptions | 
| AWS Mainframe Modernization | 
| AWS Migration Hub Orchestrator | 
| AWS Migration Hub Refactor Spaces | 
| AWS Migration Hub Strategy Recommendations | 
| AWS Network Firewall | 
| AWS Network Manager | 
| AWS Organizations | 
| AWS Outposts | 
| AWS Parallel Computing Service | 
| AWS Partner Central Selling | 
| AWS Performance Insights | 
| AWS Price List | 
| AWS Private CA Connector for Active Directory | 
| AWS Private CA Connector for SCEP | 
| AWS Proton | 
| AWS Quick | 
| AWS re:Post Private | 
| AWS Resilience Hub | 
| AWS Resource Access Manager (AWS RAM) | 
| AWS Resource Explorer | 
| AWS Resource Groups | 
| AWS RTB Fabric | 
| AWS Savings Plans | 
| AWS Secrets Manager | 
| AWS Security Hub CSPM | 
| AWS Security Incident Response | 
| AWS Security Token Service (AWS STS) | 
| AWS Serverless Application Repository | 
| AWS Service for managing AWS Console user experience capabilities | 
| AWS Shield | 
| AWS Signer | 
| AWS Snowball Edge Device Management | 
| AWS Step Functions | 
| AWS Storage Gateway | 
| AWS Supply Chain | 
| AWS Support | 
| AWS Support App in Slack | 
| AWS Sustainability | 
| AWS Systems Manager | 
| AWS Systems Manager for SAP | 
| AWS Systems Manager GUI Connect | 
| AWS Systems Manager Incident Manager | 
| AWS Systems Manager Quick Setup | 
| AWS Tax Settings | 
| AWS Transfer Family | 
| AWS Transform MGN | 
| AWS Trusted Advisor | 
| AWS User Notifications | 
| AWS User Notifications Contacts | 
| AWS Well-Architected Tool | 
| AWS Wickr | 
| AWS WorkSpaces Managed Instances | 
| EC2 Image Builder | 
| EKS MCP | 
| Elemental Inference | 
| IAM Identity Center Identity Store | 
| IAM Identity Center OIDC service | 
| Interconnect | 
| IoT Greengrass | 
| Lex | 
| Multi-party approval | 
| MWAA Serverless | 
| Network Flow Monitor | 
| Network Security Manager | 
| Nova Act | 
| Oracle Database@AWS | 
| Pinpoint SMS Voice | 
| PricingPlanManager | 
| Route 53 Global Resolver | 
| S3 Files | 
| securityagent | 
| SES | 
| Snowball | 
| Support Authorization | 

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_services.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_services.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_cloudtrail.html (retrieved 2026-12-24): the source page has no code, so a snippet from a related page of this skill is borrowed; the page lists the AWS services that support recording TIP context in AWS CloudTrail, and the borrowed fence is a shortened CloudTrail event that records TIP context.

## Related

- [identities](./README.md)
- [Trusted identity propagation with IAM](./id-roles-providers-tip.md)
- [TIP for IAM federation](./id-roles-providers-tip-federation.md)
- [Getting started with TIP for IAM federation](./id-roles-providers-tip-federation-getting-started.md)
- [Configure TIP for an IAM identity provider](./id-roles-providers-tip-federation-configure.md)
- [Configure TIP for a SAML provider](./id-roles-providers-tip-federation-configure-saml.md)
- [Configure TIP for an OIDC provider](./id-roles-providers-tip-federation-configure-oidc.md)
- [Configure group-based access for TIP](./id-roles-providers-tip-federation-configure-group-access.md)
- [TIP context keys and runtime claims for IAM federation](./id-roles-providers-tip-federation-context-keys.md)
- [Control TIP for IAM federation with IAM policies](./id-roles-providers-tip-federation-policies.md)
- [Logging TIP activity with AWS CloudTrail](./id-roles-providers-tip-cloudtrail.md)
