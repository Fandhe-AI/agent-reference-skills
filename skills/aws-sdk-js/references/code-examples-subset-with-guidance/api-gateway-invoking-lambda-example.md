---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/api-gateway-invoking-lambda-example.html
---

# Invoking Lambda with API Gateway

## Signature / Usage

You can invoke a Lambda function by using Amazon API Gateway, which is an AWS service for creating, publishing, maintaining, monitoring, and securing REST, HTTP, and WebSocket APIs at scale. API developers can create APIs that access AWS or other web services, as well as data stored in the AWS Cloud. As an API Gateway developer, you can create APIs for use in your own client applications. For more information, see [What is Amazon API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/welcome.html).

AWS Lambda is a compute service that enables you to run code without provisioning or managing servers. You can create Lambda functions in various programming languages. For more information about AWS Lambda, see [What is AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html).

In this example, you create a Lambda function by using the Lambda JavaScript runtime API. This example invokes different AWS services to perform a specific use case. For example, assume that an organization sends a mobile text message to its employees that congratulates them at the one year anniversary date, as shown in this illustration.

The example should take about 20 minutes to complete.

This example shows you how to use JavaScript logic to create a solution that performs this use case. For example, you'll learn how to read a database to determine which employees have reached the one year anniversary date, how to process the data, and send out a text message all by using a Lambda function. Then you’ll learn how to use API Gateway to invoke this AWS Lambda function by using a Rest endpoint. For example, you can invoke the Lambda function by using this curl command:

```javascript
curl -XGET "https://xxxxqjko1o3.execute-api.us-east-1.amazonaws.com/cronstage/employee" 
```

This AWS tutorial uses an Amazon DynamoDB table named Employee that contains these fields.
- **id** - the primary key for the table.
- **firstName** - employee’s first name.
- **phone** - employee’s phone number.
- **startDate** - employee’s start date.

> [!IMPORTANT]
> Cost to complete: The AWS services included in this document are included in the AWS Free Tier. However, be sure to terminate all of the resources after you have completed this example to ensure that you are not charged.

### Prerequisite tasks

To set up and run this example, you must first complete these tasks:
- Set up the project environment to run these Node TypeScript examples, and install the required AWS SDK for JavaScript and third-party modules. Follow the instructions on[GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javascriptv3/example_code/cross-services/lambda-api-gateway/README.md).
- Create a shared configurations file with your user credentials. For more information about providing a shared credentials file, see [Shared config and credentials files](https://docs.aws.amazon.com/sdkref/latest/guide/file-format.html) in the *AWS SDKs and Tools Reference Guide*.

### Create the AWS resources

This tutorial requires the following resources:
- An Amazon DynamoDB table named `Employee` with a key named `id` and the fields shown in the previous illustration. Make sure you enter the correct data, including a valid mobile phone that you want to test this use case with. For more information, see [Create a Table](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/getting-started-step-1.html).
- An IAM role with attached permissions to execute Lambda functions.
- An Amazon S3 bucket to host Lambda function.

You can create these resources manually, but we recommend provisioning these resources using the CloudFormation as described in this tutorial.

#### Create the AWS resources using CloudFormation

CloudFormation enables you to create and provision AWS infrastructure deployments predictably and repeatedly. For more information about CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/).

To create the CloudFormation stack using the AWS CLI:

1. Install and configure the AWS CLI following the instructions in the [AWS CLI User Guide](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html).

1. Create a file named `setup.yaml` in the root directory of your project folder, and copy the content [here on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/javascriptv3/example_code/cross-services/lambda-api-gateway/setup.yaml) into it.

> [!NOTE]
> The CloudFormation template was generated using the AWS CDK available [here on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/resources/cdk/lambda_using_api_gateway). For more information about the AWS CDK, see the [AWS Cloud Development Kit (AWS CDK) Developer Guide](https://docs.aws.amazon.com/cdk/latest/guide/).

1. Run the following command from the command line, replacing {{STACK\_NAME}} with a unique name for the stack.

> [!IMPORTANT]
> The stack name must be unique within an AWS Region and AWS account. You can specify up to 128 characters, and numbers and hyphens are allowed.

   ```javascript
   aws cloudformation create-stack --stack-name STACK_NAME --template-body file://setup.yaml --capabilities CAPABILITY_IAM
   ```

   For more information on the `create-stack` command parameters, see the [AWS CLI Command Reference guide](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/create-stack.html), and the [CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-cli-creating-stack.html).

1. Next, populate the table by following the procedure [Populating the table](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/api-gateway-invoking-lambda-example.html#api-gateway-invoking-lambda-resources-create-table).

#### Populating the table

To populate the table, first create a directory named `libs`, and in it create a file named `dynamoClient.js`, and paste the content below into it.

```javascript
const { DynamoDBClient } = require ( "@aws-sdk/client-dynamodb" );
// Set the AWS Region.
const REGION = "REGION"; // e.g. "us-east-1"
 // Create an Amazon Lambda service client object.
const dynamoClient = new DynamoDBClient({region:REGION});
module.exports = { dynamoClient };
```

This code is available [here on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/javascriptv3/example_code/cross-services/lambda-api-gateway/src/libs/dynamoClient.js).

Next, create a file named `populate-table.js` in the root directory of your project folder, and copy the content [here on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/javascriptv3/example_code/cross-services/lambda-api-gateway/src/helper-functions/populate-table.js) into it. For one of the items, replace the value for the `phone` property with a valid mobile phone number in the E.164 format, and the value for the `startDate` with a date in an earlier year that has today's month and day (for example, one year ago today). The anniversary filter below matches only start dates earlier than today.

Run the following command from the command line.

```javascript
node populate-table.js
```

Adapted (not in the official docs): the source imports `aws-sdk/client-dynamodb` (without the `@` scope) and calls `dbclient`, which is not defined in the module; the import is `@aws-sdk/client-dynamodb` and the call uses the imported `dynamoClient`. The `export` keywords are removed because the script otherwise mixes `require` with `export` and cannot run with `node populate-table.js`. The `phone` values are strings (`S`) beginning with `+` (E.164) so the number is valid for Amazon SNS, and the key attribute is `id`.

```javascript
const { BatchWriteItemCommand } = require ( "@aws-sdk/client-dynamodb" );
const {dynamoClient} = require ( "./libs/dynamoClient" );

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

This code is available [here on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/javascriptv3/example_code/cross-services/lambda-api-gateway/src/helper-functions/populate-table.js).

### Creating the AWS Lambda function

#### Configuring the SDK

In the `libs` directory, create files named `snsClient.js` and `lambdaClient.js`, and paste the content below into these files, respectively.

```javascript
const { SNSClient } = require("@aws-sdk/client-sns");
// Set the AWS Region.
const REGION = "REGION"; //e.g. "us-east-1"
// Create an Amazon SNS service client object.
const snsClient = new SNSClient({ region: REGION });
module.exports = { snsClient };
```

Replace {{REGION}} with the AWS Region. This code is available [here on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/javascriptv3/example_code/cross-services/lambda-api-gateway/src/libs/snsClient.js).

```javascript
const { LambdaClient } = require("@aws-sdk/client-lambda");
// Set the AWS Region.
const REGION = "REGION"; //e.g. "us-east-1"
// Create an Amazon Lambda service client object.
const lambdaClient = new LambdaClient({ region: REGION });
module.exports = { lambdaClient };
```

Replace {{REGION}} with the AWS Region. This code is available [here on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/javascriptv3/example_code/cross-services/lambda-api-gateway/src/libs/lambdaClient.js).

First, import the required AWS SDK for JavaScript (v3) modules and commands. Then calculate today's date and assign it to a parameter. Third, create the parameters for the `ScanCommand`. Replace {{TABLE\_NAME}} with the name of the table you created in the [Create the AWS resources](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/api-gateway-invoking-lambda-example.html#api-gateway-invoking-lambda-provision-resources) section of this example.

The following code snippet shows this step. (See [Bundling the Lambda function](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/api-gateway-invoking-lambda-example.html#api-gateway-invoking-lambda-full) for the full example.)

Adapted (not in the official docs): today's date and the `ScanCommand` parameters are created inside the handler (see the next section) instead of at module load, because a reused Lambda execution environment would otherwise keep a stale date.

```javascript
const { ScanCommand } = require("@aws-sdk/client-dynamodb");
const { PublishCommand } = require("@aws-sdk/client-sns");
const { snsClient } = require("./libs/snsClient");
const { dynamoClient } = require("./libs/dynamoClient");
```

#### Scanning the DynamoDB table

First, create an async/await function called `sendText` to publish a text message using the Amazon SNS `PublishCommand`. Then, add a `try` block pattern that scans the DynamoDB table for employees with their work anniversary today, and then calls the `sendText` function to send these employees a text message. If an error occurs the `catch` block is called.

The following code snippet shows this step. (See [Bundling the Lambda function](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/api-gateway-invoking-lambda-example.html#api-gateway-invoking-lambda-full) for the full example.)

Adapted (not in the official docs): errors from the Amazon SNS publish and from the scan are re-thrown after logging so that Lambda reports a failed invocation; `element.phone.S` is passed to Amazon SNS; `sendText` is awaited so that the Lambda function does not return before the Amazon SNS publish completes; today's date and the scan parameters are computed inside the handler; the filter matches employees whose `startDate` has today's month and day in an earlier year (the source compared `startDate` with today's full date, so only employees who started today matched); and the scan follows `LastEvaluatedKey` so every page of the table is read.

```javascript
exports.handler = async () => {
  // Helper function to send message using Amazon SNS.
  async function sendText(textParams) {
    try {
      await snsClient.send(new PublishCommand(textParams));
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
  const date = `${yyyy}-${mm}-${dd}`;

  // Set the parameters for the ScanCommand method.
  const params = {
    // Same month and day as today, in an earlier year.
    FilterExpression: "contains(startDate, :monthDay) AND startDate < :today",
    ExpressionAttributeValues: {
      ":monthDay": { S: `-${mm}-${dd}` },
      ":today": { S: date },
    },
    // Set the projection expression, which are the attributes that you want.
    ProjectionExpression: "firstName, phone",
    TableName: "Employees",
  };

  try {
    // Scan the table (all pages) to identify employees with work anniversary today.
    let exclusiveStartKey;
    do {
      const data = await dynamoClient.send(
        new ScanCommand({ ...params, ExclusiveStartKey: exclusiveStartKey }),
      );
      for (const element of data.Items) {
        const textParams = {
          PhoneNumber: element.phone.S,
          Message: `Hi ${element.firstName.S}; congratulations on your work anniversary!`,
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

This topic describes how to bundle the `mylambdafunction.ts` and the required AWS SDK for JavaScript modules for this example into a bundled file called `index.js`.

1. If you haven't already, follow the [Prerequisite tasks](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/api-gateway-invoking-lambda-example.html#api-gateway-invoking-lambda-prerequisites) for this example to install webpack.

> [!NOTE]
> For information about *webpack*, see [Bundle applications with webpack](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/webpack.html).

1. Run the following in the command line to bundle the JavaScript for this example into a file called `<index.js>` :

   Adapted (not in the official docs): `-o index.js` is replaced with `--output-path . --output-filename index.js`, because in webpack 5 `-o` sets the output directory.

   ```javascript
   webpack mylambdafunction.ts --mode development --target node --devtool false --output-library-target umd --output-path . --output-filename index.js
   ```

> [!IMPORTANT]
> Notice the output is named `index.js`. This is because Lambda functions must have an `index.js` handler to work.

1. Compress the bundled output file, `index.js`, into a ZIP file named `mylambdafunction.zip`.

1. Upload `mylambdafunction.zip` to the Amazon S3 bucket you created in the [Create the AWS resources](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/api-gateway-invoking-lambda-example.html#api-gateway-invoking-lambda-provision-resources) topic of this tutorial.

### Deploy the Lambda function

In the root of your project, create a `lambda-function-setup.ts` file, and paste the content below into it.

Replace {{BUCKET\_NAME}} with the name of the Amazon S3 bucket you uploaded the ZIP version of your Lambda function to. Replace {{ZIP\_FILE\_NAME}} with the name of name the ZIP version of your Lambda function. Replace {{ROLE}} with the Amazon Resource Number (ARN) of the IAM role you created in the [Create the AWS resources](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/api-gateway-invoking-lambda-example.html#api-gateway-invoking-lambda-provision-resources) topic of this tutorial. Replace {{LAMBDA\_FUNCTION\_NAME}} with a name for the Lambda function.

Adapted (not in the official docs): the string `"./libs/lambdaClient.js` is closed, the example account ID in the comment is replaced with the placeholder `111122223333`, and `Runtime` is `nodejs24.x` (the source's `nodejs12.x` is not a supported runtime).

```
// Load the required Lambda client and commands.
const {
  CreateFunctionCommand
} = require ( "@aws-sdk/client-lambda" );
const { lambdaClient} = require ( "./libs/lambdaClient.js" );

// Set the parameters.
const params = {
  Code: {
    S3Bucket: "BUCKET_NAME", // BUCKET_NAME
    S3Key: "ZIP_FILE_NAME", // ZIP_FILE_NAME
  },
  FunctionName: "LAMBDA_FUNCTION_NAME",
  Handler: "index.handler",
  Role: "IAM_ROLE_ARN", // IAM_ROLE_ARN; e.g., arn:aws:iam::111122223333:role/v3-lambda-tutorial-lambda-role
  Runtime: "nodejs24.x",
  Description:
    "Scans a DynamoDB table of employee details and using Amazon Simple Notification Services (Amazon SNS) to " +
    "send employees an email on each anniversary of their start-date.",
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
node lambda-function-setup.ts
```

This code example is available [here on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/javascriptv3/example_code/cross-services/lambda-api-gateway/src/helper-functions/lambda-function-setup.js).

### Configure API Gateway to invoke the Lambda function

#### Create the rest API

You can use the API Gateway console to create a rest endpoint for the Lambda function. Once done, you are able to invoke the Lambda function using a restful call.

1. Sign in to the [Amazon API Gateway console](https://console.aws.amazon.com/apigateway).

1. Under Rest API, choose **Build**.

1. Select **New API**.

1. Specify **Employee** as the API name and provide a description.

1. Choose **Create API**.

1. Choose **Resources** under the **Employee** section.

1. In the name field, specify **employees**.

1. Choose **Create Resources**.

1. From the **Actions** dropdown, choose **Create Resources**.

1. Choose **/employees**, select **Create Method** from the **Actions**, then select **GET** from the drop-down menu below **/employees**. Choose the checkmark icon.

1. Choose **Lambda function** and enter **mylambdafunction** as the Lambda function name. Choose **Save**.

#### Test the API Gateway method

At this point in the tutorial, you can test the API Gateway method that invokes the **mylambdafunction** Lambda function. To test the method, choose **Test**, as shown in the following illustration.

Once the Lambda function is invoked, you can view the log file to see a successful message.

#### Deploy the API Gateway method

After the test is successful, you can deploy the method from the [Amazon API Gateway console](https://console.aws.amazon.com/apigateway).

1. Choose **Get**.

1. From the **Actions** dropdown, select **Deploy API**.

1. Fill in the **Deploy API** form and choose **Deploy**.

1. Choose **Save Changes**.

1. Choose **Get** again and notice that the URL changes. This is the invocation URL that you can use to invoke the Lambda function.

### Delete the resources

Congratulations\! You have invoked a Lambda function through Amazon API Gateway using the AWS SDK for JavaScript. As stated at the beginning of this tutorial, be sure to terminate all of the resources you create while going through this tutorial to ensure that you’re not charged. You can do this by deleting the CloudFormation stack you created in the [Create the AWS resources](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/api-gateway-invoking-lambda-example.html#api-gateway-invoking-lambda-provision-resources) topic of this tutorial, as follows:

1. Open the [CloudFormation in the AWS management console](https://console.aws.amazon.com/cloudformation/home).

1. Open the **Stacks** page, and select the stack.

1. Choose **Delete**.

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/api-gateway-invoking-lambda-example.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/api-gateway-invoking-lambda-example.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)
- Mechanical change (MD051): in-page fragment links were made absolute URLs of this page; the wording is unchanged.
- The in-page contents lists ("To build the app:" / "Topics") are omitted because their anchors do not exist as headings (markdownlint MD051); the headings below follow the same order.
- Mechanical change (MD030, MD037, MD039): extra spaces after list markers, inside link text and inside bold markers (`**Save **`) were removed; the wording is unchanged.
- Screenshots and diagrams in the source are not reproduced; the surrounding text is unchanged.
- The CloudFormation step runs `aws cloudformation create-stack ... --capabilities CAPABILITY_IAM`, so the stack creates IAM resources. The template itself is not on this page (it is linked on GitHub); review it before running the command, and delete the stack when finished. The page lists console steps only for deleting resources; no destructive command is added here.
- The `aws cloudformation create-stack` and `node ...` fences are tagged `javascript` in the source, and several code fences have no language tag; they are kept as written.
- Corrected from the official docs: the deploy script sets `Runtime: "nodejs24.x"`; the source uses `nodejs12.x`, which is not in the supported runtimes table of the AWS Lambda Developer Guide (https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html, retrieved 2026-12-02; it lists `nodejs24.x` and `nodejs22.x` for Node.js), so `CreateFunctionCommand` cannot create a function with it.
- Adapted from the official docs: The `phone` attribute is stored as a string (`S`) with a leading `+` (E.164) instead of a number (`N`), because a number attribute drops the `+`, and the handler passes `element.phone.S` to Amazon SNS; the table key is `id` (the source says `Id` in the text but writes `id`); errors from Amazon SNS and the scan are re-thrown after logging so that Lambda reports the invocation as failed; and the `webpack` command sets `--output-path` and `--output-filename` because `-o` is the output directory in webpack 5. Also: the `export` keywords are removed from `populate-table.js` (it uses `require`); the Lambda handler computes the date and scan parameters per invocation, matches anniversaries by month and day in an earlier year (the source matched only `startDate` equal to today's full date, so employees who started in earlier years were never notified), and follows `LastEvaluatedKey` across scan pages; `populate-table.js` imported `aws-sdk/client-dynamodb` and called an undefined `dbclient` (now `@aws-sdk/client-dynamodb` and `dynamoClient`); `sendText` is now awaited; the unterminated string in `lambda-function-setup.ts` is closed; the example account ID in a comment is replaced with the placeholder `111122223333`.
- Source inconsistency: the page says the DynamoDB table is named `Employee`, while the CloudFormation template that the page recommends (`setup.yaml` in awsdocs/aws-doc-sdk-examples, commit bd3713ff4a9b856c6742e4f392aa7329e4fcd52e, https://github.com/awsdocs/aws-doc-sdk-examples/blob/bd3713ff4a9b856c6742e4f392aa7329e4fcd52e/javascriptv3/example_code/cross-services/lambda-api-gateway/setup.yaml) creates `TableName: Employees`, and the populate and scan code use `Employees`. The code matches the stack and is kept as written; if you create the table manually instead of with the stack, name it `Employees`.
- The API Gateway steps create the `GET` method without authorization, so anyone with the invoke URL can run the function, which sends SMS messages to the employees in the table. This is example-only: for real use, control access to the method (IAM authorization or an authorizer; see https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-control-access-to-api.html) and delete the API when you finish the tutorial.
- Deleting the stack does not delete the resources this tutorial creates outside it: the Lambda function created by `lambda-function-setup.ts` and the API created in the API Gateway console. Delete them separately. The ZIP file you uploaded is in the stack's S3 bucket; Amazon S3 deletes only empty buckets (https://docs.aws.amazon.com/AmazonS3/latest/userguide/delete-bucket.html), so empty the bucket before you delete the stack.
- Boundary: the AWS Lambda, Amazon API Gateway and DynamoDB here are AWS. Other serverless platforms are covered by the `cloudflare-workers`, `vercel` and `gcp-run` skills; Upstash Redis and Google Cloud's NoSQL databases by `upstash` and `gcp-databases-nosql`. The CloudFormation stack comes from AWS CDK; Google Cloud infrastructure as code is covered by the `gcp-iac` skill.

## Related

- [code-examples-subset-with-guidance](./README.md)
- [SDK for JavaScript code examples](./sdk-code-samples.md)
- [Creating scheduled events to execute AWS Lambda functions](./scheduled-events-invoking-lambda-example.md)
- [Building an Amazon Lex chatbot](./lex-bot-example.md)
