---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-example-s3.html
---

# Process Amazon S3 events with AWS SAM

## Signature / Usage

With this example application, you build on what you learned in the previous examples, and install a more complex application. This application consists of a Lambda Event Function that's invoked by an Amazon S3 object upload event source. This exercise shows you how to access AWS resources and make AWS service calls through a Lambda function.

This sample serverless application processes object-creation events in Amazon S3. For each image that's uploaded to a bucket, Amazon S3 detects the object-created event and invokes a Lambda function. The Lambda function invokes Amazon Rekognition to detect text that's in the image. It then stores the results returned by Amazon Rekognition in a DynamoDB table.

> [!NOTE]
> With this example application, you perform steps in a slightly different order than in previous examples. The reason for this is that this example requires that AWS resources are created and IAM permissions are configured *before* you can test the Lambda function locally. We are going to leverage CloudFormation to create the resources and configure the permissions for you. Otherwise, you would need to do this manually before you can test the Lambda function locally.
>
> Because this example is more complicated, be sure that you're familiar with installing the previous example applications before executing this one.

### Before you begin

Make sure that you've completed the required setup in the [Install the AWS SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-sam-cli.html).

### Step 1: Initialize the application

In this section, you download the sample application, which consists of an AWS SAM template and application code.

**To initialize the application**

1. Run the following command at an AWS SAM CLI command prompt.

   ```
   sam init \
   --location https://github.com/aws-samples/cookiecutter-aws-sam-s3-rekognition-dynamodb-python \
   --no-input
   ```

1. Review the contents of the directory that the command created (`aws_sam_ocr/`):
   - `template.yaml` – Defines three AWS resources that the Amazon S3 application needs: a Lambda function, an Amazon S3 bucket, and a DynamoDB table. The template also defines the mappings and permissions between these resources.
   - `src/` directory – Contains the Amazon S3 application code.
   - `SampleEvent.json` – The sample event source, which is used for local testing.

### Step 2: Package the application

Before you can test this application locally, you must use the AWS SAM CLI to create a deployment package, which you use to deploy the application to the AWS Cloud. This deployment creates the necessary AWS resources and permissions that are required to test the application locally.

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

### Next steps

To continue learning about AWS SAM, see the following resources:
- **[Serverless Land](https://serverlessland.com/patterns?framework=AWS+SAM)** – Site that brings together serverless patterns, code examples, and learning resources specifically for AWS SAM applications.

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-example-s3.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-example-s3.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the source anchor tags are removed; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; line breaks inside callouts are written as separate paragraphs; links are written as absolute URLs of the official pages; non-breaking spaces are written as spaces; apart from the changes noted below, the wording is unchanged.
- Adapted from the official docs: the source Markdown twin wraps 2 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.
- Omitted: the sentence in Step 2 that refers to deploying the application in the next step, "Step 3: Deploy the application" (including the test of the application in the AWS Cloud), and "Step 4: Test the application locally", which needs the names of the resources that the deployment creates. The sample application that `sam init` downloads declares a runtime for which Lambda blocks function creation (see "Deprecated").
- Deprecated: https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html (retrieved 2026-12-24) states "| Python 3.6 |  python3.6  | Amazon Linux |  Jul 18, 2022  |  Jul 18, 2022  |  Aug 29, 2022  |" in its "Deprecated runtimes" table; the `template.yaml` of the sample application that `sam init` downloads declares `Runtime: python3.6` (https://github.com/aws-samples/cookiecutter-aws-sam-s3-rekognition-dynamodb-python, retrieved 2026-12-24).
- The sample repository https://github.com/aws-samples/cookiecutter-aws-sam-s3-rekognition-dynamodb-python is archived; its last push was on 2023-03-24 (retrieved 2026-12-24).

## Related

- [README](./README.md)
- [Process DynamoDB events with AWS SAM](./serverless-example-ddb.md)
- [Install the AWS SAM CLI](../getting-started/install-sam-cli.md)
