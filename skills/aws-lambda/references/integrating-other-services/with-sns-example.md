---
source: https://docs.aws.amazon.com/lambda/latest/dg/with-sns-example.html
---

# Tutorial: Using AWS Lambda with Amazon Simple Notification Service

## Signature / Usage

In this tutorial, you use a Lambda Event Function in one AWS account to subscribe to an Amazon Simple Notification Service (Amazon SNS) topic in a separate AWS account. When you publish messages to your Amazon SNS topic, your Lambda Event Function reads the contents of the message and outputs it to Amazon CloudWatch Logs. To complete this tutorial, you use the AWS Command Line Interface (AWS CLI).

To complete this tutorial, you perform the following steps:
- In **account A**, create an Amazon SNS topic.
- In **account B**, create a Lambda Event Function that reads messages from the topic.
- In **account B**, create a subscription to the topic.
- Publish messages to the Amazon SNS topic in **account A** and confirm that the Lambda Event Function in **account B** outputs them to CloudWatch Logs.

By completing these steps, you learn how to configure an Amazon SNS topic to invoke a Lambda Event Function. You also learn how to create an AWS Identity and Access Management (IAM) policy that gives permission for a resource in another AWS account to invoke Lambda.

In the tutorial, you use two separate AWS accounts. The AWS CLI commands illustrate this by using two named profiles called `accountA` and `accountB`, each configured for use with a different AWS account. To learn how to configure the AWS CLI to use different profiles, see [Configuration and credential file settings](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.html) in the *AWS Command Line Interface User Guide for Version 2*. Be sure to configure the same default AWS Region for both profiles.

If the AWS CLI profiles you create for the two AWS accounts use different names, or if you use the default profile and one named profile, modify the AWS CLI commands in the following steps as needed.

### Prerequisites

#### Install the AWS Command Line Interface

If you have not yet installed the AWS Command Line Interface, follow the steps at [Installing or updating the latest version of the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) to install it.

The tutorial requires a command line terminal or shell to run commands. In Linux and macOS, use your preferred shell and package manager.

> [!NOTE]
> In Windows, some Bash CLI commands that you commonly use with Lambda (such as `zip`) are not supported by the operating system's built-in terminals. To get a Windows-integrated version of Ubuntu and Bash, [install the Windows Subsystem for Linux](https://docs.microsoft.com/en-us/windows/wsl/install-win10).

### Create an Amazon SNS topic (account A)

**To create the topic**
- In **account A**, create an Amazon SNS standard topic using the following AWS CLI command.

  ```
  aws sns create-topic --name sns-topic-for-lambda --profile accountA
  ```

  You should see output similar to the following.

  ```
  {
      "TopicArn": "arn:aws:sns:us-west-2:123456789012:sns-topic-for-lambda"
  }
  ```

  Make a note of the Amazon Resource Name (ARN) of your topic. You'll need it later in the tutorial when you add permissions to your Lambda Event Function to subscribe to the topic.

### Create a function execution role (account B)

An execution role is an IAM role that grants a Lambda Event Function permission to access AWS services and resources. Before you create your function in **account B**, you create a role that gives the function basic permissions to write logs to CloudWatch Logs. We'll add the permissions to read from your Amazon SNS topic in a later step.

**To create an execution role**

1. In **account B** open the [roles page](https://console.aws.amazon.com/iam/home#/roles) in the IAM console.

1. Choose **Create role**.

1. For **Trusted entity type**, choose **AWS service**.

1. For **Use case**, choose **Lambda**.

1. Choose **Next**.

1. Add a basic permissions policy to the role by doing the following:

   1. In the **Permissions policies** search box, enter **AWSLambdaBasicExecutionRole**.

   1. Choose **Next**.

1. Finalize the role creation by doing the following:

   1. Under **Role details**, enter **lambda-sns-role** for **Role name**.

   1. Choose **Create role**.

### Create a Lambda Event Function (account B)

Create a Lambda Event Function that processes your Amazon SNS messages. The function code logs the message contents of each record to Amazon CloudWatch Logs.

This tutorial uses the Node.js 24 runtime, but we've also provided example code in other runtime languages. You can select the tab in the following box to see code for the runtime you're interested in. The JavaScript code you'll use in this step is in the first example shown in the **JavaScript** tab.

#### JavaScript

**SDK for JavaScript (v3)**  
 There's more on GitHub. Find the complete example and learn how to set up and run in the [Serverless examples](https://github.com/aws-samples/serverless-snippets/blob/main/integration-sns-to-lambda) repository.
Consuming an SNS event with Lambda using JavaScript.  

```javascript
// Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
// SPDX-License-Identifier: Apache-2.0
exports.handler = async (event, context) => {
  for (const record of event.Records) {
    await processMessageAsync(record);
  }
  console.info("done");
};

async function processMessageAsync(record) {
  try {
    const message = JSON.stringify(record.Sns.Message);
    console.log(`Processed message ${message}`);
    await Promise.resolve(1); //Placeholder for actual async work
  } catch (err) {
    console.error("An error occurred");
    throw err;
  }
}
```
Consuming an SNS event with Lambda using TypeScript.  

```javascript
// Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
// SPDX-License-Identifier: Apache-2.0
import { SNSEvent, Context, SNSHandler, SNSEventRecord } from "aws-lambda";

export const functionHandler: SNSHandler = async (
  event: SNSEvent,
  context: Context
): Promise<void> => {
  for (const record of event.Records) {
    await processMessageAsync(record);
  }
  console.info("done");
};

async function processMessageAsync(record: SNSEventRecord): Promise<any> {
  try {
    const message: string = JSON.stringify(record.Sns.Message);
    console.log(`Processed message ${message}`);
    await Promise.resolve(1); //Placeholder for actual async work
  } catch (err) {
    console.error("An error occurred");
    throw err;
  }
}
```

#### Python

**SDK for Python (Boto3)**  
 There's more on GitHub. Find the complete example and learn how to set up and run in the [Serverless examples](https://github.com/aws-samples/serverless-snippets/tree/main/integration-sns-to-lambda) repository.
Consuming an SNS event with Lambda using Python.  

```python
# Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
# SPDX-License-Identifier: Apache-2.0
def lambda_handler(event, context):
    for record in event['Records']:
        process_message(record)
    print("done")

def process_message(record):
    try:
        message = record['Sns']['Message']
        print(f"Processed message {message}")
        # TODO; Process your record here

    except Exception as e:
        print("An error occurred")
        raise e
```

#### Rust

**SDK for Rust**  
 There's more on GitHub. Find the complete example and learn how to set up and run in the [Serverless examples](https://github.com/aws-samples/serverless-snippets/tree/main/integration-sns-to-lambda) repository.
Consuming an SNS event with Lambda using Rust.  

```rust
// Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
// SPDX-License-Identifier: Apache-2.0
use aws_lambda_events::event::sns::SnsEvent;
use aws_lambda_events::sns::SnsRecord;
use lambda_runtime::{run, service_fn, Error, LambdaEvent};
use tracing::info;

// Built with the following dependencies:
//  aws_lambda_events = { version = "0.10.0", default-features = false, features = ["sns"] }
//  lambda_runtime = "0.8.1"
//  tokio = { version = "1", features = ["macros"] }
//  tracing = { version = "0.1", features = ["log"] }
//  tracing-subscriber = { version = "0.3", default-features = false, features = ["fmt"] }

async fn function_handler(event: LambdaEvent<SnsEvent>) -> Result<(), Error> {
    for event in event.payload.records {
        process_record(&event)?;
    }

    Ok(())
}

fn process_record(record: &SnsRecord) -> Result<(), Error> {
    info!("Processing SNS Message: {}", record.sns.message);

    // Implement your record handling code here.

    Ok(())
}

#[tokio::main]
async fn main() -> Result<(), Error> {
    tracing_subscriber::fmt()
        .with_max_level(tracing::Level::INFO)
        .with_target(false)
        .without_time()
        .init();

    run(service_fn(function_handler)).await
}
```

**To create the Event Function**

1. Create a directory for the project, and then switch to that directory.

   ```
   mkdir sns-tutorial
   cd sns-tutorial
   ```

1. Copy the sample JavaScript code into a new file named `index.js`.

1. Create a deployment package using the following `zip` command.

   ```
   zip function.zip index.js
   ```

1. Run the following AWS CLI command to create your Lambda Event Function in **account B**.

   ```
   aws lambda create-function --function-name Function-With-SNS \
       --zip-file fileb://function.zip --handler index.handler --runtime nodejs24.x \
       --role arn:aws:iam::{{<AccountB_ID>}}:role/lambda-sns-role  \
       --timeout 60 --profile accountB
   ```

   You should see output similar to the following.

   ```
   {
       "FunctionName": "Function-With-SNS",
       "FunctionArn": "arn:aws:lambda:us-west-2:123456789012:function:Function-With-SNS",
       "Runtime": "nodejs24.x",
       "Role": "arn:aws:iam::123456789012:role/lambda_basic_role",
       "Handler": "index.handler",
       ...
       "RuntimeVersionConfig": {
           "RuntimeVersionArn": "arn:aws:lambda:us-west-2::runtime:7d5f06b69c951da8a48b926ce280a9daf2e8bb1a74fc4a2672580c787d608206"
       }
   }
   ```

1. Record the Amazon Resource Name (ARN) of your function. You'll need it later in the tutorial when you add permissions to allow Amazon SNS to invoke your function.

### Add permissions to Event Function (account B)

For Amazon SNS to invoke your function, you need to grant it permission in a statement on a [resource-based policy](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html). You add this statement using the AWS CLI `add-permission` command.

**To grant Amazon SNS permission to invoke your Event Function**
- In **account B**, run the following AWS CLI command using the ARN for your Amazon SNS topic you recorded earlier.

  ```
  aws lambda add-permission --function-name Function-With-SNS \
      --source-arn arn:aws:sns:{{us-east-1:<AccountA_ID>}}:sns-topic-for-lambda \
      --statement-id function-with-sns --action "lambda:InvokeFunction" \
      --principal sns.amazonaws.com --profile accountB
  ```

  You should see output similar to the following.

  ```
  {
      "Statement": "{\"Condition\":{\"ArnLike\":{\"AWS:SourceArn\":
        \"arn:aws:sns:us-east-1:<AccountA_ID>:sns-topic-for-lambda\"}},
        \"Action\":[\"lambda:InvokeFunction\"],
        \"Resource\":\"arn:aws:lambda:us-east-1:<AccountB_ID>:function:Function-With-SNS\",
        \"Effect\":\"Allow\",\"Principal\":{\"Service\":\"sns.amazonaws.com\"},
        \"Sid\":\"function-with-sns\"}"
  }
  ```

> [!NOTE]
> If the account with the Amazon SNS topic is hosted in an [opt-in AWS Region](https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-regions.html), you need to specify the region in the principal. For example, if you're working with an Amazon SNS topic in the Asia Pacific (Hong Kong) region, you need to specify `sns.ap-east-1.amazonaws.com` instead of `sns.amazonaws.com` for the principal.

### Grant cross-account permission for Amazon SNS subscription (account A)

For your Lambda Event Function in **account B** to subscribe to the Amazon SNS topic you created in **account A**, you need to grant permission for **account B** to subscribe to your topic. You grant this permission using the AWS CLI `add-permission` command.

**To grant permission for account B to subscribe to the topic**
- In **account A**, run the following AWS CLI command. Use the ARN for the Amazon SNS topic you recorded earlier.

  Adapted (not in the official docs): removed the two spaces after the line-continuation backslash on the second line, so that the backslash continues the command.

  ```
  aws sns add-permission --label lambda-access --aws-account-id {{<AccountB_ID>}} \
      --topic-arn arn:aws:sns:{{us-east-1:<AccountA_ID>}}:sns-topic-for-lambda \
      --action-name Subscribe ListSubscriptionsByTopic --profile accountA
  ```

### Create a subscription (account B)

In **account B**, you now subscribe your Lambda Event Function to the Amazon SNS topic you created at the beginning of the tutorial in **account A**. When a message is sent to this topic (`sns-topic-for-lambda`), Amazon SNS invokes your Lambda Event Function `Function-With-SNS` in **account B**.

**To create a subscription**
- In **account B**, run the following AWS CLI command. Use your default region you created your topic in and the ARNs for your topic and Lambda Event Function.

  ```
  aws sns subscribe --protocol lambda \
      --region {{us-east-1}} \
      --topic-arn arn:aws:sns:{{us-east-1:<AccountA_ID>}}:sns-topic-for-lambda \
      --notification-endpoint arn:aws:lambda:{{us-east-1:<AccountB_ID>}}:function:Function-With-SNS \
      --profile accountB
  ```

  You should see output similar to the following.

  ```
  {
      "SubscriptionArn": "arn:aws:sns:us-east-1:<AccountA_ID>:sns-topic-for-lambda:5d906xxxx-7c8x-45dx-a9dx-0484e31c98xx"
  }
  ```

### Publish messages to topic (account A and account B)

Now that your Lambda Event Function in **account B** is subscribed to your Amazon SNS topic in **account A**, it's time to test your setup by publishing messages to your topic. To confirm that Amazon SNS has invoked your Lambda Event Function, you use CloudWatch Logs to view your function's output.

**To publish a message to your topic and view your Event Function's output**

1. Enter `Hello World` into a text file and save it as `message.txt`.

1. From the same directory you saved your text file in, run the following AWS CLI command in **account A**. Use the ARN for your own topic.

   ```
   aws sns publish --message file://message.txt --subject Test \
       --topic-arn arn:aws:sns:{{us-east-1:<AccountA_ID>}}:sns-topic-for-lambda \
       --profile accountA
   ```

   This returns a message ID with a unique identifier, indicating that Amazon SNS has accepted the message. Amazon SNS then attempts to deliver the message to the topic's subscribers. To confirm that Amazon SNS has invoked your Lambda Event Function, use CloudWatch Logs to view your function's output:

1. In **account B**, open the [Log groups](https://console.aws.amazon.com/cloudwatch/home#logsV2:log-groups) page of the Amazon CloudWatch console.

1. Choose the log group for your function (`/aws/lambda/Function-With-SNS`).

1. Choose the most recent log stream.

1. If your function was correctly invoked, you'll see output similar to the following showing the contents of the message you published to your topic.

   ```
   2023-07-31T21:42:51.250Z c1cba6b8-ade9-4380-aa32-d1a225da0e48 INFO Processed message Hello World
   2023-07-31T21:42:51.250Z c1cba6b8-ade9-4380-aa32-d1a225da0e48 INFO done
   ```

### Clean up your resources

You can now delete the resources that you created for this tutorial, unless you want to retain them. By deleting AWS resources that you're no longer using, you prevent unnecessary charges to your AWS account.

In **Account A**, clean up your Amazon SNS topic.

**To delete the Amazon SNS topic**

1. Open the [Topics page](https://console.aws.amazon.com/sns/home#topics:) of the Amazon SNS console.

1. Select the topic you created.

1. Choose **Delete**.

1. Enter **delete me** in the text input field.

1. Choose **Delete**.

In **Account B**, clean up your execution role, Lambda Event Function, and Amazon SNS subscription.

**To delete the execution role**

1. Open the [Roles page](https://console.aws.amazon.com/iam/home#/roles) of the IAM console.

1. Select the execution role that you created.

1. Choose **Delete**.

1. Enter the name of the role in the text input field and choose **Delete**.

**To delete the Lambda Event Function**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Select the Event Function that you created.

1. Choose **Actions**, **Delete**.

1. Type **confirm** in the text input field and choose **Delete**.

**To delete the Amazon SNS subscription**

1. Open the [Subscriptions page](https://console.aws.amazon.com/sns/home#subscriptions:) of the Amazon SNS console.

1. Select the subscription you created.

1. Choose **Delete**, **Delete**.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/with-sns-example.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/with-sns-example.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Dropped languages: .NET, Go, Java, PHP, Ruby (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Caution: the console step enters **AWSLambdaBasicExecutionRole** in the **Permissions policies** search box but does not say to select the policy; the console procedure of https://docs.aws.amazon.com/lambda/latest/dg/with-s3-tutorial.html (retrieved 2026-12-02) has the step "In the search results, select the check box for" the policy it searched for.
- Adapted from the official docs: in the `aws sns add-permission` command, the two spaces after the line-continuation backslash on the second line are removed (the source has `\  `), because a backslash followed by spaces does not continue the command.

## Related

- [integrating-other-services](./README.md)
- [with-sns](./with-sns.md)
