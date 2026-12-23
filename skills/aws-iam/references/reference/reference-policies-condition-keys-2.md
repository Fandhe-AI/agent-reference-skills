---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html
---

# AWS global condition context keys (part 2 of 3)

## Signature / Usage

### Properties of the network

#### aws:SourceVpcArn

Use this key to verify the ARN of the VPC that a request passed through using a VPC endpoint. This key returns the ARN of the VPC to which the VPC endpoint is attached.
- **Availability** – This key is included in the request context for supported services when a request is made through a VPC endpoint. The key is not included for requests made through public service endpoints. The following services support this key:
  - AWS Amplify (prefix: [`amplify`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amplify.html))
  - Amazon API Gateway (prefix: [`apigateway`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigateway.html))
  - AWS App Runner (prefix: [`apprunner`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_apprunner.html))
  - AWS AppConfig (prefix: [`appconfig`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_appconfig.html))
  - Application Auto Scaling (prefix: [`application-autoscaling`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-autoscaling.html))
  - AWS Application Discovery Service (prefix: [`discovery`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_discovery.html))
  - Amazon AppStream (prefix: [`appstream`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_appstream.html))
  - AWS AppSync (prefix: [`appsync`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_appsync.html))
  - AWS ARC - Zonal Shift (prefix: [`arc-zonal-shift`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_arc-zonal-shift.html))
  - Amazon Athena (prefix: [`athena`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_athena.html))
  - AWS Auto Scaling (prefix: [`autoscaling-plans`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_autoscaling-plans.html))
  - AWS B2B Data Interchange (prefix: [`b2bi`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_b2bi.html))
  - AWS Backup (prefix: [`backup`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_backup.html))
  - AWS Batch (prefix: [`batch`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_batch.html))
  - Amazon Bedrock AgentCore (prefix: [`bedrock-agentcore`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock-agentcore.html))
  - Amazon Braket (prefix: [`braket`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_braket.html))
  - AWS Clean Rooms (prefix: [`cleanrooms`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cleanrooms.html))
  - AWS Clean Rooms ML (prefix: [`cleanrooms-ml`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cleanroomsml.html))
  - AWS Cloud Map (prefix: [`servicediscovery`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_servicediscovery.html))
  - AWS CloudHSM (prefix: [`cloudhsmv2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudhsm.html))
  - AWS CloudTrail (prefix: [`cloudtrail`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudtrail.html))
  - Amazon CloudWatch (prefix: [`cloudwatch`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudwatch.html))
  - Amazon CloudWatch Application Insights (prefix: [`applicationinsights`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-insights.html))
  - AWS CloudFormation (prefix: [`cloudformation`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudformation.html))
  - Amazon CloudWatch Application Signals (prefix: [`application-signals`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-signals.html))
  - Amazon CloudWatch Internet Monitor (prefix: [`internetmonitor`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_internetmonitor.html))
  - Amazon CloudWatch Logs (prefix: [`logs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_logs.html))
  - Amazon CloudWatch Observability Access Manager (prefix: [`oam`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_oam.html))
  - Amazon CloudWatch Synthetics (prefix: [`synthetics`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_synthetics.html))
  - AWS CodeArtifact (prefix: [`codeartifact`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codeartifact.html))
  - AWS CodeBuild (prefix: [`codebuild`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codebuild.html))
  - AWS CodeCommit (prefix: [`codecommit`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codecommit.html))
  - AWS CodeDeploy (prefix: [`codedeploy`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codedeploy.html))
  - Amazon CodeGuru Profiler (prefix: [`codeguru-profiler`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codeguruprofiler.html))
  - AWS CodePipeline (prefix: [`codepipeline`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codepipeline.html))
  - Amazon Cognito (prefix: [`cognito-identity`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cognito-identity.html))
  - Amazon Comprehend (prefix: [`comprehend`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_comprehend.html))
  - Amazon Comprehend Medical (prefix: [`comprehendmedical`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_comprehendmedical.html))
  - AWS Compute Optimizer (prefix: [`compute-optimizer`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_compute-optimizer.html))
  - AWS Config (prefix: [`config`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_config.html))
  - AWS Control Catalog (prefix: [`controlcatalog`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_controlcatalog.html))
  - AWS Cost Explorer (prefix: [`ce`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ce.html))
  - AWS Cost Optimization Hub (prefix: [`cost-optimization-hub`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cost-optimization-hub.html))
  - AWS Data Exchange (prefix: [`dataexchange`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_dataexchange.html))
  - Amazon Data Lifecycle Manager (prefix: [`dlm`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_dlm.html))
  - AWS Database Migration Service (prefix: [`dms`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_dms.html))
  - AWS Deadline Cloud (prefix: [`deadline`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_deadline.html))
  - Amazon Detective (prefix: [`detective`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_detective.html))
  - AWS Directory Service (prefix: [`ds`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ds.html))
  - AWS Directory Service Data (prefix: [`ds-data`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ds-data.html))
  - Amazon DynamoDB (prefix: [`dynamodb`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_dynamodb.html))
  - Amazon EC2 Auto Scaling (prefix: [`autoscaling`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_autoscaling.html))
  - Amazon EC2 Image Builder (prefix: [`imagebuilder`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_imagebuilder.html))
  - Amazon Elastic Compute Cloud (prefix: [`ec2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2.html))
  - Amazon Elastic Container Registry (prefix: [`ecr`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecr.html))
  - Amazon Elastic Container Service (prefix: [`ecs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecs.html))
  - AWS Elastic Disaster Recovery (prefix: [`drs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_drs.html))
  - Amazon Elastic File System (prefix: [`elasticfilesystem`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_efs.html))
  - Amazon Elastic Kubernetes Service (prefix: [`eks`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_eks.html))
  - Elastic Load Balancing (prefix: [`elasticloadbalancing`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb.html))
  - Amazon Elastic VMware Service (prefix: [`evs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_evs.html))
  - Amazon ElastiCache (prefix: [`elasticache`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_elasticache.html))
  - AWS Elemental MediaConnect (prefix: [`mediaconnect`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_mediaconnect.html))
  - Amazon EMR (prefix: [`elasticmapreduce`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_emr.html))
  - Amazon EMR on EKS (prefix: [`emr-containers`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_emr-containers.html))
  - Amazon EMR Serverless (prefix: [`emr-serverless`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_emr-serverless.html))
  - AWS Entity Resolution (prefix: [`entityresolution`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_entityresolution.html))
  - Amazon EventBridge (prefix: [`events`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_eventbridge.html))
  - Amazon EventBridge Pipes (prefix: [`pipes`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_pipes.html))
  - Amazon EventBridge Schemas (prefix: [`schemas`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_schemas.html))
  - AWS Fault Injection Service (prefix: [`fis`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_fis.html))
  - Amazon FSx (prefix: [`fsx`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_fsx.html))
  - AWS Glue DataBrew (prefix: [`databrew`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_databrew.html))
  - Amazon GuardDuty (prefix: [`guardduty`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_guardduty.html))
  - IAM Access Analyzer (prefix: [`access-analyzer`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_accessanalyzer.html))
  - IAM Roles Anywhere (prefix: [`rolesanywhere`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_rolesanywhere.html))
  - Amazon Inspector (prefix: [`inspector2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector2.html))
  - Amazon Inspector Scan (prefix: [`inspector-scan`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector-scan.html))
  - AWS IoT SiteWise (prefix: [`iotsitewise`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_iotsitewise.html))
  - Amazon Kinesis Data Streams (prefix: [`kinesis`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesis.html))
  - Amazon Kinesis Analytics (prefix: [`kinesisanalytics`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesisanalytics.html))
  - AWS Lake Formation (prefix: [`lakeformation`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_lakeformation.html))
  - AWS Launch Wizard (prefix: [`launchwizard`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_launch-wizard.html))
  - Amazon Location (prefix: [`geo`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_location.html))
  - Amazon Macie (prefix: [`macie2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_macie2.html))
  - Amazon Managed Grafana (prefix: [`grafana`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_grafana.html))
  - Amazon Managed Service for Prometheus (prefix: [`aps`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amp.html))
  - Amazon Managed Streaming for Apache Kafka Connect (prefix: [`kafkaconnect`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_kafkaconnect.html))
  - Amazon OpenSearch (prefix: [`opensearch`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_opensearch.html))
  - Amazon OpenSearch Serverless (prefix: [`aoss`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_opensearchserverless.html))
  - Amazon OpenSearch Service (prefix: [`es`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_es.html))
  - AWS Parallel Computing Service (prefix: [`pcs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_pcs.html))
  - Amazon Personalize (prefix: [`personalize`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_personalize.html))
  - AWS Proton (prefix: [`proton`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_proton.html))
  - Amazon Q Business (prefix: [`qbusiness`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_qbusiness.html))
  - Amazon Redshift (prefix: [`redshift`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_redshift.html))
  - Amazon Relational Database Service (prefix: [`rds`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html))
  - Amazon Relational Database Service Data API (prefix: [`rds-data`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds-data.html))
  - AWS Resource Access Manager (prefix: [`ram`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ram.html))
  - AWS Resource Explorer (prefix: [`resource-explorer-2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_resource-explorer-2.html))
  - AWS Resource Groups (prefix: [`resource-groups`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_resource-groups.html))
  - Amazon Route 53 (prefix: [`route53`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53.html))
  - AWS DataSync (prefix: [`datasync`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_datasync.html))
  - Amazon Elastic Block Store (prefix: [`ebs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ebs.html))
  - Amazon EventBridge Scheduler (prefix: [`scheduler`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_scheduler.html))
  - Amazon Data Firehose (prefix: [`firehose`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_firehose.html))
  - Amazon GameLift (prefix: [`gamelift`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_gamelift.html))
  - AWS HealthImaging (prefix: [`medical-imaging`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_medical-imaging.html))
  - AWS HealthLake (prefix: [`healthlake`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_healthlake.html))
  - AWS HealthOmics (prefix: [`omics`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_omics.html))
  - AWS Identity and Access Management (except for the `iam:PassRole` action) (prefix: [`iam`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_iam.html))
  - AWS Identity Store (prefix: [`identitystore`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_identitystore.html))
  - AWS IoT FleetWise (prefix: [`iotfleetwise`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_iotfleetwise.html))
  - AWS IoT TwinMaker (prefix: [`iottwinmaker`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_iottwinmaker.html))
  - AWS IoT Wireless (prefix: [`iotwireless`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_iotwireless.html))
  - Amazon Keyspaces (for Apache Cassandra) (prefix: [`cassandra`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_keyspaces.html))
  - AWS Key Management Service (prefix: [`kms`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_kms.html))
  - AWS Lambda (prefix: [`lambda`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_lambda.html))
  - AWS Network Firewall (prefix: [`network-firewall`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_network-firewall.html))
  - AWS Payment Cryptography (prefix: [`payment-cryptography`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_payment-cryptography.html))
  - Amazon Pinpoint SMS and Voice Service (prefix: [`sms-voice`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_pinpoint-sms-voice.html))
  - Amazon Polly (prefix: [`polly`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_polly.html))
  - AWS Price List (prefix: [`pricing`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_pricing.html))
  - AWS Private Certificate Authority (prefix: [`acm-pca`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_acm-pca.html))
  - AWS Recycle Bin (prefix: [`rbin`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_rbin.html))
  - Amazon Rekognition (prefix: [`rekognition`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_rekognition.html))
  - Amazon Route 53 Resolver (prefix: [`route53resolver`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53resolver.html))
  - Amazon S3 Tables (prefix: [`s3tables`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3tables.html))
  - Amazon SageMaker AI (prefix: [`sagemaker`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html))
  - AWS Secrets Manager (prefix: [`secretsmanager`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_secretsmanager.html))
  - AWS Security Hub CSPM (prefix: [`securityhub`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_securityhub.html))
  - Amazon Security Lake (prefix: [`securitylake`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_securitylake.html))
  - AWS Security Token Service (prefix: [`sts`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_sts.html))
  - AWS Serverless Application Repository (prefix: [`serverlessrepo`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_serverlessrepo.html))
  - Service Quotas (prefix: [`servicequotas`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_service-quotas.html))
  - Amazon Simple Email Service (prefix: [`ses`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ses.html))
  - AWS Shield (prefix: [`shield`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_shield.html))
  - Amazon Simple Notification Service (prefix: [`sns`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_sns.html))
  - Amazon Simple Storage Service (prefix: [`s3`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html))
  - Amazon Simple Queue Service (prefix: [`sqs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_sqs.html))
  - Amazon Simple Workflow Service (prefix: [`swf`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_swf.html))
  - AWS Step Functions (prefix: [`states`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_stepfunctions.html))
  - AWS Storage Gateway (prefix: [`storagegateway`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_storagegateway.html))
  - AWS Systems Manager (prefix: [`ssm`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm.html))
  - AWS Systems Manager Incident Manager Contacts (prefix: [`ssm-contacts`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-contacts.html))
  - AWS Systems Manager Quick Setup (prefix: [`ssm-quicksetup`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-quicksetup.html))
  - Amazon Textract (prefix: [`textract`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_textract.html))
  - Amazon Transcribe (prefix: [`transcribe`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_transcribe.html))
  - AWS Transfer Family (prefix: [`transfer`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_transfer.html))
  - AWS Trusted Advisor (prefix: [`trustedadvisor`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_trustedadvisor.html))
  - Amazon Verified Permissions (prefix: [`verifiedpermissions`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_verifiedpermissions.html))
  - Amazon VPC Lattice (prefix: [`vpc-lattice`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_vpc-lattice.html))
  - AWS WAF (prefix: [`wafv2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_wafv2.html))
  - AWS Well-Architected Tool (prefix: [`wellarchitected`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_wellarchitected.html))
  - Amazon WorkMail (prefix: [`workmail`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_workmail.html))
  - Amazon WorkSpaces (prefix: [`workspaces`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_workspaces.html))
  - AWS WorkSpaces Managed Instances (prefix: [`workspaces-instances`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_workspaces-instances.html))
  - Amazon WorkSpaces Secure Browser (prefix: [`workspaces-web`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_workspaces-web.html))
  - AWS X-Ray (prefix: [`xray`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_xray.html))
- **Data type** – ARN

  AWS recommends that you use [ARN operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_ARN) instead of [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String) when comparing ARNs.
- **Value type** – Single-valued
- **Example value** – `arn:aws:ec2:us-east-1:123456789012:vpc/vpc-0e9801d129EXAMPLE`

The following is an example of a bucket policy that denies access to `amzn-s3-demo-bucket` and its objects from anywhere outside VPC `vpc-1a2b3c4d`.

```json
{
   "Version":"2012-10-17",
   "Statement": [
     {
       "Sid": "Access-to-specific-VPC-only",
       "Principal": "*",
       "Action": "s3:*",
       "Effect": "Deny",
       "Resource": ["arn:aws:s3:::amzn-s3-demo-bucket",
                    "arn:aws:s3:::amzn-s3-demo-bucket/*"],
       "Condition": {
         "ArnNotEquals": {
           "aws:SourceVpcArn": "arn:aws:ec2:us-east-1:*:vpc/vpc-1a2b3c4d"
         }
       }
     }
   ]
}
```

> [!NOTE]
> When AWS services make calls to other AWS services on your behalf (service-to-service calls), certain network-specific authorization context is redacted. If your policy uses this condition key with `Deny` statements, AWS service principals might be unintentionally blocked. To allow AWS services to work properly while maintaining your security requirements, exclude service principals from your `Deny` statements by adding the `aws:PrincipalIsAWSService` condition key with a value of `false`.

#### aws:SourceVpce

Use this key to compare the VPC endpoint identifier of the request with the endpoint ID that you specify in the policy.
- **Availability** – This key is included in the request context only if the requester uses a VPC endpoint to make the request.
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)
- **Value type** – Single-valued

In a policy, you can use this key to restrict access to a specific VPC endpoint. For more information, see [Restricting access to a specific VPC](https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-bucket-policies-vpc-endpoint.html#example-bucket-policies-restrict-access-vpc) in the *Amazon Simple Storage Service User Guide*. Similarly to using [aws:SourceVpc](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-sourcevpc), you must use [aws:ViaAWSService](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-viaawsservice) or [aws:CalledVia](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-calledvia) to allow requests made by AWS services using [forward access sessions (FAS)](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_forward_access_sessions.html). This is because the source VPC endpoint of the initial request is not preserved. To allow FAS requests from any AWS MCP server, use [aws:ViaAWSMCPService](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-viaawsmcpservice). To allow FAS requests from a specific AWS MCP server, use [aws:CalledViaAWSMCP](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-calledviaawsmcp).

> [!NOTE]
> When AWS services make calls to other AWS services on your behalf (service-to-service calls), certain network-specific authorization context is redacted. If your policy uses this condition key with `Deny` statements, AWS service principals might be unintentionally blocked. To allow AWS services to work properly while maintaining your security requirements, exclude service principals from your `Deny` statements by adding the `aws:PrincipalIsAWSService` condition key with a value of `false`.

#### aws:VpceAccount

Use this key to compare the AWS account ID that owns the VPC endpoint through which the request was made with the account ID that you specify in the policy. This condition key helps you establish network perimeter controls by ensuring requests come through VPC endpoints owned by specific accounts.
- **Availability** – This key is included in the request context when a request is made through a VPC endpoint. The key is not included for requests made through public service endpoints.

  The following services support this key:
  - AWS Amplify (prefix: [`amplify`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amplify.html))
  - Amazon API Gateway (prefix: [`apigateway`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigateway.html))
  - AWS App Runner (prefix: [`apprunner`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_apprunner.html))
  - AWS AppConfig (prefix: [`appconfig`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_appconfig.html))
  - Application Auto Scaling (prefix: [`application-autoscaling`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-autoscaling.html))
  - AWS Application Discovery Service (prefix: [`discovery`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_discovery.html))
  - Amazon AppStream (prefix: [`appstream`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_appstream.html))
  - AWS AppSync (prefix: [`appsync`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_appsync.html))
  - AWS ARC - Zonal Shift (prefix: [`arc-zonal-shift`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_arc-zonal-shift.html))
  - Amazon Athena (prefix: [`athena`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_athena.html))
  - AWS Auto Scaling (prefix: [`autoscaling-plans`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_autoscaling-plans.html))
  - AWS B2B Data Interchange (prefix: [`b2bi`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_b2bi.html))
  - AWS Backup (prefix: [`backup`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_backup.html))
  - AWS Batch (prefix: [`batch`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_batch.html))
  - Amazon Bedrock AgentCore (prefix: [`bedrock-agentcore`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock-agentcore.html))
  - Amazon Braket (prefix: [`braket`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_braket.html))
  - AWS Clean Rooms (prefix: [`cleanrooms`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cleanrooms.html))
  - AWS Clean Rooms ML (prefix: [`cleanrooms-ml`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cleanroomsml.html))
  - AWS Cloud Map (prefix: [`servicediscovery`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_servicediscovery.html))
  - AWS CloudHSM (prefix: [`cloudhsmv2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudhsm.html))
  - AWS CloudTrail (prefix: [`cloudtrail`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudtrail.html))
  - Amazon CloudWatch (prefix: [`cloudwatch`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudwatch.html))
  - Amazon CloudWatch Application Insights (prefix: [`applicationinsights`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-insights.html))
  - AWS CloudFormation (prefix: [`cloudformation`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudformation.html))
  - Amazon CloudWatch Application Signals (prefix: [`application-signals`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-signals.html))
  - Amazon CloudWatch Internet Monitor (prefix: [`internetmonitor`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_internetmonitor.html))
  - Amazon CloudWatch Logs (prefix: [`logs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_logs.html))
  - Amazon CloudWatch Observability Access Manager (prefix: [`oam`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_oam.html))
  - Amazon CloudWatch Synthetics (prefix: [`synthetics`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_synthetics.html))
  - AWS CodeArtifact (prefix: [`codeartifact`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codeartifact.html))
  - AWS CodeBuild (prefix: [`codebuild`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codebuild.html))
  - AWS CodeCommit (prefix: [`codecommit`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codecommit.html))
  - AWS CodeDeploy (prefix: [`codedeploy`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codedeploy.html))
  - Amazon CodeGuru Profiler (prefix: [`codeguru-profiler`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codeguruprofiler.html))
  - AWS CodePipeline (prefix: [`codepipeline`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codepipeline.html))
  - Amazon Cognito (prefix: [`cognito-identity`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cognito-identity.html))
  - Amazon Comprehend (prefix: [`comprehend`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_comprehend.html))
  - Amazon Comprehend Medical (prefix: [`comprehendmedical`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_comprehendmedical.html))
  - AWS Compute Optimizer (prefix: [`compute-optimizer`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_compute-optimizer.html))
  - AWS Config (prefix: [`config`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_config.html))
  - AWS Control Catalog (prefix: [`controlcatalog`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_controlcatalog.html))
  - AWS Cost Explorer (prefix: [`ce`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ce.html))
  - AWS Cost Optimization Hub (prefix: [`cost-optimization-hub`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cost-optimization-hub.html))
  - AWS Data Exchange (prefix: [`dataexchange`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_dataexchange.html))
  - Amazon Data Lifecycle Manager (prefix: [`dlm`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_dlm.html))
  - AWS Database Migration Service (prefix: [`dms`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_dms.html))
  - AWS Deadline Cloud (prefix: [`deadline`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_deadline.html))
  - Amazon Detective (prefix: [`detective`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_detective.html))
  - AWS Directory Service (prefix: [`ds`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ds.html))
  - AWS Directory Service Data (prefix: [`ds-data`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ds-data.html))
  - Amazon DynamoDB (prefix: [`dynamodb`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_dynamodb.html))
  - Amazon EC2 Auto Scaling (prefix: [`autoscaling`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_autoscaling.html))
  - Amazon EC2 Image Builder (prefix: [`imagebuilder`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_imagebuilder.html))
  - Amazon Elastic Compute Cloud (prefix: [`ec2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2.html))
  - Amazon Elastic Container Registry (prefix: [`ecr`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecr.html))
  - Amazon Elastic Container Service (prefix: [`ecs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecs.html))
  - AWS Elastic Disaster Recovery (prefix: [`drs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_drs.html))
  - Amazon Elastic File System (prefix: [`elasticfilesystem`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_efs.html))
  - Amazon Elastic Kubernetes Service (prefix: [`eks`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_eks.html))
  - Elastic Load Balancing (prefix: [`elasticloadbalancing`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb.html))
  - Amazon Elastic VMware Service (prefix: [`evs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_evs.html))
  - Amazon ElastiCache (prefix: [`elasticache`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_elasticache.html))
  - AWS Elemental MediaConnect (prefix: [`mediaconnect`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_mediaconnect.html))
  - Amazon EMR (prefix: [`elasticmapreduce`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_emr.html))
  - Amazon EMR on EKS (prefix: [`emr-containers`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_emr-containers.html))
  - Amazon EMR Serverless (prefix: [`emr-serverless`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_emr-serverless.html))
  - AWS Entity Resolution (prefix: [`entityresolution`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_entityresolution.html))
  - Amazon EventBridge (prefix: [`events`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_eventbridge.html))
  - Amazon EventBridge Pipes (prefix: [`pipes`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_pipes.html))
  - Amazon EventBridge Schemas (prefix: [`schemas`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_schemas.html))
  - AWS Fault Injection Service (prefix: [`fis`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_fis.html))
  - Amazon FSx (prefix: [`fsx`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_fsx.html))
  - AWS Glue DataBrew (prefix: [`databrew`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_databrew.html))
  - Amazon GuardDuty (prefix: [`guardduty`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_guardduty.html))
  - IAM Access Analyzer (prefix: [`access-analyzer`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_accessanalyzer.html))
  - IAM Roles Anywhere (prefix: [`rolesanywhere`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_rolesanywhere.html))
  - Amazon Inspector (prefix: [`inspector2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector2.html))
  - Amazon Inspector Scan (prefix: [`inspector-scan`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector-scan.html))
  - AWS IoT SiteWise (prefix: [`iotsitewise`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_iotsitewise.html))
  - Amazon Kinesis Data Streams (prefix: [`kinesis`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesis.html))
  - Amazon Kinesis Analytics (prefix: [`kinesisanalytics`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesisanalytics.html))
  - AWS Lake Formation (prefix: [`lakeformation`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_lakeformation.html))
  - AWS Launch Wizard (prefix: [`launchwizard`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_launch-wizard.html))
  - Amazon Location (prefix: [`geo`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_location.html))
  - Amazon Macie (prefix: [`macie2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_macie2.html))
  - Amazon Managed Grafana (prefix: [`grafana`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_grafana.html))
  - Amazon Managed Service for Prometheus (prefix: [`aps`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amp.html))
  - Amazon Managed Streaming for Apache Kafka Connect (prefix: [`kafkaconnect`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_kafkaconnect.html))
  - Amazon OpenSearch (prefix: [`opensearch`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_opensearch.html))
  - Amazon OpenSearch Serverless (prefix: [`aoss`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_opensearchserverless.html))
  - Amazon OpenSearch Service (prefix: [`es`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_es.html))
  - AWS Parallel Computing Service (prefix: [`pcs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_pcs.html))
  - Amazon Personalize (prefix: [`personalize`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_personalize.html))
  - AWS Proton (prefix: [`proton`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_proton.html))
  - Amazon Q Business (prefix: [`qbusiness`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_qbusiness.html))
  - Amazon Redshift (prefix: [`redshift`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_redshift.html))
  - Amazon Relational Database Service (prefix: [`rds`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html))
  - Amazon Relational Database Service Data API (prefix: [`rds-data`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds-data.html))
  - AWS Resource Access Manager (prefix: [`ram`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ram.html))
  - AWS Resource Explorer (prefix: [`resource-explorer-2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_resource-explorer-2.html))
  - AWS Resource Groups (prefix: [`resource-groups`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_resource-groups.html))
  - Amazon Route 53 (prefix: [`route53`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53.html))
  - AWS DataSync (prefix: [`datasync`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_datasync.html))
  - Amazon Elastic Block Store (prefix: [`ebs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ebs.html))
  - Amazon EventBridge Scheduler (prefix: [`scheduler`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_scheduler.html))
  - Amazon Data Firehose (prefix: [`firehose`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_firehose.html))
  - Amazon GameLift (prefix: [`gamelift`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_gamelift.html))
  - AWS HealthImaging (prefix: [`medical-imaging`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_medical-imaging.html))
  - AWS HealthLake (prefix: [`healthlake`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_healthlake.html))
  - AWS HealthOmics (prefix: [`omics`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_omics.html))
  - AWS Identity and Access Management (except for the `iam:PassRole` action) (prefix: [`iam`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_iam.html))
  - AWS Identity Store (prefix: [`identitystore`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_identitystore.html))
  - AWS IoT FleetWise (prefix: [`iotfleetwise`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_iotfleetwise.html))
  - AWS IoT TwinMaker (prefix: [`iottwinmaker`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_iottwinmaker.html))
  - AWS IoT Wireless (prefix: [`iotwireless`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_iotwireless.html))
  - Amazon Keyspaces (for Apache Cassandra) (prefix: [`cassandra`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_keyspaces.html))
  - AWS Key Management Service (prefix: [`kms`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_kms.html))
  - AWS Lambda (prefix: [`lambda`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_lambda.html))
  - AWS Network Firewall (prefix: [`network-firewall`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_network-firewall.html))
  - AWS Payment Cryptography (prefix: [`payment-cryptography`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_payment-cryptography.html))
  - Amazon Pinpoint SMS and Voice Service (prefix: [`sms-voice`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_pinpoint-sms-voice.html))
  - Amazon Polly (prefix: [`polly`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_polly.html))
  - AWS Price List (prefix: [`pricing`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_pricing.html))
  - AWS Private Certificate Authority (prefix: [`acm-pca`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_acm-pca.html))
  - AWS Recycle Bin (prefix: [`rbin`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_rbin.html))
  - Amazon Rekognition (prefix: [`rekognition`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_rekognition.html))
  - Amazon Route 53 Resolver (prefix: [`route53resolver`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53resolver.html))
  - Amazon S3 Tables (prefix: [`s3tables`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3tables.html))
  - Amazon SageMaker AI (prefix: [`sagemaker`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html))
  - AWS Secrets Manager (prefix: [`secretsmanager`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_secretsmanager.html))
  - AWS Security Hub CSPM (prefix: [`securityhub`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_securityhub.html))
  - Amazon Security Lake (prefix: [`securitylake`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_securitylake.html))
  - AWS Security Token Service (prefix: [`sts`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_sts.html))
  - AWS Serverless Application Repository (prefix: [`serverlessrepo`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_serverlessrepo.html))
  - Service Quotas (prefix: [`servicequotas`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_service-quotas.html))
  - Amazon Simple Email Service (prefix: [`ses`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ses.html))
  - AWS Shield (prefix: [`shield`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_shield.html))
  - Amazon Simple Notification Service (prefix: [`sns`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_sns.html))
  - Amazon Simple Storage Service (prefix: [`s3`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html))
  - Amazon Simple Queue Service (prefix: [`sqs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_sqs.html))
  - Amazon Simple Workflow Service (prefix: [`swf`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_swf.html))
  - AWS Step Functions (prefix: [`states`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_stepfunctions.html))
  - AWS Storage Gateway (prefix: [`storagegateway`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_storagegateway.html))
  - AWS Systems Manager (prefix: [`ssm`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm.html))
  - AWS Systems Manager Incident Manager Contacts (prefix: [`ssm-contacts`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-contacts.html))
  - AWS Systems Manager Quick Setup (prefix: [`ssm-quicksetup`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-quicksetup.html))
  - Amazon Textract (prefix: [`textract`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_textract.html))
  - Amazon Transcribe (prefix: [`transcribe`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_transcribe.html))
  - AWS Transfer Family (prefix: [`transfer`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_transfer.html))
  - AWS Trusted Advisor (prefix: [`trustedadvisor`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_trustedadvisor.html))
  - Amazon Verified Permissions (prefix: [`verifiedpermissions`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_verifiedpermissions.html))
  - Amazon VPC Lattice (prefix: [`vpc-lattice`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_vpc-lattice.html))
  - AWS WAF (prefix: [`wafv2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_wafv2.html))
  - AWS Well-Architected Tool (prefix: [`wellarchitected`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_wellarchitected.html))
  - Amazon WorkMail (prefix: [`workmail`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_workmail.html))
  - Amazon WorkSpaces (prefix: [`workspaces`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_workspaces.html))
  - AWS WorkSpaces Managed Instances (prefix: [`workspaces-instances`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_workspaces-instances.html))
  - Amazon WorkSpaces Secure Browser (prefix: [`workspaces-web`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_workspaces-web.html))
  - AWS X-Ray (prefix: [`xray`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_xray.html))
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)
- **Value type** – Single-valued
- **Example value** – `123456789012`

You can use this condition key to restrict access to resources so that requests must come through VPC endpoints owned by your account. The following Amazon S3 bucket policy example allows access when the request comes through a VPC endpoint owned by the specified account:

##### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AccessToSpecificVpceAccountOnly",
            "Principal": {
                "AWS": "arn:aws:iam::{{111122223333}}:role/{{RoleName}}"
            },
            "Action": "s3:GetObject",
            "Effect": "Allow",
            "Resource": "arn:aws:s3:::{{amzn-s3-demo-bucket1}}/*",
            "Condition": {
                "StringEquals": {
                    "aws:VpceAccount": "111122223333"
                }
            }
        }
    ]
}
```

> [!NOTE]
> This condition key is currently supported for a select set of AWS services. Using this key with unsupported services can lead to unintended authorization results. Always scope the condition key to supported services in your policies.

Some AWS services access your resources from their networks when they act on your behalf. If you use such services, you will need to edit the above policy example to allow AWS services access your resources from outside your network. For more information on access patterns that need to be accounted for when enforcing access controls based on the request origin, see [Establish permissions guardrails using data perimeters](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_data-perimeters.html).

#### aws:VpceOrgID

Use this key to compare the identifier of the organization in AWS Organizations that owns the VPC endpoint from which the request was made with the identifier that you specify in the policy. This condition key provides the most scalable approach to network perimeter controls, automatically including all VPC endpoints owned by accounts within your organization.
- **Availability** – This key is included in the request context when a request is made through a VPC endpoint and the VPC endpoint owner account is a member of an AWS organization. The key is not included for requests made through other network paths or when the VPC endpoint owner account is not part of an organization.

  The following services support this key:
  - AWS Amplify (prefix: [`amplify`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amplify.html))
  - Amazon API Gateway (prefix: [`apigateway`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigateway.html))
  - AWS App Runner (prefix: [`apprunner`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_apprunner.html))
  - AWS AppConfig (prefix: [`appconfig`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_appconfig.html))
  - Application Auto Scaling (prefix: [`application-autoscaling`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-autoscaling.html))
  - AWS Application Discovery Service (prefix: [`discovery`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_discovery.html))
  - Amazon AppStream (prefix: [`appstream`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_appstream.html))
  - AWS AppSync (prefix: [`appsync`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_appsync.html))
  - AWS ARC - Zonal Shift (prefix: [`arc-zonal-shift`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_arc-zonal-shift.html))
  - Amazon Athena (prefix: [`athena`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_athena.html))
  - AWS Auto Scaling (prefix: [`autoscaling-plans`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_autoscaling-plans.html))
  - AWS B2B Data Interchange (prefix: [`b2bi`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_b2bi.html))
  - AWS Backup (prefix: [`backup`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_backup.html))
  - AWS Batch (prefix: [`batch`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_batch.html))
  - Amazon Bedrock AgentCore (prefix: [`bedrock-agentcore`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock-agentcore.html))
  - Amazon Braket (prefix: [`braket`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_braket.html))
  - AWS Clean Rooms (prefix: [`cleanrooms`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cleanrooms.html))
  - AWS Clean Rooms ML (prefix: [`cleanrooms-ml`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cleanroomsml.html))
  - AWS Cloud Map (prefix: [`servicediscovery`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_servicediscovery.html))
  - AWS CloudHSM (prefix: [`cloudhsmv2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudhsm.html))
  - AWS CloudTrail (prefix: [`cloudtrail`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudtrail.html))
  - Amazon CloudWatch (prefix: [`cloudwatch`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudwatch.html))
  - Amazon CloudWatch Application Insights (prefix: [`applicationinsights`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-insights.html))
  - AWS CloudFormation (prefix: [`cloudformation`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudformation.html))
  - Amazon CloudWatch Application Signals (prefix: [`application-signals`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-signals.html))
  - Amazon CloudWatch Internet Monitor (prefix: [`internetmonitor`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_internetmonitor.html))
  - Amazon CloudWatch Logs (prefix: [`logs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_logs.html))
  - Amazon CloudWatch Observability Access Manager (prefix: [`oam`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_oam.html))
  - Amazon CloudWatch Synthetics (prefix: [`synthetics`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_synthetics.html))
  - AWS CodeArtifact (prefix: [`codeartifact`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codeartifact.html))
  - AWS CodeBuild (prefix: [`codebuild`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codebuild.html))
  - AWS CodeCommit (prefix: [`codecommit`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codecommit.html))
  - AWS CodeDeploy (prefix: [`codedeploy`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codedeploy.html))
  - Amazon CodeGuru Profiler (prefix: [`codeguru-profiler`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codeguruprofiler.html))
  - AWS CodePipeline (prefix: [`codepipeline`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codepipeline.html))
  - Amazon Cognito (prefix: [`cognito-identity`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cognito-identity.html))
  - Amazon Comprehend (prefix: [`comprehend`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_comprehend.html))
  - Amazon Comprehend Medical (prefix: [`comprehendmedical`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_comprehendmedical.html))
  - AWS Compute Optimizer (prefix: [`compute-optimizer`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_compute-optimizer.html))
  - AWS Config (prefix: [`config`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_config.html))
  - AWS Control Catalog (prefix: [`controlcatalog`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_controlcatalog.html))
  - AWS Cost Explorer (prefix: [`ce`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ce.html))
  - AWS Cost Optimization Hub (prefix: [`cost-optimization-hub`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cost-optimization-hub.html))
  - AWS Data Exchange (prefix: [`dataexchange`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_dataexchange.html))
  - Amazon Data Lifecycle Manager (prefix: [`dlm`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_dlm.html))
  - AWS Database Migration Service (prefix: [`dms`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_dms.html))
  - AWS Deadline Cloud (prefix: [`deadline`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_deadline.html))
  - Amazon Detective (prefix: [`detective`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_detective.html))
  - AWS Directory Service (prefix: [`ds`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ds.html))
  - AWS Directory Service Data (prefix: [`ds-data`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ds-data.html))
  - Amazon DynamoDB (prefix: [`dynamodb`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_dynamodb.html))
  - Amazon EC2 Auto Scaling (prefix: [`autoscaling`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_autoscaling.html))
  - Amazon EC2 Image Builder (prefix: [`imagebuilder`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_imagebuilder.html))
  - Amazon Elastic Compute Cloud (prefix: [`ec2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2.html))
  - Amazon Elastic Container Registry (prefix: [`ecr`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecr.html))
  - Amazon Elastic Container Service (prefix: [`ecs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecs.html))
  - AWS Elastic Disaster Recovery (prefix: [`drs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_drs.html))
  - Amazon Elastic File System (prefix: [`elasticfilesystem`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_efs.html))
  - Amazon Elastic Kubernetes Service (prefix: [`eks`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_eks.html))
  - Elastic Load Balancing (prefix: [`elasticloadbalancing`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb.html))
  - Amazon Elastic VMware Service (prefix: [`evs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_evs.html))
  - Amazon ElastiCache (prefix: [`elasticache`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_elasticache.html))
  - AWS Elemental MediaConnect (prefix: [`mediaconnect`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_mediaconnect.html))
  - Amazon EMR (prefix: [`elasticmapreduce`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_emr.html))
  - Amazon EMR on EKS (prefix: [`emr-containers`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_emr-containers.html))
  - Amazon EMR Serverless (prefix: [`emr-serverless`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_emr-serverless.html))
  - AWS Entity Resolution (prefix: [`entityresolution`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_entityresolution.html))
  - Amazon EventBridge (prefix: [`events`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_eventbridge.html))
  - Amazon EventBridge Pipes (prefix: [`pipes`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_pipes.html))
  - Amazon EventBridge Schemas (prefix: [`schemas`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_schemas.html))
  - AWS Fault Injection Service (prefix: [`fis`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_fis.html))
  - Amazon FSx (prefix: [`fsx`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_fsx.html))
  - AWS Glue DataBrew (prefix: [`databrew`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_databrew.html))
  - Amazon GuardDuty (prefix: [`guardduty`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_guardduty.html))
  - IAM Access Analyzer (prefix: [`access-analyzer`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_accessanalyzer.html))
  - IAM Roles Anywhere (prefix: [`rolesanywhere`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_rolesanywhere.html))
  - Amazon Inspector (prefix: [`inspector2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector2.html))
  - Amazon Inspector Scan (prefix: [`inspector-scan`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector-scan.html))
  - AWS IoT SiteWise (prefix: [`iotsitewise`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_iotsitewise.html))
  - Amazon Kinesis Data Streams (prefix: [`kinesis`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesis.html))
  - Amazon Kinesis Analytics (prefix: [`kinesisanalytics`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesisanalytics.html))
  - AWS Lake Formation (prefix: [`lakeformation`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_lakeformation.html))
  - AWS Launch Wizard (prefix: [`launchwizard`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_launch-wizard.html))
  - Amazon Location (prefix: [`geo`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_location.html))
  - Amazon Macie (prefix: [`macie2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_macie2.html))
  - Amazon Managed Grafana (prefix: [`grafana`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_grafana.html))
  - Amazon Managed Service for Prometheus (prefix: [`aps`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amp.html))
  - Amazon Managed Streaming for Apache Kafka Connect (prefix: [`kafkaconnect`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_kafkaconnect.html))
  - Amazon OpenSearch (prefix: [`opensearch`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_opensearch.html))
  - Amazon OpenSearch Serverless (prefix: [`aoss`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_opensearchserverless.html))
  - Amazon OpenSearch Service (prefix: [`es`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_es.html))
  - AWS Parallel Computing Service (prefix: [`pcs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_pcs.html))
  - Amazon Personalize (prefix: [`personalize`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_personalize.html))
  - AWS Proton (prefix: [`proton`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_proton.html))
  - Amazon Q Business (prefix: [`qbusiness`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_qbusiness.html))
  - Amazon Redshift (prefix: [`redshift`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_redshift.html))
  - Amazon Relational Database Service (prefix: [`rds`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html))
  - Amazon Relational Database Service Data API (prefix: [`rds-data`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds-data.html))
  - AWS Resource Access Manager (prefix: [`ram`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ram.html))
  - AWS Resource Explorer (prefix: [`resource-explorer-2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_resource-explorer-2.html))
  - AWS Resource Groups (prefix: [`resource-groups`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_resource-groups.html))
  - Amazon Route 53 (prefix: [`route53`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53.html))
  - AWS DataSync (prefix: [`datasync`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_datasync.html))
  - Amazon Elastic Block Store (prefix: [`ebs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ebs.html))
  - Amazon EventBridge Scheduler (prefix: [`scheduler`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_scheduler.html))
  - Amazon Data Firehose (prefix: [`firehose`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_firehose.html))
  - Amazon GameLift (prefix: [`gamelift`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_gamelift.html))
  - AWS HealthImaging (prefix: [`medical-imaging`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_medical-imaging.html))
  - AWS HealthLake (prefix: [`healthlake`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_healthlake.html))
  - AWS HealthOmics (prefix: [`omics`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_omics.html))
  - AWS Identity and Access Management (except for the `iam:PassRole` action) (prefix: [`iam`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_iam.html))
  - AWS Identity Store (prefix: [`identitystore`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_identitystore.html))
  - AWS IoT FleetWise (prefix: [`iotfleetwise`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_iotfleetwise.html))
  - AWS IoT TwinMaker (prefix: [`iottwinmaker`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_iottwinmaker.html))
  - AWS IoT Wireless (prefix: [`iotwireless`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_iotwireless.html))
  - Amazon Keyspaces (for Apache Cassandra) (prefix: [`cassandra`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_keyspaces.html))
  - AWS Key Management Service (prefix: [`kms`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_kms.html))
  - AWS Lambda (prefix: [`lambda`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_lambda.html))
  - AWS Network Firewall (prefix: [`network-firewall`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_network-firewall.html))
  - AWS Payment Cryptography (prefix: [`payment-cryptography`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_payment-cryptography.html))
  - Amazon Pinpoint SMS and Voice Service (prefix: [`sms-voice`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_pinpoint-sms-voice.html))
  - Amazon Polly (prefix: [`polly`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_polly.html))
  - AWS Price List (prefix: [`pricing`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_pricing.html))
  - AWS Private Certificate Authority (prefix: [`acm-pca`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_acm-pca.html))
  - AWS Recycle Bin (prefix: [`rbin`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_rbin.html))
  - Amazon Rekognition (prefix: [`rekognition`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_rekognition.html))
  - Amazon Route 53 Resolver (prefix: [`route53resolver`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53resolver.html))
  - Amazon S3 Tables (prefix: [`s3tables`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3tables.html))
  - Amazon SageMaker AI (prefix: [`sagemaker`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html))
  - AWS Secrets Manager (prefix: [`secretsmanager`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_secretsmanager.html))
  - AWS Security Hub CSPM (prefix: [`securityhub`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_securityhub.html))
  - Amazon Security Lake (prefix: [`securitylake`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_securitylake.html))
  - AWS Security Token Service (prefix: [`sts`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_sts.html))
  - AWS Serverless Application Repository (prefix: [`serverlessrepo`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_serverlessrepo.html))
  - Service Quotas (prefix: [`servicequotas`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_service-quotas.html))
  - Amazon Simple Email Service (prefix: [`ses`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ses.html))
  - AWS Shield (prefix: [`shield`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_shield.html))
  - Amazon Simple Notification Service (prefix: [`sns`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_sns.html))
  - Amazon Simple Storage Service (prefix: [`s3`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html))
  - Amazon Simple Queue Service (prefix: [`sqs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_sqs.html))
  - Amazon Simple Workflow Service (prefix: [`swf`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_swf.html))
  - AWS Step Functions (prefix: [`states`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_stepfunctions.html))
  - AWS Storage Gateway (prefix: [`storagegateway`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_storagegateway.html))
  - AWS Systems Manager (prefix: [`ssm`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm.html))
  - AWS Systems Manager Incident Manager Contacts (prefix: [`ssm-contacts`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-contacts.html))
  - AWS Systems Manager Quick Setup (prefix: [`ssm-quicksetup`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-quicksetup.html))
  - Amazon Textract (prefix: [`textract`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_textract.html))
  - Amazon Transcribe (prefix: [`transcribe`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_transcribe.html))
  - AWS Transfer Family (prefix: [`transfer`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_transfer.html))
  - AWS Trusted Advisor (prefix: [`trustedadvisor`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_trustedadvisor.html))
  - Amazon Verified Permissions (prefix: [`verifiedpermissions`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_verifiedpermissions.html))
  - Amazon VPC Lattice (prefix: [`vpc-lattice`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_vpc-lattice.html))
  - AWS WAF (prefix: [`wafv2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_wafv2.html))
  - AWS Well-Architected Tool (prefix: [`wellarchitected`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_wellarchitected.html))
  - Amazon WorkMail (prefix: [`workmail`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_workmail.html))
  - Amazon WorkSpaces (prefix: [`workspaces`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_workspaces.html))
  - AWS WorkSpaces Managed Instances (prefix: [`workspaces-instances`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_workspaces-instances.html))
  - Amazon WorkSpaces Secure Browser (prefix: [`workspaces-web`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_workspaces-web.html))
  - AWS X-Ray (prefix: [`xray`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_xray.html))
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)
- **Value type** – Single-valued
- **Example values** – `o-a1b2c3d4e5`

The following resource control policy example denies access to your Amazon S3 and AWS Key Management Service resources unless the request comes through VPC endpoints owned by the specified organization or from networks of AWS services that act on your behalf. Some organizations might need to further edit this policy to meet the needs of their organization, for example, allow third-party partner access. For more information on access patterns that need to be accounted for when enforcing access controls based on the request origin, see [Establish permissions guardrails using data perimeters](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_data-perimeters.html).

##### JSON

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "EnforceNetworkPerimeterVpceOrgID",
      "Effect": "Deny",
      "Principal": "*",
      "Action": [
        "s3:*",
        "kms:*"
      ],
      "Resource": "*",
      "Condition": {
        "BoolIfExists": {
          "aws:PrincipalIsAWSService": "false",
          "aws:ViaAWSService": "false"
        },
        "StringNotEqualsIfExists": {
            "aws:VpceOrgID": "{{o-abcdef0123}}",
            "aws:PrincipalTag/{{network-perimeter-exception}}": "true"
        }
      }
    }
  ]
}
```

> [!NOTE]
> This condition key is currently supported for a select set of AWS services. Using this key with unsupported services can lead to unintended authorization results. Always scope the condition key to supported services in your policies.

> [!NOTE]
> When AWS services make calls to other AWS services on your behalf (service-to-service calls), certain network-specific authorization context is redacted. If your policy uses this condition key with `Deny` statements, AWS service principals might be unintentionally blocked. To allow AWS services to work properly while maintaining your security requirements, exclude service principals from your `Deny` statements by adding the `aws:PrincipalIsAWSService` condition key with a value of `false`.

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.md; retrieved 2026-12-23; guide Document history latest entry 2026-12-01)
- Part 2 of 3 of https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html (input lines 1303-1926 of the twin).
- Some example policies are intentionally broad (for example a wildcard `Resource`, `Principal` or `Action`) and must be narrowed for real use.
- Mechanical change (MD051): in-page fragment links were made absolute URLs of this page; the wording is unchanged.

## Related

- [AWS global condition context keys (part 1 of 3)](./reference-policies-condition-keys-1.md)
- [AWS global condition context keys (part 3 of 3)](./reference-policies-condition-keys-3.md)
- [IAM JSON policy elements: Condition operators](./reference-policies-elements-condition-operators.md)
- [Single-valued vs. multivalued context keys](./reference-policies-condition-single-vs-multi-valued-context-keys.md)
- [IAM JSON policy elements: Condition](./reference-policies-elements-condition.md)
- [IAM policy elements: Variables and tags](./reference-policies-variables.md)
- [Reference](./README.md)
