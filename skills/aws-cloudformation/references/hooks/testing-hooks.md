---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/testing-hooks.html
---

# Testing a custom Hook in your AWS account

## Signature / Usage

Now that you've coded your handler functions that correspond to an invocation point, it's time to test your custom Hook on a CloudFormation stack.

The Hook failure mode is set to `FAIL` if the CloudFormation template didn't provision an S3 bucket with the following:

- The Amazon S3 bucket encryption is set.
- The Amazon S3 bucket key is enabled for the bucket.
- The encryption algorithm set for the Amazon S3 bucket is the correct algorithm required.
- The AWS Key Management Service key ID is set.

In the following example, create a template called `my-failed-bucket-stack.yml` with a stack name of `my-hook-stack` that fails the stack configuration and stops before the resource provisions.

### Testing Hooks by provisioning a stack

#### Example 1: To provision a stack

**Provision a non-compliant stack**

1. Author a template that specifies an S3 bucket. For example, `my-failed-bucket-stack.yml`.

   ```yaml
   AWSTemplateFormatVersion: 2010-09-09
   Resources:
     S3Bucket:
       Type: AWS::S3::Bucket
       Properties: {}
   ```

1. Create a stack, and specify your template in the AWS Command Line Interface (AWS CLI). In the following example, specify the stack name as `my-hook-stack` and the template name as `my-failed-bucket-stack.yml`.

   ```sh
   $ aws cloudformation create-stack \
     --stack-name {{my-hook-stack}} \
     --template-body {{file://my-failed-bucket-stack.yml}}
   ```

1. (Optional) View your stack progress by specifying your stack name. In the following example, specify the stack name `my-hook-stack`.

   ```sh
   $ aws cloudformation describe-stack-events \
     --stack-name {{my-hook-stack}}
   ```

   Use the `describe-stack-events` operation to see the Hook failure while creating the bucket. The following is an example output of the command.

   ```json
   {
       "StackEvents": [
       ...
           {
               "StackId": "arn:aws:cloudformation:us-west-2:123456789012:stack/my-hook-stack/2c693970-f57e-11eb-a0fb-061a2a83f0b9",
               "EventId": "S3Bucket-CREATE_FAILED-2021-08-04T23:47:03.305Z",
               "StackName": "my-hook-stack",
               "LogicalResourceId": "S3Bucket",
               "PhysicalResourceId": "",
               "ResourceType": "AWS::S3::Bucket",
               "Timestamp": "2021-08-04T23:47:03.305000+00:00",
               "ResourceStatus": "CREATE_FAILED",
               "ResourceStatusReason": "The following hook(s) failed: [MyCompany::Testing::MyTestHook]",
               "ResourceProperties": "{}",
               "ClientRequestToken": "Console-CreateStack-abe71ac2-ade4-a762-0499-8d34d91d6a92"
           },
       ...
       ]
   }
   ```

   *Results*: The Hook invocation failed the stack configuration and stopped the resource from provisioning.

**Use a CloudFormation template to pass Hook validation**

1. To create a stack and pass the Hook validation, update the template so that your resource uses an encrypted S3 bucket. This example uses the template `my-encrypted-bucket-stack.yml`.

   ```yaml
   AWSTemplateFormatVersion: 2010-09-09
   Description: |
     This CloudFormation template provisions an encrypted S3 Bucket
   Resources:
     EncryptedS3Bucket:
       Type: AWS::S3::Bucket
       Properties:
         BucketName: !Sub encryptedbucket-${AWS::Region}-${AWS::AccountId}
         BucketEncryption:
           ServerSideEncryptionConfiguration:
             - ServerSideEncryptionByDefault:
                 SSEAlgorithm: 'aws:kms'
                 KMSMasterKeyID: !Ref EncryptionKey
               BucketKeyEnabled: true
     EncryptionKey:
       Type: AWS::KMS::Key
       DeletionPolicy: Retain
       Properties:
         Description: KMS key used to encrypt the resource type artifacts
         EnableKeyRotation: true
         KeyPolicy:
           Version: 2012-10-17
           Statement:
             - Sid: Enable full access for owning account
               Effect: Allow
               Principal:
                 AWS: !Ref AWS::AccountId
               Action: 'kms:*'
               Resource: '*'
   Outputs:
     EncryptedBucketName:
       Value: !Ref EncryptedS3Bucket
   ```

> [!NOTE]
> Hooks won't be invoked for skipped resources.

1. Create a stack and specify your template. In this example, the stack name is `my-encrypted-bucket-stack`.

   ```sh
   $ aws cloudformation create-stack \
     --stack-name {{my-encrypted-bucket-stack}} \
     --template-body {{file://my-encrypted-bucket-stack.yml}} \
   ```

1. (Optional) View your stack progress by specifying the stack name.

   ```sh
   $ aws cloudformation describe-stack-events \
     --stack-name {{my-encrypted-bucket-stack}}
   ```

   Use the `describe-stack-events` command to view the response. The following is an example of the `describe-stack-events` command.

   ```json
   {
       "StackEvents": [
       ...
           {
               "StackId": "arn:aws:cloudformation:us-west-2:123456789012:stack/my-encrypted-bucket-stack/82a97150-f57a-11eb-8eb2-06a6bdcc7779",
               "EventId": "EncryptedS3Bucket-CREATE_COMPLETE-2021-08-04T23:23:20.973Z",
               "StackName": "my-encrypted-bucket-stack",
               "LogicalResourceId": "EncryptedS3Bucket",
               "PhysicalResourceId": "encryptedbucket-us-west-2-123456789012",
               "ResourceType": "AWS::S3::Bucket",
               "Timestamp": "2021-08-04T23:23:20.973000+00:00",
               "ResourceStatus": "CREATE_COMPLETE",
               "ResourceProperties": "{\"BucketName\":\"encryptedbucket-us-west-2-123456789012\",\"BucketEncryption\":{\"ServerSideEncryptionConfiguration\":[{\"BucketKeyEnabled\":\"true\",\"ServerSideEncryptionByDefault\":{\"SSEAlgorithm\":\"aws:kms\",\"KMSMasterKeyID\":\"{{ENCRYPTION_KEY_ARN}}\"}}]}}",
               "ClientRequestToken": "Console-CreateStack-39df35ac-ca00-b7f6-5661-4e917478d075"
           },
           {
               "StackId": "arn:aws:cloudformation:us-west-2:123456789012:stack/my-encrypted-bucket-stack/82a97150-f57a-11eb-8eb2-06a6bdcc7779",
               "EventId": "EncryptedS3Bucket-CREATE_IN_PROGRESS-2021-08-04T23:22:59.410Z",
               "StackName": "my-encrypted-bucket-stack",
               "LogicalResourceId": "EncryptedS3Bucket",
               "PhysicalResourceId": "encryptedbucket-us-west-2-123456789012",
               "ResourceType": "AWS::S3::Bucket",
               "Timestamp": "2021-08-04T23:22:59.410000+00:00",
               "ResourceStatus": "CREATE_IN_PROGRESS",
               "ResourceStatusReason": "Resource creation Initiated",
               "ResourceProperties": "{\"BucketName\":\"encryptedbucket-us-west-2-123456789012\",\"BucketEncryption\":{\"ServerSideEncryptionConfiguration\":[{\"BucketKeyEnabled\":\"true\",\"ServerSideEncryptionByDefault\":{\"SSEAlgorithm\":\"aws:kms\",\"KMSMasterKeyID\":\"{{ENCRYPTION_KEY_ARN}}\"}}]}}",
               "ClientRequestToken": "Console-CreateStack-39df35ac-ca00-b7f6-5661-4e917478d075"
           },
           {
               "StackId": "arn:aws:cloudformation:us-west-2:123456789012:stack/my-encrypted-bucket-stack/82a97150-f57a-11eb-8eb2-06a6bdcc7779",
               "EventId": "EncryptedS3Bucket-6516081f-c1f2-4bfe-a0f0-cefa28679994",
               "StackName": "my-encrypted-bucket-stack",
               "LogicalResourceId": "EncryptedS3Bucket",
               "PhysicalResourceId": "",
               "ResourceType": "AWS::S3::Bucket",
               "Timestamp": "2021-08-04T23:22:58.349000+00:00",
               "ResourceStatus": "CREATE_IN_PROGRESS",
               "ResourceStatusReason": "Hook invocations complete.  Resource creation initiated",
               "ClientRequestToken": "Console-CreateStack-39df35ac-ca00-b7f6-5661-4e917478d075"
           },
       ...
       ]
   }
   ```

   *Results*: CloudFormation successfully created the stack. The Hook's logic verified that the `AWS::S3::Bucket` resource contained server-side encryption before provisioning the resource.

#### Example 2: To provision a stack

**Provision a non-compliant stack**

1. Author a template that specifies an S3 bucket. For example `aes256-bucket.yml`.

   ```yaml
   AWSTemplateFormatVersion: 2010-09-09
   Description: |
     This CloudFormation template provisions an encrypted S3 Bucket
   Resources:
     EncryptedS3Bucket:
       Type: AWS::S3::Bucket
       Properties:
         BucketName: !Sub encryptedbucket-${AWS::Region}-${AWS::AccountId}
         BucketEncryption:
           ServerSideEncryptionConfiguration:
             - ServerSideEncryptionByDefault:
                 SSEAlgorithm: AES256
               BucketKeyEnabled: true
   Outputs:
     EncryptedBucketName:
       Value: !Ref EncryptedS3Bucket
   ```

1. Create a stack, and specify your template in the AWS CLI. In the following example, specify the stack name as `my-hook-stack` and the template name as `aes256-bucket.yml`.

   ```sh
   $ aws cloudformation create-stack \
     --stack-name {{my-hook-stack}} \
     --template-body {{file://aes256-bucket.yml}}
   ```

1. (Optional) View your stack progress by specifying your stack name. In the following example, specify the stack name `my-hook-stack`.

   ```sh
   $ aws cloudformation describe-stack-events \
     --stack-name {{my-hook-stack}}
   ```

   Use the `describe-stack-events` operation to see the Hook failure while creating the bucket. The following is an example output of the command.

   ```json
   {
       "StackEvents": [
       ...
           {
               "StackId": "arn:aws:cloudformation:us-west-2:123456789012:stack/my-hook-stack/2c693970-f57e-11eb-a0fb-061a2a83f0b9",
               "EventId": "S3Bucket-CREATE_FAILED-2021-08-04T23:47:03.305Z",
               "StackName": "my-hook-stack",
               "LogicalResourceId": "S3Bucket",
               "PhysicalResourceId": "",
               "ResourceType": "AWS::S3::Bucket",
               "Timestamp": "2021-08-04T23:47:03.305000+00:00",
               "ResourceStatus": "CREATE_FAILED",
               "ResourceStatusReason": "The following hook(s) failed: [MyCompany::Testing::MyTestHook]",
               "ResourceProperties": "{}",
               "ClientRequestToken": "Console-CreateStack-abe71ac2-ade4-a762-0499-8d34d91d6a92"
           },
       ...
       ]
   }
   ```

   *Results*: The Hook invocation failed the stack configuration and stopped the resource from provisioning. The stack failed due to the S3 bucket encryption configured incorrectly. The Hook type configuration requires `aws:kms` while this bucket uses `AES256`.

**Use a CloudFormation template to pass Hook validation**

1. To create a stack and pass the Hook validation, update the template so that your resource uses an encrypted S3 bucket. This example uses the template `kms-bucket-and-queue.yml`.

   ```yaml
   AWSTemplateFormatVersion: 2010-09-09
   Description: |
     This CloudFormation template provisions an encrypted S3 Bucket
   Resources:
     EncryptedS3Bucket:
       Type: AWS::S3::Bucket
       Properties:
         BucketName: !Sub encryptedbucket-${AWS::Region}-${AWS::AccountId}
         BucketEncryption:
           ServerSideEncryptionConfiguration:
             - ServerSideEncryptionByDefault:
                 SSEAlgorithm: 'aws:kms'
                 KMSMasterKeyID: !Ref EncryptionKey
               BucketKeyEnabled: true
     EncryptedQueue:
       Type: AWS::SQS::Queue
       Properties:
         QueueName: !Sub encryptedqueue-${AWS::Region}-${AWS::AccountId}
         KmsMasterKeyId: !Ref EncryptionKey
     EncryptionKey:
       Type: AWS::KMS::Key
       DeletionPolicy: Retain
       Properties:
         Description: KMS key used to encrypt the resource type artifacts
         EnableKeyRotation: true
         KeyPolicy:
           Version: 2012-10-17
           Statement:
             - Sid: Enable full access for owning account
               Effect: Allow
               Principal:
                 AWS: !Ref AWS::AccountId
               Action: 'kms:*'
               Resource: '*'
   Outputs:
     EncryptedBucketName:
       Value: !Ref EncryptedS3Bucket
     EncryptedQueueName:
       Value: !Ref EncryptedQueue
   ```

> [!NOTE]
> Hooks won't be invoked for skipped resources.

1. Create a stack and specify your template. In this example, the stack name is `my-encrypted-bucket-stack`.

   ```sh
   $ aws cloudformation create-stack \
     --stack-name {{my-encrypted-bucket-stack}} \
     --template-body {{file://kms-bucket-and-queue.yml}}
   ```

1. (Optional) View your stack progress by specifying the stack name.

   ```sh
   $ aws cloudformation describe-stack-events \
     --stack-name {{my-encrypted-bucket-stack}}
   ```

   Use the `describe-stack-events` command to view the response. The following is an example of the `describe-stack-events` command.

   ```json
   {
       "StackEvents": [
       ...
           {
               "StackId": "arn:aws:cloudformation:us-west-2:123456789012:stack/my-encrypted-bucket-stack/82a97150-f57a-11eb-8eb2-06a6bdcc7779",
               "EventId": "EncryptedS3Bucket-CREATE_COMPLETE-2021-08-04T23:23:20.973Z",
               "StackName": "my-encrypted-bucket-stack",
               "LogicalResourceId": "EncryptedS3Bucket",
               "PhysicalResourceId": "encryptedbucket-us-west-2-123456789012",
               "ResourceType": "AWS::S3::Bucket",
               "Timestamp": "2021-08-04T23:23:20.973000+00:00",
               "ResourceStatus": "CREATE_COMPLETE",
               "ResourceProperties": "{\"BucketName\":\"encryptedbucket-us-west-2-123456789012\",\"BucketEncryption\":{\"ServerSideEncryptionConfiguration\":[{\"BucketKeyEnabled\":\"true\",\"ServerSideEncryptionByDefault\":{\"SSEAlgorithm\":\"aws:kms\",\"KMSMasterKeyID\":\"{{ENCRYPTION_KEY_ARN}}\"}}]}}",
               "ClientRequestToken": "Console-CreateStack-39df35ac-ca00-b7f6-5661-4e917478d075"
           },
           {
               "StackId": "arn:aws:cloudformation:us-west-2:123456789012:stack/my-encrypted-bucket-stack/82a97150-f57a-11eb-8eb2-06a6bdcc7779",
               "EventId": "EncryptedS3Bucket-CREATE_IN_PROGRESS-2021-08-04T23:22:59.410Z",
               "StackName": "my-encrypted-bucket-stack",
               "LogicalResourceId": "EncryptedS3Bucket",
               "PhysicalResourceId": "encryptedbucket-us-west-2-123456789012",
               "ResourceType": "AWS::S3::Bucket",
               "Timestamp": "2021-08-04T23:22:59.410000+00:00",
               "ResourceStatus": "CREATE_IN_PROGRESS",
               "ResourceStatusReason": "Resource creation Initiated",
               "ResourceProperties": "{\"BucketName\":\"encryptedbucket-us-west-2-123456789012\",\"BucketEncryption\":{\"ServerSideEncryptionConfiguration\":[{\"BucketKeyEnabled\":\"true\",\"ServerSideEncryptionByDefault\":{\"SSEAlgorithm\":\"aws:kms\",\"KMSMasterKeyID\":\"{{ENCRYPTION_KEY_ARN}}\"}}]}}",
               "ClientRequestToken": "Console-CreateStack-39df35ac-ca00-b7f6-5661-4e917478d075"
           },
           {
               "StackId": "arn:aws:cloudformation:us-west-2:123456789012:stack/my-encrypted-bucket-stack/82a97150-f57a-11eb-8eb2-06a6bdcc7779",
               "EventId": "EncryptedS3Bucket-6516081f-c1f2-4bfe-a0f0-cefa28679994",
               "StackName": "my-encrypted-bucket-stack",
               "LogicalResourceId": "EncryptedS3Bucket",
               "PhysicalResourceId": "",
               "ResourceType": "AWS::S3::Bucket",
               "Timestamp": "2021-08-04T23:22:58.349000+00:00",
               "ResourceStatus": "CREATE_IN_PROGRESS",
               "ResourceStatusReason": "Hook invocations complete.  Resource creation initiated",
               "ClientRequestToken": "Console-CreateStack-39df35ac-ca00-b7f6-5661-4e917478d075"
           },
       ...
       ]
   }
   ```

   *Results*: CloudFormation successfully created the stack. The Hook's logic verified that the `AWS::S3::Bucket` resource contained server-side encryption before provisioning the resource.

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/testing-hooks.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/testing-hooks.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- The `{{...}}` markers in the code blocks are placeholders from the source (values to replace), so the blocks are not valid as written until the markers are replaced.

## Related

- [hooks](./README.md)
- [What are CloudFormation Hooks?](./what-is-cloudformation-hooks.md)
- [Disable and enable CloudFormation Hooks](./hooks-disable-enable.md)
- [View invocation results for CloudFormation Hooks](./hooks-view-invocations.md)
- [Create Hooks using CloudFormation templates](./creating-hooks-with-cloudformation.md)
- [Creating and managing CloudFormation Hooks](./creating-and-managing-hooks.md)
- [CloudFormation Hooks concepts](./hooks-concepts.md)
- [AWS-managed proactive controls](./proactive-controls-hooks.md)
- [Data protection and business continuity controls](./aws-managed-proactive-controls.md)
- [View findings from controls](./aws-managed-proactive-controls-findings.md)
- [Override controls for an operation](./aws-managed-proactive-controls-proceed.md)
- [Use controls with AI agents](./aws-managed-proactive-controls-ai-agents.md)
- [Enable controls across an organization](./aws-managed-proactive-controls-organization.md)
- [Security and compliance controls from the Control Catalog](./proactive-controls-control-catalog.md)
- [Activate a proactive control-based Hook in your account](./proactive-controls-hooks-activate-hooks.md)
- [Delete proactive control-based Hooks in your account](./proactive-controls-hooks-delete-hooks.md)
- [Guard Hooks](./guard-hooks.md)
- [Write Guard rules to evaluate resources for Guard Hooks](./guard-hooks-write-rules.md)
- [Prepare to create a Guard Hook](./guard-hooks-prepare-to-create-hook.md)
- [Activate a Guard Hook in your account](./guard-hooks-activate-hooks.md)
- [Delete Guard Hooks in your account](./guard-hooks-delete-hooks.md)
- [Lambda Hooks](./lambda-hooks.md)
- [Create Lambda functions to evaluate resources for Lambda Hooks](./lambda-hooks-create-lambda-function.md)
- [Prepare to create a Lambda Hook](./lambda-hooks-prepare-to-create-hook.md)
- [Activate a Lambda Hook in your account](./lambda-hooks-activate-hooks.md)
- [View logs for the Lambda Hooks in your account](./lambda-hooks-view-logs.md)
- [Delete Lambda Hooks in your account](./lambda-hooks-delete-hooks.md)
- [Developing custom Hooks using the CloudFormation CLI](./hooks-develop.md)
- [Prerequisites for developing custom CloudFormation Hooks](./hooks-prerequisites.md)
- [Initiating a custom CloudFormation Hooks project](./hooks-init.md)
- [Modeling custom CloudFormation Hooks](./hooks-model.md)
- [Modeling custom CloudFormation Hooks using Python](./hooks-model-python.md)
- [Registering a custom Hook with CloudFormation](./registering-hooks.md)
- [Updating a custom Hook](./updating-registered-hook.md)
- [Deregistering a custom Hook from the CloudFormation registry](./deregistering-hooks.md)
- [Specifying input data for use in contract tests](./hooks-input-data-contract-test.md)
- [Schema syntax reference for CloudFormation Hooks](./hooks-schema.md)
- [Hook configuration schema syntax reference](./hook-configuration-schema.md)
- [CloudFormation Hooks stack level filters](./hooks-stack-level-filtering.md)
- [CloudFormation Hooks target filters](./hooks-target-filtering.md)
- [Using wildcards with Hook target names](./wildcard-hook-targets.md)
- [Grant IAM permissions for CloudFormation Hooks](./grant-iam-permissions-for-hooks.md)
- [AWS KMS key policy and permissions for encrypting CloudFormation Hooks results at rest](./hooks-kms-key-policy.md)
- [Modeling custom CloudFormation Hooks](./hooks-model.md)
- [Modeling custom CloudFormation Hooks using Python](./hooks-model-python.md)
- [Registering a custom Hook with CloudFormation](./registering-hooks.md)
- [Updating a custom Hook](./updating-registered-hook.md)
- [Deregistering a custom Hook from the CloudFormation registry](./deregistering-hooks.md)
- [Specifying input data for use in contract tests](./hooks-input-data-contract-test.md)
- [Schema syntax reference for CloudFormation Hooks](./hooks-schema.md)
- [Hook configuration schema syntax reference](./hook-configuration-schema.md)
- [CloudFormation Hooks stack level filters](./hooks-stack-level-filtering.md)
- [CloudFormation Hooks target filters](./hooks-target-filtering.md)
- [Using wildcards with Hook target names](./wildcard-hook-targets.md)
- [Grant IAM permissions for CloudFormation Hooks](./grant-iam-permissions-for-hooks.md)
- [AWS KMS key policy and permissions for encrypting CloudFormation Hooks results at rest](./hooks-kms-key-policy.md)
