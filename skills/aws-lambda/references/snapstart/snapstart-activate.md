---
source: https://docs.aws.amazon.com/lambda/latest/dg/snapstart-activate.html
---

# Activating and managing Lambda SnapStart

## Signature / Usage

To use SnapStart, activate SnapStart on a new or existing Lambda Event Function. Then, publish and invoke a function version.

### Activating SnapStart (console)

**To activate SnapStart for an Event Function**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose the name of an Event Function.

1. Choose **Configuration**, and then choose **General configuration**.

1. On the **General configuration** pane, choose **Edit**.

1. On the **Edit basic settings** page, for **SnapStart**, choose **Published versions**.

1. Choose **Save**.

1. [Publish a function version](https://docs.aws.amazon.com/lambda/latest/dg/configuration-versions.html#configuration-versions-config). Lambda initializes your code, creates a snapshot of the initialized execution environment, and then caches the snapshot for low-latency access.

1. [Invoke the function version](https://docs.aws.amazon.com/lambda/latest/dg/configuration-versions.html#versioning-versions-using).

### Activating SnapStart (AWS CLI)

**To activate SnapStart for an existing Event Function**

1. Update the function configuration by running the [update-function-configuration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/update-function-configuration.html) command with the **--snap-start** option.

   ```
   aws lambda update-function-configuration \
     --function-name my-function \
     --snap-start ApplyOn=PublishedVersions
   ```

1. Publish a function version with the [publish-version](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/publish-version.html) command.

   ```
   aws lambda publish-version \
     --function-name my-function
   ```

1. Confirm that SnapStart is activated for the function version by running the [get-function-configuration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/get-function-configuration.html) command and specifying the version number. The following example specifies version 1.

   ```
   aws lambda get-function-configuration \
     --function-name my-function:{{1}}
   ```

   If the response shows that [OptimizationStatus](https://docs.aws.amazon.com/lambda/latest/api/API_SnapStartResponse.html) is `On` and [State](https://docs.aws.amazon.com/lambda/latest/api/API_GetFunctionConfiguration.html#lambda-GetFunctionConfiguration-response-State) is `Active`, then SnapStart is activated and a snapshot is available for the specified function version.

   ```
   "SnapStart": { 
       "ApplyOn": "PublishedVersions",
       "OptimizationStatus": "On"
    },
    "State": "Active",
   ```

1. Invoke the function version by running the [invoke](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/invoke.html) command and specifying the version. The following example invokes version 1.

   ```
   aws lambda invoke \
     --cli-binary-format raw-in-base64-out \
     --function-name my-function:{{1}} \
     --payload '{ "name": "Bob" }' \
     response.json
   ```

   The **cli-binary-format** option is required if you're using AWS CLI version 2. To make this the default setting, run `aws configure set cli-binary-format raw-in-base64-out`. For more information, see [AWS CLI supported global command line options](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-options.html#cli-configure-options-list) in the *AWS Command Line Interface User Guide for Version 2*.

**To activate SnapStart when you create a new Event Function**

1. Create a function by running the [create-function](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/create-function.html) command with the **--snap-start** option. For **--role**, specify the Amazon Resource Name (ARN) of your [execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html).

   > [!NOTE]
   > If you are using SnapStart with an container image function that uses base images other than Lambda's AWS base images for Java (version 11\+), Python (version 3.12\+), and .NET (version 8\+), follow the instructions at [Implementing SnapStart hooks for container images](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-runtime-hooks-custom.html) to make your image compatible with SnapStart.

   ```
   aws lambda create-function \
     --function-name {{my-function}} \
     --runtime "{{java25}}" \
     --zip-file fileb://my-function.zip \
     --handler my-function.handler \
     --role {{arn:aws:iam::111122223333:role/lambda-ex}} \
     --snap-start ApplyOn=PublishedVersions
   ```

1. Create a version with the [publish-version](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/publish-version.html) command.

   ```
   aws lambda publish-version \
     --function-name {{my-function}}
   ```

1. Confirm that SnapStart is activated for the function version by running the [get-function-configuration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/get-function-configuration.html) command and specifying the version number. The following example specifies version 1.

   ```
   aws lambda get-function-configuration \
     --function-name my-function:{{1}}
   ```

   If the response shows that [OptimizationStatus](https://docs.aws.amazon.com/lambda/latest/api/API_SnapStartResponse.html) is `On` and [State](https://docs.aws.amazon.com/lambda/latest/api/API_GetFunctionConfiguration.html#lambda-GetFunctionConfiguration-response-State) is `Active`, then SnapStart is activated and a snapshot is available for the specified function version.

   ```
   "SnapStart": { 
        "ApplyOn": "PublishedVersions",
        "OptimizationStatus": "On"
     },
     "State": "Active",
   ```

1. Invoke the function version by running the [invoke](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/invoke.html) command and specifying the version. The following example invokes version 1.

   ```
   aws lambda invoke \
     --cli-binary-format raw-in-base64-out \
     --function-name my-function:{{1}} \
     --payload '{ "name": "Bob" }' \
     response.json
   ```

   The **cli-binary-format** option is required if you're using AWS CLI version 2. To make this the default setting, run `aws configure set cli-binary-format raw-in-base64-out`. For more information, see [AWS CLI supported global command line options](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-options.html#cli-configure-options-list) in the *AWS Command Line Interface User Guide for Version 2*.

### Activating SnapStart (API)

**To activate SnapStart**

1. Do one of the following:
   - Create a new Event Function with SnapStart activated by using the [CreateFunction](https://docs.aws.amazon.com/lambda/latest/api/API_CreateFunction.html) API action with the [SnapStart](https://docs.aws.amazon.com/lambda/latest/api/API_SnapStart.html) parameter.
   - Activate SnapStart for an existing Event Function by using the [UpdateFunctionConfiguration](https://docs.aws.amazon.com/lambda/latest/api/API_UpdateFunctionConfiguration.html) action with the [SnapStart](https://docs.aws.amazon.com/lambda/latest/api/API_SnapStart.html) parameter.

1. Publish a function version with the [PublishVersion](https://docs.aws.amazon.com/lambda/latest/api/API_PublishVersion.html) action. Lambda initializes your code, creates a snapshot of the initialized execution environment, and then caches the snapshot for low-latency access.

1. Confirm that SnapStart is activated for the function version by using the [GetFunctionConfiguration](https://docs.aws.amazon.com/lambda/latest/api/API_GetFunctionConfiguration.html) action. Specify a version number to confirm that SnapStart is activated for that version. If the response shows that [OptimizationStatus](https://docs.aws.amazon.com/lambda/latest/api/API_SnapStartResponse.html) is `On` and [State](https://docs.aws.amazon.com/lambda/latest/api/API_GetFunctionConfiguration.html#lambda-GetFunctionConfiguration-response-State) is `Active`, then SnapStart is activated and a snapshot is available for the specified function version.

   ```
   "SnapStart": { 
           "ApplyOn": "PublishedVersions",
           "OptimizationStatus": "On"
        },
        "State": "Active",
   ```

1. Invoke the function version with the [Invoke](https://docs.aws.amazon.com/lambda/latest/api/API_Invoke.html) action.

### Lambda SnapStart and Event Function states

The following function states can occur when you use SnapStart.

**Pending**  
Lambda is initializing your code and taking a snapshot of the initialized execution environment. Any invocations or other API actions that operate on the function version fail.

**Active**  
Snapshot creation is complete and you can invoke the function. To use SnapStart, you must invoke the published function version, not the unpublished version ($LATEST).

**Inactive**  
The `Inactive` state can occur when Lambda periodically regenerates function snapshots to apply software updates. In this instance, if your function fails to initialize, the function can enter an `Inactive` state.  
For functions using a Java runtime, Lambda deletes snapshots after 14 days without an invocation. If you invoke the function version after 14 days, Lambda returns a `SnapStartNotReadyException` response and begins initializing a new snapshot. Wait until the function version reaches the `Active` state, and then invoke it again.

**Failed**  
Lambda encountered an error when running the initialization code or creating the snapshot.

### Updating a snapshot

Lambda creates a snapshot for each published function version. To update a snapshot, publish a new function version.

### Using SnapStart with AWS SDKs

To make AWS SDK calls from your function, Lambda generates an ephemeral set of credentials by assuming your function's execution role. These credentials are available as environment variables during your function's invocation. You don't need to provide credentials for the SDK directly in code. By default, the credential provider chain sequentially checks each place where you can set credentials and chooses the first available—usually the environment variables (`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, and `AWS_SESSION_TOKEN`).

> [!NOTE]
> When SnapStart is activated, the Lambda runtime automatically uses the container credentials (`AWS_CONTAINER_CREDENTIALS_FULL_URI` and `AWS_CONTAINER_AUTHORIZATION_TOKEN`) instead of the access key environment variables. This prevents credentials from expiring before the function is restored.

### Using SnapStart with CloudFormation, AWS SAM, and AWS CDK
- **AWS CloudFormation:** Declare the [SnapStart](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-lambda-function-snapstart.html) entity in your template.
- **AWS Serverless Application Model (AWS SAM):** Declare the [SnapStart](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-function.html#sam-function-snapstart) property in your template.
- **AWS Cloud Development Kit (AWS CDK):** Use the [SnapStartProperty](https://docs.aws.amazon.com/cdk/api/v2/java/software/amazon/awscdk/services/lambda/CfnFunction.SnapStartProperty.html) type.

### Deleting snapshots

Lambda deletes snapshots when:
- You delete the function or function version.
- **Java runtimes only** — You don't invoke the function version for 14 days. After 14 days without an invocation, the function version transitions to the [Inactive](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-activate.html#snapstart-function-states) state. If you invoke the function version after 14 days, Lambda returns a `SnapStartNotReadyException` response and begins initializing a new snapshot. Wait until the function version reaches the [Active](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-activate.html#snapstart-function-states) state, and then invoke it again.

Lambda removes all resources associated with deleted snapshots in compliance with the General Data Protection Regulation (GDPR).

### Security model for Lambda SnapStart

AWS Lambda SnapStart supports encryption at rest. Lambda encrypts snapshots with an AWS KMS key. By default, Lambda uses an AWS managed key. If this default behavior suits your workflow, then you don't need to set up anything else.

Otherwise, you can use the `--kms-key-arn` option in the [create-function](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/create-function.html) or [update-function-configuration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/update-function-configuration.html) command to provide an AWS KMS customer managed key. You might do this to control rotation of the KMS key or to meet the requirements of your organization for managing KMS keys. Customer managed keys incur standard AWS KMS charges. For more information, see [AWS Key Management Service pricing](https://aws.amazon.com/kms/pricing/).

If your Event Function is also a durable function, the customer managed key that encrypts SnapStart snapshots is independent of the customer managed key that encrypts durable execution data. For more information, see [Encrypting AWS Lambda durable execution data](https://docs.aws.amazon.com/lambda/latest/dg/durable-encryption.html).

When you delete a SnapStart function or function version, all `Invoke` requests to that function or function version fail. Lambda removes all resources associated with deleted snapshots in compliance with the General Data Protection Regulation (GDPR).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/snapstart-activate.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/snapstart-activate.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/lambda/latest/dg/snapstart-security.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/snapstart-security.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Security model for Lambda SnapStart" (decision 2026-12-02).
- Adapted (not in the official docs): in-page links of the form `(#fragment)` were changed to `(<this page URL>#fragment)` so that the fragments stay valid in this page layout.
- Caution: the snapshot of a SnapStart function is encrypted at rest with an AWS KMS key (an AWS managed key by default, or a customer managed key set with `--kms-key-arn`), and deleting a function or function version makes all `Invoke` requests to it fail (as the merged page states).

## Related

- [README](./README.md)
- [Improving startup performance with Lambda SnapStart](./snapstart.md)
- [Handling uniqueness with Lambda SnapStart](./snapstart-uniqueness.md)
