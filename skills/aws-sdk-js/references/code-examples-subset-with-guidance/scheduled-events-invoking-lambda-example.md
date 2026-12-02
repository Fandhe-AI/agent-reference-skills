---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/scheduled-events-invoking-lambda-example.html
---

# Creating scheduled events to execute AWS Lambda functions

## Signature / Usage

You can create a scheduled event that invokes an AWS Lambda function by using an Amazon CloudWatch Event. You can configure a CloudWatch Event to use a cron expression to schedule when a Lambda function is invoked. For example, you can schedule a CloudWatch Event to invoke an Lambda function every weekday.

AWS Lambda is a compute service that enables you to run code without provisioning or managing servers. You can create Lambda functions in various programming languages. For more information about AWS Lambda, see [What is AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html).

In this tutorial, you create a Lambda function by using the Lambda JavaScript runtime API. This example invokes different AWS services to perform a specific use case. For example, assume that an organization sends a mobile text message to its employees that congratulates them at the one year anniversary date, as shown in this illustration.

The tutorial should take about 20 minutes to complete.

This tutorial shows you how to use JavaScript logic to create a solution that performs this use case. For example, you'll learn how to read a database to determine which employees have reached the one year anniversary date, how to process the data, and send out a text message all by using a Lambda function. Then you’ll learn how to use a cron expression to invoke the Lambda function every weekday.

This AWS tutorial uses an Amazon DynamoDB table named Employee that contains these fields.
- **id** - the primary key for the table.
- **firstName** - employee’s first name.
- **phone** - employee’s phone number.
- **startDate** - employee’s start date.

> [!IMPORTANT]
> Cost to complete: The AWS services included in this document are included in the AWS Free Tier. However, be sure to terminate all of the resources after you have completed this tutorial to ensure that you are not charged.

### Prerequisite tasks

To set up and run this example, you must first complete these tasks:
- Set up the project environment to run these Node.js TypeScript examples, and install the required AWS SDK for JavaScript and third-party modules. Follow the instructions on[GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/javascriptv3/example_code/cross-services/lex-bot/README.md).
- Create a shared configurations file with your user credentials. For more information about providing a shared credentials file, see [Shared config and credentials files](https://docs.aws.amazon.com/sdkref/latest/guide/file-format.html) in the *AWS SDKs and Tools Reference Guide*.

### Create the AWS resources

This tutorial requires the following resources.
- An Amazon DynamoDB table named **Employee** with a key named **id** and the fields shown in the previous illustration. Make sure you enter the correct data, including a valid mobile phone that you want to test this use case with. For more information, see [Create a Table](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/getting-started-step-1.html).
- An IAM role with attached permissions to execute Lambda functions.
- An Amazon S3 bucket to host Lambda function.

You can create these resources manually, but we recommend provisioning these resources using the CloudFormation as described in this tutorial.

#### Create the AWS resources using CloudFormation

CloudFormation enables you to create and provision AWS infrastructure deployments predictably and repeatedly. For more information about CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/).

To create the CloudFormation stack using the AWS CLI:

1. Install and configure the AWS CLI following the instructions in the [AWS CLI User Guide](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html).

1. Create a file named `setup.yaml` in the root directory of your project folder, and copy the content [here on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/javascriptv3/example_code/cross-services/lambda-scheduled-events/setup.yaml) into it.

> [!NOTE]
> The CloudFormation template was generated using the AWS CDK available [here on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/resources/cdk/lambda_using_scheduled_events). For more information about the AWS CDK, see the [AWS Cloud Development Kit (AWS CDK) Developer Guide](https://docs.aws.amazon.com/cdk/latest/guide/).

1. Run the following command from the command line, replacing {{STACK\_NAME}} with a unique name for the stack.

> [!IMPORTANT]
> The stack name must be unique within an AWS Region and AWS account. You can specify up to 128 characters, and numbers and hyphens are allowed.

   ```javascript
   aws cloudformation create-stack --stack-name STACK_NAME --template-body file://setup.yaml --capabilities CAPABILITY_IAM
   ```

   For more information on the `create-stack` command parameters, see the [AWS CLI Command Reference guide](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/create-stack.html), and the [CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-cli-creating-stack.html).

   View a list of the resources in the console by opening the stack on the CloudFormation dashboard, and choosing the **Resources** tab. You require these for the tutorial.

1. When the stack is created, use the AWS SDK for JavaScript to populate the DynamoDB table, as described in [Populate the DynamoDB table](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/scheduled-events-invoking-lambda-example.html#scheduled-events-invoking-lambda-resources-create-table).

#### Populate the DynamoDB table

To populate the table, first create a directory named `libs`, and in it create a file named `dynamoClient.js`, and paste the content below into it.

```javascript
const { DynamoDBClient } = require( "@aws-sdk/client-dynamodb" );
// Set the AWS Region.
const REGION = "REGION"; // e.g. "us-east-1"
// Create an Amazon DynamoDB service client object.
const dynamoClient = new DynamoDBClient({region:REGION});
module.exports = { dynamoClient };
```

This code is available [here on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/javascriptv3/example_code/cross-services/lambda-scheduled-events/src/libs/dynamoClient.js).

Next, create a file named `populate-table.js` in the root directory of your project folder, and copy the content [here on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/javascriptv3/example_code/cross-services/lambda-api-gateway/src/helper-functions/populate-table.js) into it. For one of the items, replace the value for the `phone` property with a valid mobile phone number in the E.164 format, and the value for the `startDate` with a date in an earlier year that has today's month and day (for example, one year ago today). The anniversary filter below matches only start dates earlier than today.

Run the following command from the command line.

```javascript
node populate-table.js
```

Adapted (not in the official docs): the source imports `aws-sdk/client-dynamodb` (without the `@` scope) and calls `dbclient`, which is not defined in the module; the import is `@aws-sdk/client-dynamodb` and the call uses the imported `dynamoClient`. The `export` keywords are removed because the script otherwise mixes `require` with `export` and cannot run with `node populate-table.js`. The `phone` values are strings (`S`) beginning with `+` (E.164) so the number is valid for Amazon SNS, and the key attribute is `id`.

```javascript
const {
BatchWriteItemCommand } = require( "@aws-sdk/client-dynamodb" );
const {dynamoClient} = require(  "./libs/dynamoClient" );
// Set the parameters.
const params = {
  RequestItems: {
    Employees: [
      {
        PutRequest: {
          Item: {
            id: { N: "1" },
            firstName: { S: "Bob" },
            phone: { S: "+155555555555654" },
            startDate: { S: "2019-12-20" },
          },
        },
      },
      {
        PutRequest: {
          Item: {
            id: { N: "2" },
            firstName: { S: "Xing" },
            phone: { S: "+155555555555653" },
            startDate: { S: "2019-12-17" },
          },
        },
      },
      {
        PutRequest: {
          Item: {
            id: { N: "55" },
            firstName: { S: "Harriette" },
            phone: { S: "+155555555555652" },
            startDate: { S: "2019-12-19" },
          },
        },
      },
    ],
  },
};

const run = async () => {
  try {
    const data = await dynamoClient.send(new BatchWriteItemCommand(params));
    console.log("Success", data);
  } catch (err) {
    console.log("Error", err);
  }
};
run();
```

This code is available [here on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/javascriptv3/example_code/cross-services/lambda-scheduled-events/src/helper-functions/populate-table.js).

### Creating the AWS Lambda function

#### Configuring the SDK

First import the required AWS SDK for JavaScript (v3) modules and commands: `DynamoDBClient` and the DynamoDB `ScanCommand`, and `SNSClient` and the Amazon SNS `PublishCommand` command. Replace {{REGION}} with the AWS Region. Then calculate today's date and assign it to a parameter. Then create the parameters for the `ScanCommand`.Replace {{TABLE\_NAME}} with the name of the table you created in the [Create the AWS resources](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/scheduled-events-invoking-lambda-example.html#scheduled-events-invoking-lambda-provision-resources) section of this example.

The following code snippet shows this step. (See [Bundling the Lambda function](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/scheduled-events-invoking-lambda-example.html#scheduled-events-invoking-lambda-full) for the full example.)

Adapted (not in the official docs): today's date and the `ScanCommand` parameters are created inside the handler (see the next section) instead of at module load, because a reused Lambda execution environment would otherwise keep a stale date.

```javascript
"use strict";
// Load the required clients and commands.
const { DynamoDBClient, ScanCommand } = require("@aws-sdk/client-dynamodb");
const { SNSClient, PublishCommand } = require("@aws-sdk/client-sns");

//Set the AWS Region.
const REGION = "REGION"; //e.g. "us-east-1"
```

#### Scanning the DynamoDB table

First create an async/await function called `sendText` to publish a text message using the Amazon SNS `PublishCommand`. Then, add a `try` block pattern that scans the DynamoDB table for employees with their work anniversary today, and then calls the `sendText` function to send these employees a text message. If an error occurs the `catch` block is called.

The following code snippet shows this step. (See [Bundling the Lambda function](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/scheduled-events-invoking-lambda-example.html#scheduled-events-invoking-lambda-full) for the full example.)

Adapted (not in the official docs): errors from the Amazon SNS publish and from the scan are re-thrown after logging so that Lambda reports a failed invocation; `element.phone.S` is passed to Amazon SNS; `sendText` is awaited so that the Lambda function does not return before the Amazon SNS publish completes; the `forEach` callback (which cannot `await`) is a `for...of` loop; today's date and the scan parameters are computed inside the handler; the filter matches employees whose `startDate` has today's month and day in an earlier year (the source compared `startDate` with today's full date, so only employees who started today matched); and the scan follows `LastEvaluatedKey` so every page of the table is read.

```javascript
exports.handler = async (event, context, callback) => {
  // Helper function to send message using Amazon SNS.
  async function sendText(textParams) {
    try {
      const data = await snsclient.send(new PublishCommand(textParams));
      console.log("Message sent");
    } catch (err) {
      console.log("Error, message not sent ", err);
      throw err;
    }
  }

  // Get today's date inside the handler (a reused execution environment must not keep a stale date).
  const today = new Date();
  const dd = String(today.getDate()).padStart(2, "0");
  const mm = String(today.getMonth() + 1).padStart(2, "0"); //January is 0!
  const yyyy = today.getFullYear();
  const date = yyyy + "-" + mm + "-" + dd;

  // Set the parameters for the ScanCommand method.
  const params = {
    // Same month and day as today, in an earlier year.
    FilterExpression: "contains(startDate, :monthDay) AND startDate < :today",
    // Define the expression attribute value, which are substitutes for the values you want to compare.
    ExpressionAttributeValues: {
      ":monthDay": { S: "-" + mm + "-" + dd },
      ":today": { S: date },
    },
    // Set the projection expression, which the the attributes that you want.
    ProjectionExpression: "firstName, phone",
    TableName: "TABLE_NAME",
  };

  try {
    // Scan the table (all pages) to check identify employees with work anniversary today.
    let exclusiveStartKey;
    do {
      const data = await dbclient.send(
        new ScanCommand({ ...params, ExclusiveStartKey: exclusiveStartKey }),
      );
      for (const element of data.Items) {
        const textParams = {
          PhoneNumber: element.phone.S,
          Message:
            "Hi " +
            element.firstName.S +
            "; congratulations on your work anniversary!",
        };
        // Send message using Amazon SNS.
        await sendText(textParams);
      }
      exclusiveStartKey = data.LastEvaluatedKey;
    } while (exclusiveStartKey);
  } catch (err) {
    console.log("Error, could not scan table ", err);
    throw err;
  }
};
```

#### Bundling the Lambda function

This topic describes how to bundle the `mylambdafunction.js` and the required AWS SDK for JavaScript modules for this example into a bundled file called `index.js`.

1. If you haven't already, follow the [Prerequisite tasks](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/scheduled-events-invoking-lambda-example.html#scheduled-events-invoking-lambda-prerequisites) for this example to install webpack.

> [!NOTE]
> For information about*webpack*, see [Bundle applications with webpack](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/webpack.html).

1. Run the the following in the command line to bundle the JavaScript for this example into a file called `<index.js>` :

   Adapted (not in the official docs): the file name `mylamdbafunction.js` in the source is a typo for `mylambdafunction.js`, the file this page creates.

   ```javascript
   webpack mylambdafunction.js --mode development --target node --devtool false --output-library-target umd --output-path . --output-filename index.js
   ```

> [!IMPORTANT]
> Notice the output is named `index.js`. This is because Lambda functions must have an `index.js` handler to work.

1. Compress the bundled output file, `index.js`, into a ZIP file named `mylambdafunction.zip` (the source named it `my-lambda-function.zip` here but uploads `mylambdafunction.zip` in the next step; the name is unified).

1. Upload `mylambdafunction.zip` to the Amazon S3 bucket you created in the [Create the AWS resources](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/scheduled-events-invoking-lambda-example.html#scheduled-events-invoking-lambda-provision-resources) topic of this tutorial.

Here is the complete browser script code for `mylambdafunction.js`.

Adapted (not in the official docs): errors from the Amazon SNS publish and from the scan are re-thrown after logging so that Lambda reports a failed invocation; `element.phone.S` is passed to Amazon SNS; `sendText` is awaited so that the Lambda function does not return before the Amazon SNS publish completes; the `forEach` callback (which cannot `await`) is a `for...of` loop; today's date and the scan parameters are computed inside the handler; the filter matches employees whose `startDate` has today's month and day in an earlier year (the source compared `startDate` with today's full date, so only employees who started today matched); and the scan follows `LastEvaluatedKey` so every page of the table is read.

```javascript
"use strict";
// Load the required clients and commands.
const { DynamoDBClient, ScanCommand } = require("@aws-sdk/client-dynamodb");
const { SNSClient, PublishCommand } = require("@aws-sdk/client-sns");

//Set the AWS Region.
const REGION = "REGION"; //e.g. "us-east-1"

// Create the client service objects.
const dbclient = new DynamoDBClient({ region: REGION });
const snsclient = new SNSClient({ region: REGION });

exports.handler = async (event, context, callback) => {
  // Helper function to send message using Amazon SNS.
  async function sendText(textParams) {
    try {
      const data = await snsclient.send(new PublishCommand(textParams));
      console.log("Message sent");
    } catch (err) {
      console.log("Error, message not sent ", err);
      throw err;
    }
  }

  // Get today's date inside the handler (a reused execution environment must not keep a stale date).
  const today = new Date();
  const dd = String(today.getDate()).padStart(2, "0");
  const mm = String(today.getMonth() + 1).padStart(2, "0"); //January is 0!
  const yyyy = today.getFullYear();
  const date = yyyy + "-" + mm + "-" + dd;

  // Set the parameters for the ScanCommand method.
  const params = {
    // Same month and day as today, in an earlier year.
    FilterExpression: "contains(startDate, :monthDay) AND startDate < :today",
    // Define the expression attribute value, which are substitutes for the values you want to compare.
    ExpressionAttributeValues: {
      ":monthDay": { S: "-" + mm + "-" + dd },
      ":today": { S: date },
    },
    // Set the projection expression, which the the attributes that you want.
    ProjectionExpression: "firstName, phone",
    TableName: "TABLE_NAME",
  };

  try {
    // Scan the table (all pages) to check identify employees with work anniversary today.
    let exclusiveStartKey;
    do {
      const data = await dbclient.send(
        new ScanCommand({ ...params, ExclusiveStartKey: exclusiveStartKey }),
      );
      for (const element of data.Items) {
        const textParams = {
          PhoneNumber: element.phone.S,
          Message:
            "Hi " +
            element.firstName.S +
            "; congratulations on your work anniversary!",
        };
        // Send message using Amazon SNS.
        await sendText(textParams);
      }
      exclusiveStartKey = data.LastEvaluatedKey;
    } while (exclusiveStartKey);
  } catch (err) {
    console.log("Error, could not scan table ", err);
    throw err;
  }
};
```

### Deploy the Lambda function

In the `libs` directory, create a file named `lambdaClient.js`, and paste the content below into it.

Adapted (not in the official docs): the deploy script requires `./libs/lambdaClient.js`, but this page never creates it; the file below (taken from the "Invoking Lambda with API Gateway" example of the same guide) is added.

```javascript
const { LambdaClient } = require("@aws-sdk/client-lambda");
// Set the AWS Region.
const REGION = "REGION"; //e.g. "us-east-1"
// Create an Amazon Lambda service client object.
const lambdaClient = new LambdaClient({ region: REGION });
module.exports = { lambdaClient };
```

In the root of your project, create a `lambda-function-setup.js` file, and paste the content below into it.

Replace {{BUCKET\_NAME}} with the name of the Amazon S3 bucket you uploaded the ZIP version of your Lambda function to. Replace {{ZIP\_FILE\_NAME}} with the name of name the ZIP version of your Lambda function. Replace {{IAM\_ROLE\_ARN}} with the Amazon Resource Number (ARN) of the IAM role you created in the [Create the AWS resources](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/scheduled-events-invoking-lambda-example.html#scheduled-events-invoking-lambda-provision-resources) topic of this tutorial. Replace {{LAMBDA\_FUNCTION\_NAME}} with a name for the Lambda function.

Adapted (not in the official docs): the path `..libs/lambdaClient.js` is `./libs/lambdaClient.js`; the call uses the imported `lambdaClient` instead of an undefined `LambdaClient` constructor; the example account ID in the comment is replaced with the placeholder `111122223333`; and `Runtime` is `nodejs22.x` (the source's `nodejs12.x` is not a supported runtime, and the handler on this page takes a `callback` parameter, which Node.js 24 does not support).

```javascript
// Load the required Lambda client and commands.
const {
   CreateFunctionCommand,
} = require("@aws-sdk/client-lambda");
const {
   lambdaClient
} = require("./libs/lambdaClient.js");

// Set the parameters.
const params = {
  Code: {
    S3Bucket: "BUCKET_NAME", // BUCKET_NAME
    S3Key: "ZIP_FILE_NAME", // ZIP_FILE_NAME
  },
  FunctionName: "LAMBDA_FUNCTION_NAME",
  Handler: "index.handler",
  Role: "IAM_ROLE_ARN", // IAM_ROLE_ARN; e.g., arn:aws:iam::111122223333:role/v3-lambda-tutorial-lambda-role
  Runtime: "nodejs22.x",
  Description:
    "Scans a DynamoDB table of employee details and using Amazon Simple Notification Services (Amazon SNS) to " +
    "send employees an email the each anniversary of their start-date.",
};

const run = async () => {
  try {
    const data = await lambdaClient.send(new CreateFunctionCommand(params));
    console.log("Success", data); // successful response
  } catch (err) {
    console.log("Error", err); // an error occurred
  }
};
run();
```

Enter the following at the command line to deploy the Lambda function.

```javascript
node lambda-function-setup.js
```

This code example is available [here on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/javascriptv3/example_code/cross-services/lambda-scheduled-events/src/helper-functions/lambda-function-setup.js).

### Configure CloudWatch to invoke the Lambda functions

To configure CloudWatch to invoke the Lambda functions:

1. Open the **Functions** page on the Lambda console.

1. Choose the Lambda function.

1. Under **Designer**, choose **Add trigger**.

1. Set the trigger type to **CloudWatch Events/EventBridge**.

1. For Rule, choose **Create a new rule**.

1. Fill in the Rule name and Rule description.

1. For rule type, select **Schedule expression**.

1. In the **Schedule expression** field, enter a cron expression. For example, **cron(0 12 ? \* MON-FRI \*)**.

1. Choose **Add**.

> [!NOTE]
> For more information, see [Using Lambda with CloudWatch Events](https://docs.aws.amazon.com/lambda/latest/dg/services-cloudwatchevents.html).

### Delete the resources

Congratulations\! You have invoked a Lambda function through Amazon CloudWatch scheduled events using the AWS SDK for JavaScript. As stated at the beginning of this tutorial, be sure to terminate all of the resources you create while going through this tutorial to ensure that you’re not charged. You can do this by deleting the CloudFormation stack you created in the [Create the AWS resources](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/scheduled-events-invoking-lambda-example.html#scheduled-events-invoking-lambda-provision-resources) topic of this tutorial, as follows:

1. Open the [CloudFormation console](https://console.aws.amazon.com/cloudformation/home).

1. On the **Stacks** page, select the stack.

1. Choose **Delete**.

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/scheduled-events-invoking-lambda-example.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/scheduled-events-invoking-lambda-example.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)
- Mechanical change (MD051): in-page fragment links were made absolute URLs of this page; the wording is unchanged.
- The in-page contents lists ("To build the app:" / "Topics") are omitted because their anchors do not exist as headings (markdownlint MD051); the headings below follow the same order.
- Mechanical change (MD030, MD037, MD039): extra spaces after list markers, inside link text and inside bold markers (`**Save **`) were removed; the wording is unchanged.
- Screenshots and diagrams in the source are not reproduced; the surrounding text is unchanged.
- The CloudFormation step runs `aws cloudformation create-stack ... --capabilities CAPABILITY_IAM`, so the stack creates IAM resources. The template itself is not on this page (it is linked on GitHub); review it before running the command, and delete the stack when finished. The page lists console steps only for deleting resources; no destructive command is added here.
- The `aws cloudformation create-stack` and `node ...` fences are tagged `javascript` in the source, and several code fences have no language tag; they are kept as written.
- Corrected from the official docs: the deploy script sets `Runtime: "nodejs22.x"`; the source uses `nodejs12.x`, which is not in the supported runtimes table of the AWS Lambda Developer Guide (https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html, retrieved 2026-12-02; it lists `nodejs24.x` and `nodejs22.x` for Node.js), so `CreateFunctionCommand` cannot create a function with it. `nodejs22.x` rather than `nodejs24.x` is used because the handler on this page is declared `async (event, context, callback)`, and "Callback-based function handlers are only supported up to Node.js 22" (https://docs.aws.amazon.com/lambda/latest/dg/nodejs-handler.html, retrieved 2026-12-02). The supported runtimes table lists `nodejs22.x` with deprecation on May 30, 2027.
- Adapted from the official docs: The `phone` attribute is stored as a string (`S`) with a leading `+` (E.164) instead of a number (`N`), because a number attribute drops the `+`, and the handler passes `element.phone.S` to Amazon SNS; the table key is `id` (the source says `Id` in the text but writes `id`); errors from Amazon SNS and the scan are re-thrown after logging so that Lambda reports the invocation as failed; and the `webpack` command sets `--output-path` and `--output-filename` because `-o` is the output directory in webpack 5. Also: the `export` keywords are removed from `populate-table.js` (it uses `require`); the `forEach` callback that used `await` is a `for...of` loop; the handler computes the date and scan parameters per invocation, matches anniversaries by month and day in an earlier year (the source matched only `startDate` equal to today's full date) and follows `LastEvaluatedKey` across scan pages; the `webpack` command uses `mylambdafunction.js` (source typo `mylamdbafunction.js`), the ZIP name is unified to `mylambdafunction.zip`, and the missing `libs/lambdaClient.js` step is added; `populate-table.js` imported `aws-sdk/client-dynamodb` and called an undefined `dbclient` (now `@aws-sdk/client-dynamodb` and `dynamoClient`); `sendText` is now awaited in both listings of the function; `lambda-function-setup.js` used the path `..libs/lambdaClient.js` and constructed an unimported `LambdaClient`, so it now uses `./libs/lambdaClient.js` and the imported `lambdaClient`; the example account ID in a comment is replaced with the placeholder `111122223333`.
- Source inconsistency: the page says the DynamoDB table is named `Employee`, while the CloudFormation template that the page recommends (`setup.yaml` in awsdocs/aws-doc-sdk-examples, commit bd3713ff4a9b856c6742e4f392aa7329e4fcd52e, https://github.com/awsdocs/aws-doc-sdk-examples/blob/bd3713ff4a9b856c6742e4f392aa7329e4fcd52e/javascriptv3/example_code/cross-services/lambda-scheduled-events/setup.yaml) creates `TableName: Employees`, and the populate and scan code use `Employees`. The code matches the stack and is kept as written; if you create the table manually instead of with the stack, name it `Employees`.
- Deleting the stack does not delete the resources this tutorial creates outside it: the Lambda function created by the deploy script and the scheduled rule created in the CloudWatch console. Delete them separately so the schedule stops invoking the function. The ZIP file you uploaded is in the stack's S3 bucket; Amazon S3 deletes only empty buckets (https://docs.aws.amazon.com/AmazonS3/latest/userguide/delete-bucket.html), so empty the bucket before you delete the stack.
- Boundary: the AWS Lambda, Amazon API Gateway and DynamoDB here are AWS. Other serverless platforms are covered by the `cloudflare-workers`, `vercel` and `gcp-run` skills; Upstash Redis and Google Cloud's NoSQL databases by `upstash` and `gcp-databases-nosql`. The CloudFormation stack comes from AWS CDK; Google Cloud infrastructure as code is covered by the `gcp-iac` skill.

## Related

- [code-examples-subset-with-guidance](./README.md)
- [SDK for JavaScript code examples](./sdk-code-samples.md)
- [Invoking Lambda with API Gateway](./api-gateway-invoking-lambda-example.md)
- [Building an Amazon Lex chatbot](./lex-bot-example.md)
