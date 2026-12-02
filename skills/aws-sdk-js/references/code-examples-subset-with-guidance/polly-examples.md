---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/polly-examples.html
---

# Amazon Polly examples

## Signature / Usage

**This Node.js code example shows:**

- Upload audio recorded using Amazon Polly to Amazon S3

### The scenario

In this example, a series of Node.js modules are used to automatically upload audio recorded using Amazon Polly to Amazon S3 using this method of the Amazon Polly client class (`PollyClient`); Amazon S3 is only the output destination (`OutputS3BucketName`):

Adapted (not in the official docs): the source attributes the method to the Amazon S3 client class; `StartSpeechSynthesisTaskCommand` is an Amazon Polly operation, and the code uses `PollyClient`, not `S3Client`.

- [`StartSpeechSynthesisTaskCommand`](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/Package/-aws-sdk-client-polly/Class/StartSpeechSynthesisTaskCommand/)

### Prerequisite tasks

To set up and run this example, you must first complete these tasks:

- Set up a project environment to run Node JavaScript examples by following the instructions on [GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/tree/master/javascriptv3/example_code/polly/README.md).
- Create a shared configurations file with your user credentials. For more information about providing a shared credentials file, see [Shared config and credentials files](https://docs.aws.amazon.com/sdkref/latest/guide/file-format.html) in the *AWS SDKs and Tools Reference Guide*.
- Create an AWS Identity and Access Management (IAM) Unauthenticated Amazon Cognito user role with `polly:SynthesizeSpeech`, `polly:StartSpeechSynthesisTask` and `s3:PutObject` (on the output bucket) permissions, and an Amazon Cognito identity pool with the IAM role attached to it.

> [!NOTE]
> This example uses Amazon Cognito, but if you are not using Amazon Cognito then your AWS user must have following IAM permissions policy

Adapted (not in the official docs): `polly:StartSpeechSynthesisTask` (required by `StartSpeechSynthesisTaskCommand`) and `s3:PutObject` on the output bucket are added; replace `BUCKET_NAME` with the bucket in `OutputS3BucketName`. Polly writes the audio to the bucket through the calling identity's permissions on that bucket.

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Action": [
        "mobileanalytics:PutEvents",
        "cognito-sync:*"
      ],
      "Resource": "*",
      "Effect": "Allow"
    },
    {
      "Action": [
        "polly:SynthesizeSpeech",
        "polly:StartSpeechSynthesisTask"
      ],
      "Resource": "*",
      "Effect": "Allow"
    },
    {
      "Action": "s3:PutObject",
      "Resource": "arn:aws:s3:::BUCKET_NAME/*",
      "Effect": "Allow"
    }
  ]
}
```

### Create the AWS resources using the CloudFormation

CloudFormation enables you to create and provision AWS infrastructure deployments predictably and repeatedly. For more information about CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/).

To create the CloudFormation stack:

1. Install and configure the AWS CLI following the instructions in the [AWS CLI User Guide](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html).

1. Create a file named `setup.yaml` in the root directory of your project folder, and copy the content [here on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/javascriptv3/example_code/polly/general-examples/src/setup.yaml) into it.

> [!NOTE]
> The CloudFormation template was generated using the AWS CDK available [here on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/resources/cdk/javascript_example_code_polly_aws_service/). For more information about the AWS CDK, see the [AWS Cloud Development Kit (AWS CDK) Developer Guide](https://docs.aws.amazon.com/cdk/latest/guide/).

1. Run the following command from the command line, replacing {{STACK\_NAME}} with a unique name for the stack.

> [!IMPORTANT]
> The stack name must be unique within an AWS Region and AWS account. You can specify up to 128 characters, and numbers and hyphens are allowed.

   ```javascript
   aws cloudformation create-stack --stack-name STACK_NAME --template-body file://setup.yaml --capabilities CAPABILITY_IAM
   ```

   For more information on the `create-stack` command parameters, see the [AWS CLI Command Reference guide](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/create-stack.html), and the [CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-cli-creating-stack.html).

1. Navigate to the CloudFormation management console, choose **Stacks**, choose the stack name, and choose the **Resources** tab to view a list of the created resources.

### Create the Polly client module

Adapted (not in the official docs): the source does not show how `./libs/pollyClient.js` is created; it is added so that the import in the example resolves. Install `@aws-sdk/client-polly` and `@aws-sdk/credential-providers`, create a `libs` directory next to the example module, and create a Node.js module with the file name `pollyClient.js`. Replace {{REGION}} with your AWS Region and {{IDENTITY\_POOL\_ID}} with the `IdentityPoolId` of the Amazon Cognito identity pool created for this example. If you do not use Amazon Cognito, omit `credentials` and rely on the default provider chain (shared credentials file).

```javascript
import { PollyClient } from "@aws-sdk/client-polly";
import { fromCognitoIdentityPool } from "@aws-sdk/credential-providers";

const REGION = "REGION"; // For example, "us-east-1".
const IDENTITY_POOL_ID = "IDENTITY_POOL_ID"; // The IdentityPoolId of your identity pool.

export const pollyClient = new PollyClient({
  region: REGION,
  credentials: fromCognitoIdentityPool({
    clientConfig: { region: REGION },
    identityPoolId: IDENTITY_POOL_ID,
  }),
});
```

### Upload audio recorded using Amazon Polly to Amazon S3

Create a Node.js module with the file name `polly_synthesize_to_s3.js`. Make sure to configure the SDK as previously shown, including installing the required clients and packages. In the code, enter the {{REGION}}, and the {{BUCKET\_NAME}}. To access Amazon Polly, create an `Polly` client service object. Replace {{"IDENTITY\_POOL\_ID"}} with the `IdentityPoolId` from the **Sample page** of the Amazon Cognito identity pool you created for this example. This is also passed to each client object.

Call the `StartSpeechSynthesisTaskCommand` method of the Amazon Polly client service object synthesize the voice message and upload it to the Amazon S3 bucket.

```javascript
import { StartSpeechSynthesisTaskCommand } from "@aws-sdk/client-polly";
import { pollyClient } from "./libs/pollyClient.js";

// Create the parameters
const params = {
  OutputFormat: "mp3",
  OutputS3BucketName: "videoanalyzerbucket",
  Text: "Hello David, How are you?",
  TextType: "text",
  VoiceId: "Joanna",
  SampleRate: "22050",
};

const run = async () => {
  try {
    await pollyClient.send(new StartSpeechSynthesisTaskCommand(params));
    console.log(`Success, audio file added to ${params.OutputS3BucketName}`);
  } catch (err) {
    console.log("Error putting object", err);
  }
};
run();
```

This sample code can be found [here on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/master/javascriptv3/example_code/polly/general-examples/src/polly_synthesize_to_s3.js).

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/polly-examples.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/polly-examples.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)
- Mechanical change (MD039): spaces inside link text such as `[ GitHub]` were removed; the wording is unchanged.
- The Note shows a deliberately broad IAM policy (`"Resource": "*"`, `cognito-sync:*`, `mobileanalytics:PutEvents`), and the prerequisite grants the Polly and S3 permissions to the unauthenticated Amazon Cognito role. These are example-only; scope Resource and Action down for real use.
- Adapted from the official docs: the source text says `StartSpeechSynthesisCommand` (does not exist) and grants only `polly:SynthesizeSpeech`, while the code calls `StartSpeechSynthesisTaskCommand`; the text now names the command used in the code and the policy and prerequisite add `polly:StartSpeechSynthesisTask` and `s3:PutObject` on the output bucket.
- The `aws cloudformation create-stack` fence is tagged `javascript` in the source; it is kept as written.
- The sentence in the third prerequisite that links to the "Create the AWS resources using the CloudFormation" section is omitted (the in-page anchor would break markdownlint MD051); the section itself is below.

## Related

- [code-examples-subset-with-guidance](./README.md)
- [SDK for JavaScript code examples](./sdk-code-samples.md)
- Adapted from the official docs: the source attributes `StartSpeechSynthesisTaskCommand` to the Amazon S3 client class; it is an Amazon Polly operation (`PollyClient`), and S3 is only the output bucket.
