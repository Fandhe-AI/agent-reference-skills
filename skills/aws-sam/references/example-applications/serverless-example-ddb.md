---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-example-ddb.html
---

# Process DynamoDB events with AWS SAM

## Signature / Usage

With this example application, you build on what you learned in the overview and the Quick Start guide, and install another example application. This application consists of a Lambda Event Function that's invoked by a DynamoDB table event source. The Lambda function is very simple—it logs data that was passed in through the event source message.

This exercise shows you how to mimic event source messages that are passed to Lambda functions when they're invoked.

### Before you begin

Make sure that you've completed the required setup in the [Install the AWS SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-sam-cli.html).

### Step 1: Initialize the application

In this section, you download the application package, which consists of an AWS SAM template and application code.

**To initialize the application**

1. Run the following command at an AWS SAM CLI command prompt.

   ```
   sam init \
   --location gh:aws-samples/cookiecutter-aws-sam-dynamodb-python \
   --no-input
   ```

   Note that `gh:` in the command above gets expanded to the GitHub url `https://github.com/`.

1. Review the contents of the directory that the command created (`dynamodb_event_reader/`):
   - `template.yaml` – Defines two AWS resources that the Read DynamoDB application needs: a Lambda function and a DynamoDB table. The template also defines mapping between the two resources.
   - `read_dynamodb_event/` directory – Contains the DynamoDB application code.

### Step 2: Test the application locally

For local testing, use the AWS SAM CLI to generate a sample DynamoDB event and invoke the Lambda function:

```
sam local generate-event dynamodb update | sam local invoke --event - ReadDynamoDBEvent
```

The `generate-event` command creates a test event source message like the messages that are created when all components are deployed to the AWS Cloud. This event source message is piped to the Lambda function ReadDynamoDBEvent.

Verify that the expected messages are printed to the console, based on the source code in `app.py`.

### Step 3: Package the application

After testing your application locally, you use the AWS SAM CLI to create a deployment package, which you use to deploy the application to the AWS Cloud.

**To create a Lambda deployment package**

1. Create an S3 bucket in the location where you want to save the packaged code. If you want to use an existing S3 bucket, skip this step.

   Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

   ```
   aws s3 mb s3://bucketname
   ```

1. Create the deployment package by running the following `package` CLI command at the command prompt.

   Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

   ```
   sam package \
       --template-file template.yaml \
       --output-template-file packaged.yaml \
       --s3-bucket bucketname
   ```

   You specify the new template file, `packaged.yaml`, when you deploy the application in the next step.

### Step 4: Deploy the application

Now that you've created the deployment package, you use it to deploy the application to the AWS Cloud. You then test the application.

**To deploy the serverless application to the AWS Cloud**
- In the AWS SAM CLI, use the `deploy` CLI command to deploy all of the resources that you defined in the template.

  Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

  ```
  sam deploy \
      --template-file packaged.yaml \
      --stack-name sam-app \
      --capabilities CAPABILITY_IAM \
      --region us-east-1
  ```

  In the command, the `--capabilities` parameter allows AWS CloudFormation to create an IAM role.

  CloudFormation creates the AWS resources that are defined in the template. You can access the names of these resources in the CloudFormation console.

**To test the serverless application in the AWS Cloud**

1. Open the DynamoDB console.

1. Insert a record into the table that you just created.

1. Go to the **Metrics** tab of the table, and choose **View all CloudWatch metrics**. In the CloudWatch console, choose **Logs** to be able to view the log output.

### Next steps

To continue learning about AWS SAM, see the following resources:
- **[Serverless Land](https://serverlessland.com/patterns?framework=AWS+SAM)** – Site that brings together serverless patterns, code examples, and learning resources specifically for AWS SAM applications.

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-example-ddb.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-example-ddb.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the source anchor tags are removed; list markers `+` are written as `-` followed by one space; links are written as absolute URLs of the official pages; non-breaking spaces are written as spaces; the wording is unchanged.
- Adapted from the official docs: the source Markdown twin wraps 3 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.

## Related

- [README](./README.md)
- [Process Amazon S3 events with AWS SAM](./serverless-example-s3.md)
- [Install the AWS SAM CLI](../getting-started/install-sam-cli.md)
