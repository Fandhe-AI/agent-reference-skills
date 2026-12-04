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
  - AWS ARC - Zonal Shift (prefix: [`arc-zonal-shift`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_arc-zonal-shift.html))
  - Amazon Athena (prefix: [`athena`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_athena.html))
  - AWS Auto Scaling (prefix: [`autoscaling-plans`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_autoscaling-plans.html))
  - AWS B2B Data Interchange (prefix: [`b2bi`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_b2bi.html))
  - AWS Batch (prefix: [`batch`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_batch.html))
  - AWS Cloud Map (prefix: [`servicediscovery`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_servicediscovery.html))
  - AWS CloudHSM (prefix: [`cloudhsmv2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudhsm.html))
  - Amazon CloudWatch Application Insights (prefix: [`applicationinsights`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-insights.html))
  - AWS CloudFormation (prefix: [`cloudformation`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudformation.html))
  - Amazon CloudWatch Internet Monitor (prefix: [`internetmonitor`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_internetmonitor.html))
  - Amazon CloudWatch Synthetics (prefix: [`synthetics`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_synthetics.html))
  - AWS CodeBuild (prefix: [`codebuild`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codebuild.html))
  - AWS CodeCommit (prefix: [`codecommit`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codecommit.html))
  - AWS CodePipeline (prefix: [`codepipeline`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codepipeline.html))
  - Amazon Cognito (prefix: [`cognito-identity`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cognito-identity.html))
  - Amazon Comprehend Medical (prefix: [`comprehendmedical`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_comprehendmedical.html))
  - AWS Compute Optimizer (prefix: [`compute-optimizer`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_compute-optimizer.html))
  - AWS Control Catalog (prefix: [`controlcatalog`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_controlcatalog.html))
  - AWS Cost Optimization Hub (prefix: [`cost-optimization-hub`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cost-optimization-hub.html))
  - Amazon Data Lifecycle Manager (prefix: [`dlm`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_dlm.html))
  - AWS Database Migration Service (prefix: [`dms`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_dms.html))
  - Amazon Detective (prefix: [`detective`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_detective.html))
  - AWS Directory Service (prefix: [`ds`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ds.html))
  - AWS Directory Service Data (prefix: [`ds-data`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ds-data.html))
  - Amazon DynamoDB (prefix: [`dynamodb`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_dynamodb.html))
  - Amazon EC2 Auto Scaling (prefix: [`autoscaling`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_autoscaling.html))
  - Amazon Elastic Container Registry (prefix: [`ecr`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecr.html))
  - Amazon Elastic Container Service (prefix: [`ecs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecs.html))
  - Amazon ElastiCache (prefix: [`elasticache`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_elasticache.html))
  - Amazon EventBridge (prefix: [`events`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_eventbridge.html))
  - Amazon EventBridge Pipes (prefix: [`pipes`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_pipes.html))
  - Amazon EventBridge Schemas (prefix: [`schemas`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_schemas.html))
  - Amazon Inspector Scan (prefix: [`inspector-scan`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector-scan.html))
  - Amazon Kinesis Data Streams (prefix: [`kinesis`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesis.html))
  - Amazon Kinesis Analytics (prefix: [`kinesisanalytics`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesisanalytics.html))
  - Amazon Q Business (prefix: [`qbusiness`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_qbusiness.html))
  - Amazon Relational Database Service (prefix: [`rds`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html))
  - Amazon Relational Database Service Data API (prefix: [`rds-data`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds-data.html))
  - AWS Resource Access Manager (prefix: [`ram`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ram.html))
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
  - AWS Secrets Manager (prefix: [`secretsmanager`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_secretsmanager.html))
  - AWS Security Token Service (prefix: [`sts`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_sts.html))
  - Service Quotas (prefix: [`servicequotas`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_service-quotas.html))
  - Amazon Simple Email Service (prefix: [`ses`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ses.html))
  - AWS Shield (prefix: [`shield`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_shield.html))
  - Amazon Simple Notification Service (prefix: [`sns`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_sns.html))
  - Amazon Simple Storage Service (prefix: [`s3`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html))
  - Amazon Simple Queue Service (prefix: [`sqs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_sqs.html))
  - AWS Step Functions (prefix: [`states`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_stepfunctions.html))
  - AWS Storage Gateway (prefix: [`storagegateway`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_storagegateway.html))
  - AWS Systems Manager Incident Manager Contacts (prefix: [`ssm-contacts`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-contacts.html))
  - Amazon Textract (prefix: [`textract`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_textract.html))
  - Amazon Transcribe (prefix: [`transcribe`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_transcribe.html))
  - AWS Transfer Family (prefix: [`transfer`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_transfer.html))
  - AWS WAF (prefix: [`wafv2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_wafv2.html))
  - Amazon WorkMail (prefix: [`workmail`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_workmail.html))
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

In a policy, you can use this key to restrict access to a specific VPC endpoint. For more information, see [Restricting access to a specific VPC](https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-bucket-policies-vpc-endpoint.html#example-bucket-policies-restrict-access-vpc) in the *Amazon Simple Storage Service User Guide*. Similarly to using [aws:SourceVpc](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-sourcevpc), you must use [aws:ViaAWSService](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-viaawsservice) or [aws:CalledVia](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-calledvia) to allow requests made by AWS services using [forward access sessions (FAS)](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_forward_access_sessions.html). This is because the source VPC endpoint of the initial request is not preserved.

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
  - AWS ARC - Zonal Shift (prefix: [`arc-zonal-shift`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_arc-zonal-shift.html))
  - Amazon Athena (prefix: [`athena`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_athena.html))
  - AWS Auto Scaling (prefix: [`autoscaling-plans`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_autoscaling-plans.html))
  - AWS B2B Data Interchange (prefix: [`b2bi`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_b2bi.html))
  - AWS Batch (prefix: [`batch`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_batch.html))
  - AWS Cloud Map (prefix: [`servicediscovery`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_servicediscovery.html))
  - AWS CloudHSM (prefix: [`cloudhsmv2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudhsm.html))
  - Amazon CloudWatch Application Insights (prefix: [`applicationinsights`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-insights.html))
  - AWS CloudFormation (prefix: [`cloudformation`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudformation.html))
  - Amazon CloudWatch Internet Monitor (prefix: [`internetmonitor`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_internetmonitor.html))
  - Amazon CloudWatch Synthetics (prefix: [`synthetics`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_synthetics.html))
  - AWS CodeBuild (prefix: [`codebuild`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codebuild.html))
  - AWS CodeCommit (prefix: [`codecommit`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codecommit.html))
  - AWS CodePipeline (prefix: [`codepipeline`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codepipeline.html))
  - Amazon Cognito (prefix: [`cognito-identity`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cognito-identity.html))
  - Amazon Comprehend Medical (prefix: [`comprehendmedical`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_comprehendmedical.html))
  - AWS Compute Optimizer (prefix: [`compute-optimizer`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_compute-optimizer.html))
  - AWS Control Catalog (prefix: [`controlcatalog`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_controlcatalog.html))
  - AWS Cost Optimization Hub (prefix: [`cost-optimization-hub`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cost-optimization-hub.html))
  - Amazon Data Lifecycle Manager (prefix: [`dlm`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_dlm.html))
  - AWS Database Migration Service (prefix: [`dms`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_dms.html))
  - Amazon Detective (prefix: [`detective`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_detective.html))
  - AWS Directory Service (prefix: [`ds`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ds.html))
  - AWS Directory Service Data (prefix: [`ds-data`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ds-data.html))
  - Amazon DynamoDB (prefix: [`dynamodb`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_dynamodb.html))
  - Amazon EC2 Auto Scaling (prefix: [`autoscaling`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_autoscaling.html))
  - Amazon Elastic Container Registry (prefix: [`ecr`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecr.html))
  - Amazon Elastic Container Service (prefix: [`ecs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecs.html))
  - Amazon ElastiCache (prefix: [`elasticache`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_elasticache.html))
  - Amazon EventBridge (prefix: [`events`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_eventbridge.html))
  - Amazon EventBridge Pipes (prefix: [`pipes`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_pipes.html))
  - Amazon EventBridge Schemas (prefix: [`schemas`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_schemas.html))
  - Amazon Inspector Scan (prefix: [`inspector-scan`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector-scan.html))
  - Amazon Kinesis Data Streams (prefix: [`kinesis`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesis.html))
  - Amazon Kinesis Analytics (prefix: [`kinesisanalytics`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesisanalytics.html))
  - Amazon Q Business (prefix: [`qbusiness`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_qbusiness.html))
  - Amazon Relational Database Service (prefix: [`rds`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html))
  - Amazon Relational Database Service Data API (prefix: [`rds-data`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds-data.html))
  - AWS Resource Access Manager (prefix: [`ram`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ram.html))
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
  - AWS Secrets Manager (prefix: [`secretsmanager`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_secretsmanager.html))
  - AWS Security Token Service (prefix: [`sts`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_sts.html))
  - Service Quotas (prefix: [`servicequotas`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_service-quotas.html))
  - Amazon Simple Email Service (prefix: [`ses`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ses.html))
  - AWS Shield (prefix: [`shield`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_shield.html))
  - Amazon Simple Notification Service (prefix: [`sns`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_sns.html))
  - Amazon Simple Storage Service (prefix: [`s3`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html))
  - Amazon Simple Queue Service (prefix: [`sqs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_sqs.html))
  - AWS Step Functions (prefix: [`states`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_stepfunctions.html))
  - AWS Storage Gateway (prefix: [`storagegateway`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_storagegateway.html))
  - AWS Systems Manager Incident Manager Contacts (prefix: [`ssm-contacts`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-contacts.html))
  - Amazon Textract (prefix: [`textract`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_textract.html))
  - Amazon Transcribe (prefix: [`transcribe`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_transcribe.html))
  - AWS Transfer Family (prefix: [`transfer`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_transfer.html))
  - AWS WAF (prefix: [`wafv2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_wafv2.html))
  - Amazon WorkMail (prefix: [`workmail`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_workmail.html))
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
  - AWS ARC - Zonal Shift (prefix: [`arc-zonal-shift`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_arc-zonal-shift.html))
  - Amazon Athena (prefix: [`athena`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_athena.html))
  - AWS Auto Scaling (prefix: [`autoscaling-plans`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_autoscaling-plans.html))
  - AWS B2B Data Interchange (prefix: [`b2bi`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_b2bi.html))
  - AWS Batch (prefix: [`batch`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_batch.html))
  - AWS Cloud Map (prefix: [`servicediscovery`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_servicediscovery.html))
  - AWS CloudHSM (prefix: [`cloudhsmv2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudhsm.html))
  - Amazon CloudWatch Application Insights (prefix: [`applicationinsights`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-insights.html))
  - AWS CloudFormation (prefix: [`cloudformation`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudformation.html))
  - Amazon CloudWatch Internet Monitor (prefix: [`internetmonitor`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_internetmonitor.html))
  - Amazon CloudWatch Synthetics (prefix: [`synthetics`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_synthetics.html))
  - AWS CodeBuild (prefix: [`codebuild`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codebuild.html))
  - AWS CodeCommit (prefix: [`codecommit`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codecommit.html))
  - AWS CodePipeline (prefix: [`codepipeline`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codepipeline.html))
  - Amazon Cognito (prefix: [`cognito-identity`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cognito-identity.html))
  - Amazon Comprehend Medical (prefix: [`comprehendmedical`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_comprehendmedical.html))
  - AWS Compute Optimizer (prefix: [`compute-optimizer`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_compute-optimizer.html))
  - AWS Control Catalog (prefix: [`controlcatalog`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_controlcatalog.html))
  - AWS Cost Optimization Hub (prefix: [`cost-optimization-hub`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cost-optimization-hub.html))
  - Amazon Data Lifecycle Manager (prefix: [`dlm`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_dlm.html))
  - AWS Database Migration Service (prefix: [`dms`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_dms.html))
  - Amazon Detective (prefix: [`detective`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_detective.html))
  - AWS Directory Service (prefix: [`ds`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ds.html))
  - AWS Directory Service Data (prefix: [`ds-data`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ds-data.html))
  - Amazon DynamoDB (prefix: [`dynamodb`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_dynamodb.html))
  - Amazon EC2 Auto Scaling (prefix: [`autoscaling`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_autoscaling.html))
  - Amazon Elastic Container Registry (prefix: [`ecr`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecr.html))
  - Amazon Elastic Container Service (prefix: [`ecs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecs.html))
  - Amazon ElastiCache (prefix: [`elasticache`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_elasticache.html))
  - Amazon EventBridge (prefix: [`events`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_eventbridge.html))
  - Amazon EventBridge Pipes (prefix: [`pipes`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_pipes.html))
  - Amazon EventBridge Schemas (prefix: [`schemas`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_schemas.html))
  - Amazon Inspector Scan (prefix: [`inspector-scan`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector-scan.html))
  - Amazon Kinesis Data Streams (prefix: [`kinesis`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesis.html))
  - Amazon Kinesis Analytics (prefix: [`kinesisanalytics`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesisanalytics.html))
  - Amazon Q Business (prefix: [`qbusiness`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_qbusiness.html))
  - Amazon Relational Database Service (prefix: [`rds`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html))
  - Amazon Relational Database Service Data API (prefix: [`rds-data`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds-data.html))
  - AWS Resource Access Manager (prefix: [`ram`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ram.html))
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
  - AWS Secrets Manager (prefix: [`secretsmanager`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_secretsmanager.html))
  - AWS Security Token Service (prefix: [`sts`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_sts.html))
  - Service Quotas (prefix: [`servicequotas`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_service-quotas.html))
  - Amazon Simple Email Service (prefix: [`ses`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ses.html))
  - AWS Shield (prefix: [`shield`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_shield.html))
  - Amazon Simple Notification Service (prefix: [`sns`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_sns.html))
  - Amazon Simple Storage Service (prefix: [`s3`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html))
  - Amazon Simple Queue Service (prefix: [`sqs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_sqs.html))
  - AWS Step Functions (prefix: [`states`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_stepfunctions.html))
  - AWS Storage Gateway (prefix: [`storagegateway`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_storagegateway.html))
  - AWS Systems Manager Incident Manager Contacts (prefix: [`ssm-contacts`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-contacts.html))
  - Amazon Textract (prefix: [`textract`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_textract.html))
  - Amazon Transcribe (prefix: [`transcribe`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_transcribe.html))
  - AWS Transfer Family (prefix: [`transfer`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_transfer.html))
  - AWS WAF (prefix: [`wafv2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_wafv2.html))
  - Amazon WorkMail (prefix: [`workmail`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_workmail.html))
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

#### aws:VpceOrgPaths

Use this key to compare the AWS Organizations path for the VPC endpoint from which the request was made with the path that you specify in the policy. This condition key enables you to implement network perimeter controls at the organizational unit (OU) level, automatically scaling with your VPC endpoint usage as you add new endpoints within the specified OUs.
- **Availability** – This key is included in the request context when a request is made through a VPC endpoint and the VPC endpoint owner account is a member of an organization. The key is not included for requests made through other network paths or when the VPC endpoint owner account is not part of an organization.

  The following services support this key:
  - AWS Amplify (prefix: [`amplify`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amplify.html))
  - Amazon API Gateway (prefix: [`apigateway`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigateway.html))
  - AWS App Runner (prefix: [`apprunner`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_apprunner.html))
  - AWS AppConfig (prefix: [`appconfig`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_appconfig.html))
  - Application Auto Scaling (prefix: [`application-autoscaling`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-autoscaling.html))
  - AWS Application Discovery Service (prefix: [`discovery`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_discovery.html))
  - AWS ARC - Zonal Shift (prefix: [`arc-zonal-shift`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_arc-zonal-shift.html))
  - Amazon Athena (prefix: [`athena`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_athena.html))
  - AWS Auto Scaling (prefix: [`autoscaling-plans`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_autoscaling-plans.html))
  - AWS B2B Data Interchange (prefix: [`b2bi`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_b2bi.html))
  - AWS Batch (prefix: [`batch`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_batch.html))
  - AWS Cloud Map (prefix: [`servicediscovery`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_servicediscovery.html))
  - AWS CloudHSM (prefix: [`cloudhsmv2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudhsm.html))
  - Amazon CloudWatch Application Insights (prefix: [`applicationinsights`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-insights.html))
  - AWS CloudFormation (prefix: [`cloudformation`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudformation.html))
  - Amazon CloudWatch Internet Monitor (prefix: [`internetmonitor`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_internetmonitor.html))
  - Amazon CloudWatch Synthetics (prefix: [`synthetics`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_synthetics.html))
  - AWS CodeBuild (prefix: [`codebuild`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codebuild.html))
  - AWS CodeCommit (prefix: [`codecommit`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codecommit.html))
  - AWS CodePipeline (prefix: [`codepipeline`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_codepipeline.html))
  - Amazon Cognito (prefix: [`cognito-identity`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cognito-identity.html))
  - Amazon Comprehend Medical (prefix: [`comprehendmedical`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_comprehendmedical.html))
  - AWS Compute Optimizer (prefix: [`compute-optimizer`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_compute-optimizer.html))
  - AWS Control Catalog (prefix: [`controlcatalog`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_controlcatalog.html))
  - AWS Cost Optimization Hub (prefix: [`cost-optimization-hub`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_cost-optimization-hub.html))
  - Amazon Data Lifecycle Manager (prefix: [`dlm`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_dlm.html))
  - AWS Database Migration Service (prefix: [`dms`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_dms.html))
  - Amazon Detective (prefix: [`detective`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_detective.html))
  - AWS Directory Service (prefix: [`ds`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ds.html))
  - AWS Directory Service Data (prefix: [`ds-data`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ds-data.html))
  - Amazon DynamoDB (prefix: [`dynamodb`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_dynamodb.html))
  - Amazon EC2 Auto Scaling (prefix: [`autoscaling`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_autoscaling.html))
  - Amazon Elastic Container Registry (prefix: [`ecr`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecr.html))
  - Amazon Elastic Container Service (prefix: [`ecs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecs.html))
  - Amazon ElastiCache (prefix: [`elasticache`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_elasticache.html))
  - Amazon EventBridge (prefix: [`events`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_eventbridge.html))
  - Amazon EventBridge Pipes (prefix: [`pipes`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_pipes.html))
  - Amazon EventBridge Schemas (prefix: [`schemas`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_schemas.html))
  - Amazon Inspector Scan (prefix: [`inspector-scan`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector-scan.html))
  - Amazon Kinesis Data Streams (prefix: [`kinesis`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesis.html))
  - Amazon Kinesis Analytics (prefix: [`kinesisanalytics`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesisanalytics.html))
  - Amazon Q Business (prefix: [`qbusiness`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_qbusiness.html))
  - Amazon Relational Database Service (prefix: [`rds`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html))
  - Amazon Relational Database Service Data API (prefix: [`rds-data`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds-data.html))
  - AWS Resource Access Manager (prefix: [`ram`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ram.html))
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
  - AWS Secrets Manager (prefix: [`secretsmanager`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_secretsmanager.html))
  - AWS Security Token Service (prefix: [`sts`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_sts.html))
  - Service Quotas (prefix: [`servicequotas`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_service-quotas.html))
  - Amazon Simple Email Service (prefix: [`ses`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ses.html))
  - AWS Shield (prefix: [`shield`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_shield.html))
  - Amazon Simple Notification Service (prefix: [`sns`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_sns.html))
  - Amazon Simple Storage Service (prefix: [`s3`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html))
  - Amazon Simple Queue Service (prefix: [`sqs`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_sqs.html))
  - AWS Step Functions (prefix: [`states`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_stepfunctions.html))
  - AWS Storage Gateway (prefix: [`storagegateway`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_storagegateway.html))
  - AWS Systems Manager Incident Manager Contacts (prefix: [`ssm-contacts`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-contacts.html))
  - Amazon Textract (prefix: [`textract`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_textract.html))
  - Amazon Transcribe (prefix: [`transcribe`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_transcribe.html))
  - AWS Transfer Family (prefix: [`transfer`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_transfer.html))
  - AWS WAF (prefix: [`wafv2`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_wafv2.html))
  - Amazon WorkMail (prefix: [`workmail`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_workmail.html))
  - AWS X-Ray (prefix: [`xray`](https://docs.aws.amazon.com/service-authorization/latest/reference/list_xray.html))
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String) (list)
- **Value type** – Multivalued
- **Example values** – `o-a1b2c3d4e5/r-ab12/ou-ab12-11111111/ou-ab12-22222222/`

Since `aws:VpceOrgPaths` is a multivalued condition key, you must use the `ForAnyValue` or `ForAllValues` set operators with [string condition operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String) for this key. The following Amazon S3 bucket policy example allows access only when requests come through VPC endpoints owned by accounts in specific organizational units:

##### JSON

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "AllowAccessFromSpecificOrgPaths",
      "Effect": "Allow",
      "Principal": {
        "AWS": "arn:aws:iam::{{111122223333}}:role/RoleName"
      },
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::{{amzn-s3-demo-bucket1}}/*",
      "Condition": {
        "ForAnyValue:StringLike": {
          "aws:VpceOrgPaths": [
            "{{o-a1b2c3d4e5}}/{{r-ab12}}/{{ou-ab12-11111111}}/{{ou-ab12-22222222}}/*",
            "{{o-a1b2c3d4e5}}/{{r-ab12}}/{{ou-ab12-11111111}}/{{ou-ab12-33333333}}/*"
          ]
        }
      }
    }
  ]
}
```

> [!NOTE]
> This condition key is currently supported for a select set of AWS services. Using this key with unsupported services can lead to unintended authorization results. Always scope the condition key to supported services in your policies.

Some AWS services access your resources from their networks when they act on your behalf. If you use such services, you will need to edit the above policy example to allow AWS services access your resources from outside your network. For more information on access patterns that need to be accounted for when enforcing access controls based on the request origin, see [Establish permissions guardrails using data perimeters](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_data-perimeters.html).

#### aws:VpcSourceIp

Use this key to compare the IP address from which a request was made with the IP address that you specify in the policy. In a policy, the key matches only if the request originates from the specified IP address and it goes through a VPC endpoint.
- **Availability** – This key is included in the request context only if the request is made using a VPC endpoint.
- **Data type** – [IP address](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_IPAddress)
- **Value type** – Single-valued

For more information, see [Control access to VPC endpoints using endpoint policies](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-endpoints-access.html) in the *Amazon VPC User Guide*. Similarly to using [aws:SourceVpc](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-sourcevpc), you must use [aws:ViaAWSService](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-viaawsservice) or [aws:CalledVia](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-calledvia) to allow requests made by AWS services using [forward access sessions (FAS)](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_forward_access_sessions.html). This is because the source IP of the initial request made using a VPC endpoint is not preserved in FAS requests.

> [!NOTE]
> `aws:VpcSourceIp` supports both IPv4 and IPv6 address or range of IP addresses. For a list of AWS services that support IPv6, see [AWS services that support IPv6](https://docs.aws.amazon.com/vpc/latest/userguide/aws-ipv6-support.html) in the *Amazon VPC User Guide*.  

Always use the `aws:VpcSourceIp` condition key with the `aws:SourceVpc`, `aws:SourceVpce`, or `aws:SourceVpcArn` condition keys. If you don't, a policy might permit API calls from an unexpected VPC that uses the same or overlapping IP CIDR. This can happen because IP CIDRs from two unrelated VPCs can be the same or overlap.

> [!NOTE]
> When AWS services make calls to other AWS services on your behalf (service-to-service calls), certain network-specific authorization context is redacted. If your policy uses this condition key with `Deny` statements, AWS service principals might be unintentionally blocked. To allow AWS services to work properly while maintaining your security requirements, exclude service principals from your `Deny` statements by adding the `aws:PrincipalIsAWSService` condition key with a value of `false`.

### Properties of the resource

Use the following condition keys to compare details about the resource that is the target of the request with the resource properties that you specify in the policy.

#### aws:ResourceAccount

Use this key to compare the requested resource owner's [AWS account ID](https://docs.aws.amazon.com/general/latest/gr/acct-identifiers.html) with the resource account in the policy. You can then allow or deny access to that resource based on the account that owns the resource.
- **Availability** – This key is always included in the request context for most service actions. The following actions don't support this key:
  - AWS Audit Manager
    - `auditmanager:UpdateAssessmentFrameworkShare`
  - Amazon Detective
    - `detective:AcceptInvitation`
  - AWS Directory Service
    - `ds:AcceptSharedDirectory`
  - Amazon Elastic Block Store – All actions
  - Amazon EC2
    - `ec2:AcceptTransitGatewayPeeringAttachment`
    - `ec2:AcceptVpcEndpointConnections`
    - `ec2:AcceptVpcPeeringConnection`
    - `ec2:CreateTransitGatewayPeeringAttachment`
    - `ec2:CreateVpcEndpoint`
    - `ec2:CreateVpcPeeringConnection`
  - Amazon EventBridge
    - `events:PutEvents` – EventBridge `PutEvents` calls on an event bus in another account, if that event bus was configured as a cross-account EventBridge target before March 2, 2023. For more information, see [Grant permissions to allow events from other AWS accounts](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-cross-account.html#eb-receiving-events-from-another-account) in the *Amazon EventBridge User Guide*.
  - Amazon GuardDuty
    - `guardduty:AcceptAdministratorInvitation`
  - Amazon Macie
    - `macie2:AcceptInvitation`
  - Amazon OpenSearch Service
    - `es:AcceptInboundConnection`
  - Amazon Route 53
    - `route53:AssociateVpcWithHostedZone`
    - `route53:CreateVPCAssociationAuthorization`
  - AWS Security Hub CSPM
    - `securityhub:AcceptAdministratorInvitation`
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)
- **Value type** – Single-valued

> [!NOTE]
> For additional considerations for the above unsupported actions, see the [Data Perimeter Policy Examples](https://github.com/aws-samples/data-perimeter-policy-examples) repository.

This key is equal to the AWS account ID for the account with the resources evaluated in the request.

For most resources in your account, the [ARN](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_ARN) contains the owner account ID for that resource. For certain resources, such as Amazon S3 buckets, the resource ARN does not include the account ID. The following two examples show the difference between a resource with an account ID in the ARN, and an Amazon S3 ARN without an account ID:
- `arn:aws:iam::123456789012:role/AWSExampleRole` – IAM role created and owned within the account 123456789012. 
- `arn:aws:s3:::amzn-s3-demo-bucket2` – Amazon S3 bucket created and owned within the account `111122223333`, not displayed in the ARN.

Use the AWS console, or API, or CLI, to find all of your resources and corresponding ARNs.

You write a policy that denies permissions to resources based on the resource owner's account ID. For example, the following identity-based policy denies access to the *specified resource* if the resource does not belong to the *specified account*.

To use this policy, replace the *italicized placeholder text* with your account information. 

> [!IMPORTANT]
> This policy does not allow any actions. Instead, it uses the `Deny` effect which explicitly denies access to all of the resources listed in the statement that do not belong to the listed account. Use this policy in combination with other policies that allow access to specific resources.

##### JSON

Adapted (not in the official docs): the account ID segment of the `Resource` ARN is `*` so that the `Deny` applies to resources in every account and `aws:ResourceAccount` decides which are denied, and the Region segment is `*` so that the `Deny` applies in every Region (the source pins it to `us-east-1`).

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "DenyInteractionWithResourcesNotInSpecificAccount",
      "Action": "{{service}}:*",
      "Effect": "Deny",
      "Resource": [
        "arn:aws:{{service}}:*:*:{{*}}"
      ],
      "Condition": {
        "StringNotEquals": {
          "aws:ResourceAccount": [
            "{{111122223333}}"
          ]
        }
      }
    }
  ]
}
```

This policy denies access to all resources for a specific AWS service unless the specified AWS account owns the resource. 

> [!NOTE]
> Some AWS services require access to AWS owned resources that are hosted in another AWS account. Using `aws:ResourceAccount` in your identity-based policies might impact your identity's ability to access these resources.

Certain AWS services, such as AWS Data Exchange, rely on access to resources outside of your AWS accounts for normal operations. If you use the element `aws:ResourceAccount` in your policies, include additional statements to create exemptions for those services. The example policy [AWS: Deny access to Amazon S3 resources outside your account except AWS Data Exchange](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_resource_account_data_exch.html) demonstrates how to deny access based on the resource account while defining exceptions for service-owned resources.

Use this policy example as a template for creating your own custom policies. Refer to your service [documentation](https://docs.aws.amazon.com/index.html) for more information.

#### aws:ResourceOrgPaths

Use this key to compare the AWS Organizations path for the accessed resource to the path in the policy. In a policy, this condition key ensures that the resource belongs to an account member within the specified organization root or organizational units (OUs) in AWS Organizations. An AWS Organizations path is a text representation of the structure of an Organizations entity. For more information about using and understanding paths, see [Understand the AWS Organizations entity path](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed-view-data-orgs.html#access_policies_last-accessed-viewing-orgs-entity-path) 
- **Availability** – This key is included in the request context only if the account that owns the resource is a member of an organization. This global condition key does not support the following actions:
  - AWS Audit Manager
    - `auditmanager:UpdateAssessmentFrameworkShare`
  - Amazon Detective
    - `detective:AcceptInvitation`
  - AWS Directory Service
    - `ds:AcceptSharedDirectory`
  - Amazon Elastic Block Store – All actions
  - Amazon EC2
    - `ec2:AcceptTransitGatewayPeeringAttachment`
    - `ec2:AcceptVpcEndpointConnections`
    - `ec2:AcceptVpcPeeringConnection`
    - `ec2:CreateTransitGatewayPeeringAttachment`
    - `ec2:CreateVpcEndpoint`
    - `ec2:CreateVpcPeeringConnection`
  - Amazon EventBridge
    - `events:PutEvents` – EventBridge `PutEvents` calls on an event bus in another account, if that event bus was configured as a cross-account EventBridge target before March 2, 2023. For more information, see [Grant permissions to allow events from other AWS accounts](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-cross-account.html#eb-receiving-events-from-another-account) in the *Amazon EventBridge User Guide*.
  - Amazon GuardDuty
    - `guardduty:AcceptAdministratorInvitation`
  - Amazon Macie
    - `macie2:AcceptInvitation`
  - Amazon OpenSearch Service
    - `es:AcceptInboundConnection`
  - Amazon Route 53
    - `route53:AssociateVpcWithHostedZone`
    - `route53:CreateVPCAssociationAuthorization`
  - AWS Security Hub CSPM
    - `securityhub:AcceptAdministratorInvitation`
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String) (list)
- **Value type** – Multivalued

> [!NOTE]
> For additional considerations for the above unsupported actions, see the [Data Perimeter Policy Examples](https://github.com/aws-samples/data-perimeter-policy-examples) repository.

`aws:ResourceOrgPaths` is a multivalued condition key. Multivalued keys can have multiple values in the request context. You must use the `ForAnyValue` or `ForAllValues` set operators with [string condition operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String) for this key. For more information about multivalued condition keys, see [Set operators for multivalued context keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-single-vs-multi-valued-context-keys.html#reference_policies_condition-multi-valued-context-keys).

For example, the following condition returns `True` for resources that belong to the organization `o-a1b2c3d4e5`. When you include a wildcard, you must use the [StringLike](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html) condition operator.

```json
"Condition": { 
      "ForAnyValue:StringLike": {
             "aws:ResourceOrgPaths":["o-a1b2c3d4e5/*"]
   }
}
```

The following condition returns `True` for resources with the OU ID `ou-ab12-11111111`. It will match resources owned by accounts attached to the OU ou-ab12-11111111 or any of the child OUs.

```json
"Condition": { "ForAnyValue:StringLike" : {
     "aws:ResourceOrgPaths":["o-a1b2c3d4e5/r-ab12/ou-ab12-11111111/*"]
}}
```

The following condition returns `True` for resources owned by accounts attached directly to the OU ID `ou-ab12-22222222`, but not the child OUs. The following example uses the [StringEquals](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html) condition operator to specify the exact match requirement for the OU ID and not a wildcard match.

```json
"Condition": { "ForAnyValue:StringEquals" : {
     "aws:ResourceOrgPaths":["o-a1b2c3d4e5/r-ab12/ou-ab12-11111111/ou-ab12-22222222/"]
}}
```

> [!NOTE]
> Some AWS services require access to AWS owned resources that are hosted in another AWS account. Using `aws:ResourceOrgPaths` in your identity-based policies might impact your identity's ability to access these resources.

Certain AWS services, such as AWS Data Exchange, rely on access to resources outside of your AWS accounts for normal operations. If you use the `aws:ResourceOrgPaths` key in your policies, include additional statements to create exemptions for those services. The example policy [AWS: Deny access to Amazon S3 resources outside your account except AWS Data Exchange](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_resource_account_data_exch.html) demonstrates how to deny access based on the resource account while defining exceptions for service-owned resources. You can create a similar policy to restrict access to resources within an organizational unit (OU) using the `aws:ResourceOrgPaths` key, while accounting for service-owned resources.

Use this policy example as a template for creating your own custom policies. Refer to your service [documentation](https://docs.aws.amazon.com/index.html) for more information.

#### aws:ResourceOrgID

Use this key to compare the identifier of the organization in AWS Organizations to which the requested resource belongs with the identifier specified in the policy.
- **Availability** – This key is included in the request context only if the account that owns the resource is a member of an organization. This global condition key does not support the following actions:
  - AWS Audit Manager
    - `auditmanager:UpdateAssessmentFrameworkShare`
  - Amazon Detective
    - `detective:AcceptInvitation`
  - AWS Directory Service
    - `ds:AcceptSharedDirectory`
  - Amazon Elastic Block Store – All actions
  - Amazon EC2
    - `ec2:AcceptTransitGatewayPeeringAttachment`
    - `ec2:AcceptVpcEndpointConnections`
    - `ec2:AcceptVpcPeeringConnection`
    - `ec2:CreateTransitGatewayPeeringAttachment`
    - `ec2:CreateVpcEndpoint`
    - `ec2:CreateVpcPeeringConnection`
  - Amazon EventBridge
    - `events:PutEvents` – EventBridge `PutEvents` calls on an event bus in another account, if that event bus was configured as a cross-account EventBridge target before March 2, 2023. For more information, see [Grant permissions to allow events from other AWS accounts](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-cross-account.html#eb-receiving-events-from-another-account) in the *Amazon EventBridge User Guide*.
  - Amazon GuardDuty
    - `guardduty:AcceptAdministratorInvitation`
  - Amazon Macie
    - `macie2:AcceptInvitation`
  - Amazon OpenSearch Service
    - `es:AcceptInboundConnection`
  - Amazon Route 53
    - `route53:AssociateVpcWithHostedZone`
    - `route53:CreateVPCAssociationAuthorization`
  - AWS Security Hub CSPM
    - `securityhub:AcceptAdministratorInvitation`
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)
- **Value type** – Single-valued

> [!NOTE]
> For additional considerations for the above unsupported actions, see the [Data Perimeter Policy Examples](https://github.com/aws-samples/data-perimeter-policy-examples) repository.

This global key returns the resource organization ID for a given request. It allows you to create rules that apply to all resources in an organization that are specified in the `Resource` element of an [identity-based policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_identity-vs-resource.html). You can specify the [organization ID](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_details.html) in the condition element. When you add and remove accounts, policies that include the `aws:ResourceOrgID` key automatically include the correct accounts and you don't have to manually update it.

For example, the following policy prevents the principal from adding objects to the `policy-genius-dev` resource unless the Amazon S3 resource belongs to the same organization as the principal making the request.

> [!IMPORTANT]
> This policy does not allow any actions. Instead, it uses the `Deny` effect which explicitly denies access to all of the resources listed in the statement that do not belong to the listed account. Use this policy in combination with other policies that allow access to specific resources.

##### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": {
        "Sid": "DenyPutObjectToS3ResourcesOutsideMyOrganization",
        "Effect": "Deny",
        "Action": "s3:PutObject",
        "Resource": "arn:aws:s3:::policy-genius-dev/*",
        "Condition": {
            "StringNotEquals": {
                "aws:ResourceOrgID": "${aws:PrincipalOrgID}"
            }
        }
    }
}
```

> [!NOTE]
> Some AWS services require access to AWS owned resources that are hosted in another AWS account. Using `aws:ResourceOrgID` in your identity-based policies might impact your identity's ability to access these resources.

Certain AWS services, such as AWS Data Exchange, rely on access to resources outside of your AWS accounts for normal operations. If you use the `aws:ResourceOrgID` key in your policies, include additional statements to create exemptions for those services. The example policy [AWS: Deny access to Amazon S3 resources outside your account except AWS Data Exchange](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_resource_account_data_exch.html) demonstrates how to deny access based on the resource account while defining exceptions for service-owned resources. You can create a similar policy to restrict access to resources within your organization using the `aws:ResourceOrgID` key, while accounting for service-owned resources.

Use this policy example as a template for creating your own custom policies. Refer to your service [documentation](https://docs.aws.amazon.com/index.html) for more information.

In the following video, learn more about how you might use the `aws:ResourceOrgID` condition key in a policy.

[![AWS Videos](https://img.youtube.com/vi/cWVW0xAiWwc/0.jpg)](https://www.youtube.com/watch?v=cWVW0xAiWwc)

#### aws:ResourceTag/*tag-key*

Use this key to compare the tag key-value pair that you specify in the policy with the key-value pair attached to the resource. For example, you could require that access to a resource is allowed only if the resource has the attached tag key `"Dept"` with the value `"Marketing"`. For more information, see [Controlling access to AWS resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html#access_tags_control-resources).
- **Availability** – This key is included in the request context when the requested resource already has attached tags or in requests that create a resource with an attached tag. This key is returned only for resources that [support authorization based on tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-services-that-work-with-iam.html). There is one context key for each tag key-value pair.
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)
- **Value type** – Single-valued

This context key is formatted `"aws:ResourceTag/{{tag-key}}":"{{tag-value}}"` where {{tag-key}} and {{tag-value}} are a tag key and value pair. Tag keys are not case-sensitive. This means that if you specify `"aws:ResourceTag/TagKey1": "Value1"` in the condition element of your policy, then the condition matches a resource tag key named either `TagKey1` or `tagkey1`, but not both. Values in these tag key/value pairs are case-sensitive. This means that if you specify `"aws:ResourceTag/TagKey1": "Production"` in the condition element of your policy, then the condition matches a resource tag value named `Production` but it would not match `production` or `PRODUCTION`.

For examples of using the `aws:ResourceTag` key to control access to IAM resources, see [Controlling access to AWS resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html#access_tags_control-resources).

For examples of using the `aws:ResourceTag` key to control access to other AWS resources, see [Controlling access to AWS resources using tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html).

For a tutorial on using the `aws:ResourceTag` condition key for attribute based access control (ABAC), see [IAM tutorial: Define permissions to access AWS resources based on tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_attribute-based-access-control.html).

### Properties of the request

Use the following condition keys to compare details about the request itself and the contents of the request with the request properties that you specify in the policy. 

## Notes

- Adapted (not in the official docs): in the same `DenyInteractionWithResourcesNotInSpecificAccount` example the Region segment of the `Resource` ARN is `*` instead of `us-east-1`; with the Region pinned, resources of other accounts in other Regions would not match and would not be denied.
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Part 2 of 3 of https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html (input lines 1194-2026 of the twin).
- Some example policies are intentionally broad (for example a wildcard `Resource`, `Principal` or `Action`) and must be narrowed for real use.
- Mechanical change (MD051): in-page fragment links were made absolute URLs of this page; the wording is unchanged.
- Adapted (not in the official docs): in the `DenyInteractionWithResourcesNotInSpecificAccount` example the source `Resource` is "arn:aws:{{service}}:{{us-east-1}}:{{111122223333}}:{{*}}", which limits the `Deny` to resources in the allowed account itself, so a request for a resource in another account is never denied; the account ID segment is now `*`.

## Related

- [AWS global condition context keys (part 1 of 3)](./reference-policies-condition-keys-1.md)
- [AWS global condition context keys (part 3 of 3)](./reference-policies-condition-keys-3.md)
- [IAM JSON policy elements: Condition operators](./reference-policies-elements-condition-operators.md)
- [Single-valued vs. multivalued context keys](./reference-policies-condition-single-vs-multi-valued-context-keys.md)
- [IAM JSON policy elements: Condition](./reference-policies-elements-condition.md)
- [IAM policy elements: Variables and tags](./reference-policies-variables.md)
- [Reference](./README.md)
