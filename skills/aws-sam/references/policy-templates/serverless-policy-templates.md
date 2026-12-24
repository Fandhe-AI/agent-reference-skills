---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-policy-templates.html
---

# AWS SAM policy templates

## Signature / Usage

The AWS Serverless Application Model (AWS SAM) allows you to choose from a list of policy templates to scope the permissions of your Lambda Event Functions and AWS Step Functions state machines to the resources that are used by your application.

AWS SAM applications in the AWS Serverless Application Repository that use policy templates don't require any special customer acknowledgments to deploy the application from the AWS Serverless Application Repository.

If you want to request a new policy template to be added, do the following:

1. Submit a pull request against the policy\_templates.json source file in the `develop` branch of the AWS SAM GitHub project. You can find the source file in [policy\_templates.json](https://github.com/aws/serverless-application-model/blob/develop/samtranslator/policy_templates_data/policy_templates.json) on the GitHub website.

1. Submit an issue in the AWS SAM GitHub project that includes the reasons for your pull request and a link to the request. Use this link to submit a new issue: [AWS Serverless Application Model: Issues](https://github.com/aws/serverless-application-model/issues/new).

### Syntax

For every policy template you specify in your AWS SAM template file, you must always specify an object containing the policy template's placeholder values. If a policy template does not require any placeholder values, you must specify an empty object.

#### YAML

```yaml
MyFunction:
  Type: AWS::Serverless::Function
  Properties:
    Policies:
      - PolicyTemplateName1:        # Policy template with placeholder value
          Key1: Value1
      - PolicyTemplateName2: {}     # Policy template with no placeholder value
```

> [!NOTE]
> If you have set up a regular IAM policy or have managed policies through Lambda, the policy template could be set without using an empty object.

### Examples

#### Example 1: Policy template with placeholder values

The following example shows that the [SQSPollerPolicy](./serverless-policy-template-list.md#sqspollerpolicy) policy template expects a `QueueName` as a resource. The AWS SAM template retrieves the name of the "`MyQueue`" Amazon SQS queue, which you can create in the same application or requested as a parameter to the application.

Adapted (not in the official docs): the Markdown twin prefixes each line with a display line number, which the HTML page does not have; the numbers are removed.

```yaml
MyFunction:
  Type: 'AWS::Serverless::Function'
  Properties:
    CodeUri: ${codeuri}
    Handler: hello.handler
    Runtime: python2.7
    Policies:
      - SQSPollerPolicy:
          QueueName:
            !GetAtt MyQueue.QueueName
```

#### Example 2: Policy template with no placeholder values

The following example contains the [CloudWatchPutMetricPolicy](./serverless-policy-template-list.md#cloudwatchputmetricpolicy) policy template, which has no placeholder values.

> [!NOTE]
> Even though there are no placeholder values, you must specify an empty object, otherwise an error will result.

Adapted (not in the official docs): the Markdown twin prefixes each line with a display line number, which the HTML page does not have; the numbers are removed.

```yaml
MyFunction:
  Type: 'AWS::Serverless::Function'
  Properties:
    CodeUri: ${codeuri}
    Handler: hello.handler
    Runtime: python2.7
    Policies:
      - CloudWatchPutMetricPolicy: {}
```

#### Example 3: Policy template with placeholder values and a regular IAM policy

The following example contains the AmazonSQSFullAccess policy and [DynamoDBCrudPolicy](./serverless-policy-template-list.md#dynamodbcrudpolicy) policy template. The AmazonSQSFullAccess policy is an IAM policy and not a AWS SAM policy, so you don't have to specify an empty object as the policy would be directly passed to the CloudFormation.

Adapted (not in the official docs): the Markdown twin prefixes each line with a display line number, which the HTML page does not have; the numbers are removed, and the `//` comments are changed to `#`.

```yaml
MyFunction:
  Type: 'AWS::Serverless::Function'
  Properties:
    CodeUri: ${codeuri}
    Handler: hello.handler
    Runtime: python2.7
    Policies:
      - AmazonSQSFullAccess # IAM policy could be set without passing an empty object
      - DynamoDBCrudPolicy: # SAM specific policy, has a defined structure
           TableName:
             !Ref SampleTable
```

### Policy template table

The following is a table of the available policy templates.

| Policy Template | Description |
| --- | --- |
| [AcmGetCertificatePolicy](./serverless-policy-template-list.md#acmgetcertificatepolicy) | Gives a permission to read a certificate from AWS Certificate Manager. |
| [AMIDescribePolicy](./serverless-policy-template-list.md#amidescribepolicy) | Gives permission to describe Amazon Machine Images (AMIs). |
| [AthenaQueryPolicy](./serverless-policy-template-list.md#athenaquerypolicy) | Gives permissions to execute Athena queries. |
| [AWSSecretsManagerGetSecretValuePolicy](./serverless-policy-template-list.md#awssecretsmanagergetsecretvaluepolicy) | Gives permission to get the secret value for the specified AWS Secrets Manager secret. |
| [AWSSecretsManagerRotationPolicy](./serverless-policy-template-list.md#awssecretsmanagerrotationpolicy) | Gives permission to rotate a secret in AWS Secrets Manager. |
| [CloudFormationDescribeStacksPolicy](./serverless-policy-template-list.md#cloudformationdescribestackspolicy) | Gives permission to describe CloudFormation stacks. |
| [CloudWatchDashboardPolicy](./serverless-policy-template-list.md#cloudwatchdashboardpolicy) | Gives permissions to put metrics to operate on CloudWatch dashboards. |
| [CloudWatchDescribeAlarmHistoryPolicy](./serverless-policy-template-list.md#cloudwatchdescribealarmhistorypolicy) | Gives permission to describe CloudWatch alarm history. |
| [CloudWatchPutMetricPolicy](./serverless-policy-template-list.md#cloudwatchputmetricpolicy) | Gives permission to send metrics to CloudWatch. |
| [CodeCommitCrudPolicy](./serverless-policy-template-list.md#codecommitcrudpolicy) | Gives permissions to create/read/update/delete objects within a specific CodeCommit repository. |
| [CodeCommitReadPolicy](./serverless-policy-template-list.md#codecommitreadpolicy) | Gives permissions to read objects within a specific CodeCommit repository. |
| [CodePipelineLambdaExecutionPolicy](./serverless-policy-template-list.md#codepipelinelambdaexecutionpolicy) | Gives permission for a Lambda function invoked by CodePipeline to report the status of the job. |
| [CodePipelineReadOnlyPolicy](./serverless-policy-template-list.md#codepipelinereadonlypolicy) | Gives read permission to get details about a CodePipeline pipeline. |
| [ComprehendBasicAccessPolicy](./serverless-policy-template-list.md#comprehendbasicaccesspolicy) | Gives permission for detecting entities, key phrases, languages, and sentiments. |
| [CostExplorerReadOnlyPolicy](./serverless-policy-template-list.md#costexplorerreadonlypolicy) | Gives read-only permission to the read-only Cost Explorer APIs for billing history. |
| [DynamoDBBackupFullAccessPolicy](./serverless-policy-template-list.md#dynamodbbackupfullaccesspolicy) | Gives read and write permission to DynamoDB on-demand backups for a table. |
| [DynamoDBCrudPolicy](./serverless-policy-template-list.md#dynamodbcrudpolicy) | Gives create, read, update, and delete permissions to an Amazon DynamoDB table. |
| [DynamoDBReadPolicy](./serverless-policy-template-list.md#dynamodbreadpolicy) | Gives read-only permission to a DynamoDB table. |
| [DynamoDBReconfigurePolicy](./serverless-policy-template-list.md#dynamodbreconfigurepolicy) | Gives permission to reconfigure a DynamoDB table. |
| [DynamoDBRestoreFromBackupPolicy](./serverless-policy-template-list.md#dynamodbrestorefrombackuppolicy) | Gives permission to restore a DynamoDB table from backup. |
| [DynamoDBStreamReadPolicy](./serverless-policy-template-list.md#dynamodbstreamreadpolicy) | Gives permission to describe and read DynamoDB streams and records. |
| [DynamoDBWritePolicy](./serverless-policy-template-list.md#dynamodbwritepolicy) | Gives write-only permission to a DynamoDB table. |
| [EC2CopyImagePolicy](./serverless-policy-template-list.md#ec2copyimagepolicy) | Gives permission to copy Amazon EC2 images. |
| [EC2DescribePolicy](./serverless-policy-template-list.md#ec2describepolicy) | Gives permission to describe Amazon Elastic Compute Cloud (Amazon EC2) instances. |
| [EcsRunTaskPolicy](./serverless-policy-template-list.md#ecsruntaskpolicy) | Gives permission to start a new task for a task definition. |
| [EFSWriteAccessPolicy](./serverless-policy-template-list.md#efswriteaccesspolicy) | Gives permission to mount an Amazon EFS file system with write access. |
| [EKSDescribePolicy](./serverless-policy-template-list.md#eksdescribepolicy) | Gives permission to describe or list Amazon EKS clusters. |
| [ElasticMapReduceAddJobFlowStepsPolicy](./serverless-policy-template-list.md#elasticmapreduceaddjobflowstepspolicy) | Gives permission to add new steps to a running cluster. |
| [ElasticMapReduceCancelStepsPolicy](./serverless-policy-template-list.md#elasticmapreducecancelstepspolicy) | Gives permission to cancel a pending step or steps in a running cluster. |
| [ElasticMapReduceModifyInstanceFleetPolicy](./serverless-policy-template-list.md#elasticmapreducemodifyinstancefleetpolicy) | Gives permission to list details and modify capacities for instance fleets within a cluster. |
| [ElasticMapReduceModifyInstanceGroupsPolicy](./serverless-policy-template-list.md#elasticmapreducemodifyinstancegroupspolicy) | Gives permission to list details and modify settings for instance groups within a cluster. |
| [ElasticMapReduceSetTerminationProtectionPolicy](./serverless-policy-template-list.md#elasticmapreducesetterminationprotectionpolicy) | Gives permission to set termination protection for a cluster. |
| [ElasticMapReduceTerminateJobFlowsPolicy](./serverless-policy-template-list.md#elasticmapreduceterminatejobflowspolicy) | Gives permission to shut down a cluster. |
| [ElasticsearchHttpPostPolicy](./serverless-policy-template-list.md#elasticsearchhttppostpolicy) | Gives POST permission to Amazon OpenSearch Service. |
| [EventBridgePutEventsPolicy](./serverless-policy-template-list.md#eventbridgeputeventspolicy) | Gives permissions to send events to EventBridge. |
| [FilterLogEventsPolicy](./serverless-policy-template-list.md#filterlogeventspolicy) | Gives permission to filter CloudWatch Logs events from a specified log group. |
| [FirehoseCrudPolicy](./serverless-policy-template-list.md#firehosecrudpolicy) | Gives permission to create, write, update, and delete a Firehose delivery stream. |
| [FirehoseWritePolicy](./serverless-policy-template-list.md#firehosewritepolicy) | Gives permission to write to a Firehose delivery stream. |
| [KinesisCrudPolicy](./serverless-policy-template-list.md#kinesiscrudpolicy) | Gives permission to create, publish, and delete an Amazon Kinesis stream. |
| [KinesisStreamReadPolicy](./serverless-policy-template-list.md#kinesisstreamreadpolicy) | Gives permission to list and read an Amazon Kinesis stream. |
| [KMSDecryptPolicy](./serverless-policy-template-list.md#kmsdecryptpolicy) | Gives permission to decrypt with an AWS Key Management Service (AWS KMS) key. |
| [KMSEncryptPolicy](./serverless-policy-template-list.md#kmsencryptpolicy) | Gives permission to encrypt with an AWS Key Management Service (AWS KMS) key. |
| [LambdaInvokePolicy](./serverless-policy-template-list.md#lambdainvokepolicy) | Gives permission to invoke an AWS Lambda function, alias, or version. |
| [MobileAnalyticsWriteOnlyAccessPolicy](./serverless-policy-template-list.md#mobileanalyticswriteonlyaccesspolicy) | Gives write-only permission to put event data for all application resources. |
| [OrganizationsListAccountsPolicy](./serverless-policy-template-list.md#organizationslistaccountspolicy) | Gives read-only permission to list child account names and IDs. |
| [PinpointEndpointAccessPolicy](./serverless-policy-template-list.md#pinpointendpointaccesspolicy) | Gives permission to get and update endpoints for an Amazon Pinpoint application. |
| [PollyFullAccessPolicy](./serverless-policy-template-list.md#pollyfullaccesspolicy) | Gives full access permission to Amazon Polly lexicon resources. |
| [RekognitionDetectOnlyPolicy](./serverless-policy-template-list.md#rekognitiondetectonlypolicy) | Gives permission to detect faces, labels, and text. |
| [RekognitionFacesManagementPolicy](./serverless-policy-template-list.md#rekognitionfacesmanagementpolicy) | Gives permission to add, delete, and search faces in an Amazon Rekognition collection. |
| [RekognitionFacesPolicy](./serverless-policy-template-list.md#rekognitionfacespolicy) | Gives permission to compare and detect faces and labels. |
| [RekognitionLabelsPolicy](./serverless-policy-template-list.md#rekognitionlabelspolicy) | Gives permission to detect object and moderation labels. |
| [RekognitionNoDataAccessPolicy](./serverless-policy-template-list.md#rekognitionnodataaccesspolicy) | Gives permission to compare and detect faces and labels. |
| [RekognitionReadPolicy](./serverless-policy-template-list.md#rekognitionreadpolicy) | Gives permission to list and search faces. |
| [RekognitionWriteOnlyAccessPolicy](./serverless-policy-template-list.md#rekognitionwriteonlyaccesspolicy) | Gives permission to create collection and index faces. |
| [Route53ChangeResourceRecordSetsPolicy](./serverless-policy-template-list.md#route53changeresourcerecordsetspolicy) | Gives permission to change resource record sets in Route 53. |
| [S3CrudPolicy](./serverless-policy-template-list.md#s3crudpolicy) | Gives create, read, update, and delete permission to act on the objects in an Amazon S3 bucket. |
| [S3FullAccessPolicy](./serverless-policy-template-list.md#s3fullaccesspolicy) | Gives full access permission to act on the objects in an Amazon S3 bucket. |
| [S3ReadPolicy](./serverless-policy-template-list.md#s3readpolicy) | Gives read-only permission to read objects in an Amazon Simple Storage Service (Amazon S3) bucket. |
| [S3WritePolicy](./serverless-policy-template-list.md#s3writepolicy) | Gives write permission to write objects into an Amazon S3 bucket. |
| [SageMakerCreateEndpointConfigPolicy](./serverless-policy-template-list.md#sagemakercreateendpointconfigpolicy) | Gives permission to create an endpoint configuration in SageMaker AI. |
| [SageMakerCreateEndpointPolicy](./serverless-policy-template-list.md#sagemakercreateendpointpolicy) | Gives permission to create an endpoint in SageMaker AI. |
| [ServerlessRepoReadWriteAccessPolicy](./serverless-policy-template-list.md#serverlessreporeadwriteaccesspolicy) | Gives permission to create and list applications in the AWS Serverless Application Repository service. |
| [SESBulkTemplatedCrudPolicy](./serverless-policy-template-list.md#sesbulktemplatedcrudpolicy) | Gives permission to send email, templated email, templated bulk emails and verify identity. |
| [SESBulkTemplatedCrudPolicy\_v2](./serverless-policy-template-list.md#sesbulktemplatedcrudpolicy_v2) | Gives permission to send Amazon SES email, templated email, and templated bulk emails and to verify identity. |
| [SESCrudPolicy](./serverless-policy-template-list.md#sescrudpolicy) | Gives permission to send email and verify identity. |
| [SESEmailTemplateCrudPolicy](./serverless-policy-template-list.md#sesemailtemplatecrudpolicy) | Gives permission to create, get, list, update and delete Amazon SES email templates. |
| [SESSendBouncePolicy](./serverless-policy-template-list.md#sessendbouncepolicy) | Gives SendBounce permission to an Amazon Simple Email Service (Amazon SES) identity. |
| [SNSCrudPolicy](./serverless-policy-template-list.md#snscrudpolicy) | Gives permission to create, publish, and subscribe to Amazon SNS topics. |
| [SNSPublishMessagePolicy](./serverless-policy-template-list.md#snspublishmessagepolicy) | Gives permission to publish a message to an Amazon Simple Notification Service (Amazon SNS) topic. |
| [SQSPollerPolicy](./serverless-policy-template-list.md#sqspollerpolicy) | Gives permission to poll an Amazon Simple Queue Service (Amazon SQS) queue. |
| [SQSSendMessagePolicy](./serverless-policy-template-list.md#sqssendmessagepolicy) | Gives permission to send message to an Amazon SQS queue. |
| [SSMParameterReadPolicy](./serverless-policy-template-list.md#ssmparameterreadpolicy) | Gives permission to access a parameter from an Amazon EC2 Systems Manager (SSM) parameter store to load secrets in this account. Use when parameter name doesn't have slash prefix. |
| [SSMParameterWithSlashPrefixReadPolicy](./serverless-policy-template-list.md#ssmparameterwithslashprefixreadpolicy) | Gives permission to access a parameter from an Amazon EC2 Systems Manager (SSM) parameter store to load secrets in this account. Use when parameter name has slash prefix. |
| [StepFunctionsExecutionPolicy](./serverless-policy-template-list.md#stepfunctionsexecutionpolicy) | Gives permission to start a Step Functions state machine execution. |
| [TextractDetectAnalyzePolicy](./serverless-policy-template-list.md#textractdetectanalyzepolicy) | Gives access to detect and analyze documents with Amazon Textract. |
| [TextractGetResultPolicy](./serverless-policy-template-list.md#textractgetresultpolicy) | Gives access to get detected and analyzed documents from Amazon Textract. |
| [TextractPolicy](./serverless-policy-template-list.md#textractpolicy) | Gives full access to Amazon Textract. |
| [VPCAccessPolicy](./serverless-policy-template-list.md#vpcaccesspolicy) | Gives access to create, delete, describe, and detach elastic network interfaces. |

### Troubleshooting

#### SAM CLI error: "Must specify valid parameter values for policy template '\<policy-template-name\>'"

When executing `sam build`, you see the following error:

```text
"Must specify valid parameter values for policy template '<policy-template-name>'"
```

This means that you did not pass an empty object when declaring a policy template that does not have any placeholder values.

To fix this, declare the policy like the following example for [CloudWatchPutMetricPolicy](./serverless-policy-template-list.md#cloudwatchputmetricpolicy).

Adapted (not in the official docs): the Markdown twin prefixes each line with a display line number, which the HTML page does not have; the numbers are removed, and `Policies` is moved under an added `Properties:` key.

```yaml
MyFunction:
  Properties:
    Policies:
      - CloudWatchPutMetricPolicy: {}
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-policy-templates.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-policy-templates.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template section; the HTML anchors are omitted; callouts are written as GitHub alerts; links to the policy template list point to the page in this category, with fragments matching its headings; the angle brackets of the placeholder in the troubleshooting heading are escaped; the error message code block is marked as `text`; trailing spaces and repeated blank lines are removed.
- Adapted from the official docs: the display line numbers that the Markdown twin adds to four code blocks are removed, and those blocks are marked as `yaml` (the HTML page has no line numbers).
- Adapted from the official docs: in Example 3 the `//` comments are changed to `#`, because `//` does not start a comment in YAML; the Syntax example on the same page uses `#`.
- Adapted from the official docs: in the Troubleshooting example `Policies` is placed under `Properties:`, as in the Syntax example on the same page.
- Corrected from the official docs: the source says "AmazonSQSFullAcess" in the description of Example 3; the same paragraph and the example on https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-policy-templates.html (retrieved 2026-12-24) show `AmazonSQSFullAccess`.
- Deprecated: https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html (retrieved 2026-12-24) states "| Python 2.7 |  python2.7  | Amazon Linux |  Jul 15, 2021  |  Jul 15, 2021  |  May 30, 2022  |" in its "Deprecated runtimes" table; `python2.7` is used in the examples on this page.
- Source inconsistency: the table on this page says `ElasticsearchHttpPostPolicy` "Gives POST permission to Amazon OpenSearch Service.", while the [policy template list](./serverless-policy-template-list.md#elasticsearchhttppostpolicy) says "Gives POST and PUT permission to Amazon OpenSearch Service." and its statement allows both `es:ESHttpPost` and `es:ESHttpPut`.

## Related

- [README](./README.md)
- [AWS SAM policy template list](./serverless-policy-template-list.md)
- [AWS SAM permissions](../develop/sam-permissions.md)
- [Managing resource permissions with AWS SAM connectors](../develop/managing-permissions-connectors.md)
- [AWS::Serverless::Function](../resources-function/sam-resource-function.md)
- [AWS::Serverless::StateMachine](../resources-statemachine/sam-resource-statemachine.md)
