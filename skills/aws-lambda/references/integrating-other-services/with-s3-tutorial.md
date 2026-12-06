---
source: https://docs.aws.amazon.com/lambda/latest/dg/with-s3-tutorial.html
---

# Tutorial: Using an Amazon S3 trigger to create thumbnail images

## Signature / Usage

If you're looking for a simpler example to learn how to configure an Amazon S3 trigger for Lambda, you can try [Tutorial: Using an Amazon S3 trigger to invoke a Lambda function](https://docs.aws.amazon.com/lambda/latest/dg/with-s3-example.html).

### Prerequisites

#### Install the AWS Command Line Interface

If you have not yet installed the AWS Command Line Interface, follow the steps at [Installing or updating the latest version of the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) to install it.

The tutorial requires a command line terminal or shell to run commands. In Linux and macOS, use your preferred shell and package manager.

> [!NOTE]
> In Windows, some Bash CLI commands that you commonly use with Lambda (such as `zip`) are not supported by the operating system's built-in terminals. To get a Windows-integrated version of Ubuntu and Bash, [install the Windows Subsystem for Linux](https://docs.microsoft.com/en-us/windows/wsl/install-win10).

### Create two Amazon S3 buckets

First create two Amazon S3 buckets. The first bucket is the source bucket you upload your images to. The second bucket is used by Lambda to save the resized thumbnail when you invoke your function.

#### AWS Management Console

**To create the Amazon S3 buckets (console)**

1. Open the [Amazon S3 console](https://console.aws.amazon.com/s3) and select the **General purpose buckets** page.

1. Select the AWS Region closest to your geographical location. You can change your region using the drop-down list at the top of the screen. Later in the tutorial, you must create your Lambda Event Function in the same Region.  

1. Choose **Create bucket**.

1. Under **General configuration**, do the following:

   1. For **Bucket type**, ensure **General purpose** is selected.

   1. For **Bucket name**, enter a globally unique name that meets the Amazon S3 [Bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html). Bucket names can contain only lower case letters, numbers, dots (.), and hyphens (-).

1. Leave all other options set to their default values and choose **Create bucket**.

1. Repeat steps 1 to 5 to create your destination bucket. For **Bucket name**, enter `amzn-s3-demo-source-bucket-resized`, where `amzn-s3-demo-source-bucket` is the name of the source bucket you just created.

### Create a permissions policy

The first step in creating your Lambda Event Function is to create a permissions policy. This policy gives your function the permissions it needs to access other AWS resources. For this tutorial, the policy gives Lambda read and write permissions for Amazon S3 buckets and allows it to write to Amazon CloudWatch Logs.

#### AWS Management Console

**To create the policy (console)**

1. Open the [Policies](https://console.aws.amazon.com/iamv2/home#policies) page of the AWS Identity and Access Management (IAM) console.

1. Choose **Create policy**.

1. Choose the **JSON** tab, and then paste the following custom policy into the JSON editor.  

   Adapted (not in the official docs): the `s3:GetObject` Resource is limited to the objects of the source bucket (`arn:aws:s3:::amzn-s3-demo-source-bucket/*`) and the `s3:PutObject` Resource to the objects of the destination bucket (`arn:aws:s3:::amzn-s3-demo-source-bucket-resized/*`) instead of `arn:aws:s3:::*/*` (objects in all buckets); replace `amzn-s3-demo-source-bucket` with the name of your source bucket.

   ```json
   {
       "Version":"2012-10-17",
       "Statement": [
           {
               "Effect": "Allow",
               "Action": [
                   "logs:PutLogEvents",
                   "logs:CreateLogGroup",
                   "logs:CreateLogStream"
               ],
               "Resource": "arn:aws:logs:*:*:*"
           },
           {
               "Effect": "Allow",
               "Action": [
                   "s3:GetObject"
               ],
               "Resource": "arn:aws:s3:::amzn-s3-demo-source-bucket/*"
           },
           {
               "Effect": "Allow",
               "Action": [
                   "s3:PutObject"
               ],
               "Resource": "arn:aws:s3:::amzn-s3-demo-source-bucket-resized/*"
           }
       ]
   }
   ```

1. Choose **Next**.

1. Under **Policy details**, for **Policy name**, enter `LambdaS3Policy`.

1. Choose **Create policy**.

#### AWS CLI

**To create the policy (AWS CLI)**

1. Save the following JSON in a file named `policy.json`.  

   Adapted (not in the official docs): the `s3:GetObject` Resource is limited to the objects of the source bucket (`arn:aws:s3:::amzn-s3-demo-source-bucket/*`) and the `s3:PutObject` Resource to the objects of the destination bucket (`arn:aws:s3:::amzn-s3-demo-source-bucket-resized/*`) instead of `arn:aws:s3:::*/*` (objects in all buckets); replace `amzn-s3-demo-source-bucket` with the name of your source bucket.

   ```json
   {
       "Version":"2012-10-17",
       "Statement": [
           {
               "Effect": "Allow",
               "Action": [
                   "logs:PutLogEvents",
                   "logs:CreateLogGroup",
                   "logs:CreateLogStream"
               ],
               "Resource": "arn:aws:logs:*:*:*"
           },
           {
               "Effect": "Allow",
               "Action": [
                   "s3:GetObject"
               ],
               "Resource": "arn:aws:s3:::amzn-s3-demo-source-bucket/*"
           },
           {
               "Effect": "Allow",
               "Action": [
                   "s3:PutObject"
               ],
               "Resource": "arn:aws:s3:::amzn-s3-demo-source-bucket-resized/*"
           }
       ]
   }
   ```

1. From the directory you saved the JSON policy document in, run the following CLI command.

   ```
   aws iam create-policy --policy-name LambdaS3Policy --policy-document file://policy.json
   ```

### Create an execution role

An execution role is an IAM role that grants a Lambda Event Function permission to access AWS services and resources. To give your function read and write access to an Amazon S3 bucket, you attach the permissions policy you created in the previous step.

#### AWS Management Console

**To create an execution role and attach your permissions policy (console)**

1. Open the [Roles](https://console.aws.amazon.com/iamv2/home#roles) page of the (IAM) console.

1. Choose **Create role**.

1. For **Trusted entity type**, select **AWS service**, and for **Use case**, select **Lambda**.

1. Choose **Next**.

1. Add the permissions policy you created in the previous step by doing the following:

   1. In the policy search box, enter `LambdaS3Policy`.

   1. In the search results, select the check box for `LambdaS3Policy`.

   1. Choose **Next**.

1. Under **Role details**, for the **Role name** enter `LambdaS3Role`.

1. Choose **Create role**.

#### AWS CLI

**To create an execution role and attach your permissions policy (AWS CLI)**

1. Save the following JSON in a file named `trust-policy.json`. This trust policy allows Lambda to use the role's permissions by giving the service principal `lambda.amazonaws.com` permission to call the AWS Security Token Service (AWS STS) `AssumeRole` action.  

   ```json
   {
     "Version":"2012-10-17",
     "Statement": [
       {
         "Effect": "Allow",
         "Principal": {
           "Service": "lambda.amazonaws.com"
         },
         "Action": "sts:AssumeRole"
       }
     ]
   }
   ```

1. From the directory you saved the JSON trust policy document in, run the following CLI command to create the execution role.

   ```
   aws iam create-role --role-name LambdaS3Role --assume-role-policy-document file://trust-policy.json
   ```

1. To attach the permissions policy you created in the previous step, run the following CLI command. Replace the AWS account number in the policy's ARN with your own account number.

   ```
   aws iam attach-role-policy --role-name LambdaS3Role --policy-arn arn:aws:iam::{{123456789012}}:policy/LambdaS3Policy
   ```

### Create the Lambda Event Function

#### AWS Management Console

**To create the Event Function (console)**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Make sure you're working in the same AWS Region you created your Amazon S3 bucket in. You can change your region using the drop-down list at the top of the screen.  

1. Choose **Create Event Function**.

1. Choose **Author from scratch**.

1. Under **Basic information**, do the following:

   1. For **Function name**, enter `CreateThumbnail`.

   1. For **Runtime**, choose either **Node.js 22.x** or **Python 3.12** according to the language you chose for your function.

   1. For **Architecture**, choose **x86\_64**.

1. In the **Change default execution role** tab, do the following:

   1. Expand the tab, then choose **Use an existing role**.

   1. Select the `LambdaS3Role` you created earlier.

1. Choose **Create Event Function**.

### Configure Amazon S3 to invoke the Event Function

For your Lambda Event Function to run when you upload an image to your source bucket, you need to configure a trigger for your function. You can configure the Amazon S3 trigger using either the console or the AWS CLI.

> [!IMPORTANT]
> This procedure configures the Amazon S3 bucket to invoke your function every time that an object is created in the bucket. Be sure to configure this only on the source bucket. If your Lambda Event Function creates objects in the same bucket that invokes it, your function can be [invoked continuously in a loop](https://serverlessland.com/content/service/lambda/guides/aws-lambda-operator-guide/recursive-runaway). This can result in un expected charges being billed to your AWS account.

#### AWS Management Console

**To configure the Amazon S3 trigger (console)**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console and choose your function (`CreateThumbnail`).

1. Choose **Add trigger**.

1. Select **S3**.

1. Under **Bucket**, select your source bucket.

1. Under **Event types**, select **All object create events**.

1. Under **Recursive invocation**, select the check box to acknowledge that using the same Amazon S3 bucket for input and output is not recommended. You can learn more about recursive invocation patterns in Lambda by reading [Recursive patterns that cause run-away Lambda functions](https://serverlessland.com/content/service/lambda/guides/aws-lambda-operator-guide/recursive-runaway) in Serverless Land.

1. Choose **Add**.

   When you create a trigger using the Lambda console, Lambda automatically creates a [resource based policy](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html) to give the service you select permission to invoke your function.

### Clean up your resources

You can now delete the resources that you created for this tutorial, unless you want to retain them. By deleting AWS resources that you're no longer using, you prevent unnecessary charges to your AWS account.

**To delete the Lambda Event Function**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Select the Event Function that you created.

1. Choose **Actions**, **Delete**.

1. Type **confirm** in the text input field and choose **Delete**.

**To delete the policy that you created**

1. Open the [Policies page](https://console.aws.amazon.com/iam/home#/policies) of the IAM console.

1. Select the policy that you created (**LambdaS3Policy**).

1. Choose **Policy actions**, **Delete**.

1. Choose **Delete**.

**To delete the execution role**

1. Open the [Roles page](https://console.aws.amazon.com/iam/home#/roles) of the IAM console.

1. Select the execution role that you created.

1. Choose **Delete**.

1. Enter the name of the role in the text input field and choose **Delete**.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/with-s3-tutorial.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/with-s3-tutorial.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Adapted from the official docs: in the permissions policy of both tabs (console and AWS CLI) the `s3:GetObject` permission is limited to `arn:aws:s3:::amzn-s3-demo-source-bucket/*` and the `s3:PutObject` permission to `arn:aws:s3:::amzn-s3-demo-source-bucket-resized/*` (the two buckets created in this tutorial) instead of `arn:aws:s3:::*/*` (objects in all buckets). The statement for `arn:aws:logs:*:*:*` is unchanged.
- Corrected from the official docs: the source says "AWSLambdaS3Policy"; https://docs.aws.amazon.com/lambda/latest/dg/with-s3-tutorial.html (retrieved 2026-12-02) shows `LambdaS3Policy`, the policy name that the "Create a permissions policy" steps of the same page give (`aws iam create-policy --policy-name LambdaS3Policy`).
- Omitted: the "Create the Event Function deployment package" section (the Node.js and Python handler examples, the `npm install sharp@0.32.6` and `pip install` steps and the .zip steps), the "To upload the Event Function code (console)" procedure, the AWS CLI tab of "Create the Lambda Event Function", the introductions of that section and of its console procedure, and the parts of the page that describe or test the handler: the introduction (what the function outputs, the list of tutorial steps and its closing paragraph), the sentence of the prerequisites on Python and Node.js tools, the section "Upload a test image to your source bucket" (used only by the tests), and the sections "Test your Lambda Event Function with a dummy event" and "Test your Event Function using the Amazon S3 trigger". The Node.js handler reads only the first record (`Records[0]`) of the S3 event and returns without an error when a step fails, the sharp binary is installed for the build machine, the Python handler leaves its files in `/tmp`, and the Python package is built for Python 3.12 while the AWS CLI command creates the function with `python3.14`; fixing them would need code and steps that are not in the source.
- Omitted: the AWS CLI tab of "Create two Amazon S3 buckets". Its commands pass `LocationConstraint=us-east-1`, and the `BucketLocationConstraint` enum of the Amazon S3 API model (https://github.com/aws/api-models-aws commit 5f67801665323ce243c208079783ed895324e99a, 2026-11-30, `models/s3/service/2006-03-01/s3-2006-03-01.json`) has no `us-east-1` value.
- Omitted: the AWS CLI tab of "Configure Amazon S3 to invoke the Event Function". Its `notification.json` subscribes to `s3:ObjectCreated:Put` only, while the console tab selects **All object create events**.
- Omitted: the sentence "If you want to use the AWS CLI to complete the tutorial, install the latest version of the AWS Command Line Interface." of the prerequisites (its link target is empty in the source); the installation steps follow under "Install the AWS Command Line Interface".
- Omitted: the "To delete the S3 bucket" procedure. It deletes the bucket without emptying it, but the tutorial uploads test images to the source bucket and the function writes thumbnails to the destination bucket, and the Amazon S3 User Guide (https://docs.aws.amazon.com/AmazonS3/latest/userguide/delete-bucket.html, retrieved 2026-12-06, as recorded in `with-s3-example`) states "Before you can delete a general purpose bucket, you must empty it".
- Caution: the clean-up deletes the policy `LambdaS3Policy` before the execution role `LambdaS3Role` that it is attached to. The steps use the IAM console; for the `DeletePolicy` API, the IAM API model (https://github.com/aws/api-models-aws commit 5f67801665323ce243c208079783ed895324e99a, 2026-11-30, `models/iam/service/2010-05-08/iam-2010-05-08.json`) states "Before you can delete a managed policy, you must first detach the policy from all users, groups, and roles that it is attached to."
- Distance: Amazon S3 here is AWS object storage and invokes AWS Lambda; for Cloudflare R2, Google Cloud Storage and Supabase Storage see `cloudflare-storage`, `gcp-storage` and `supabase`.

## Related

- [integrating-other-services](./README.md)
- [with-s3](./with-s3.md)
- [with-s3-example](./with-s3-example.md)
- [services-s3-batch](./services-s3-batch.md)
