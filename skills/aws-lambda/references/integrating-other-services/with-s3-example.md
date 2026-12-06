---
source: https://docs.aws.amazon.com/lambda/latest/dg/with-s3-example.html
---

# Tutorial: Using an Amazon S3 trigger to invoke a Lambda Event Function

## Signature / Usage

In this tutorial, you use the console to create a Lambda Event Function and configure a trigger for an Amazon Simple Storage Service (Amazon S3) bucket. Every time that you add an object to your Amazon S3 bucket, your function runs and outputs the object type to Amazon CloudWatch Logs.

This tutorial demonstrates how to:

1. Create an Amazon S3 bucket.

1. Create a Lambda Event Function that returns the object type of objects in an Amazon S3 bucket.

1. Configure a Lambda trigger that invokes your function when objects are uploaded to your bucket.

1. Test your function, first with a dummy event, and then using the trigger.

By completing these steps, you'll learn how to configure a Lambda Event Function to run whenever objects are added to or deleted from an Amazon S3 bucket. You can complete this tutorial using only the AWS Management Console.

### Create an Amazon S3 bucket

**To create an Amazon S3 bucket**

1. Open the [Amazon S3 console](https://console.aws.amazon.com/s3) and select the **General purpose buckets** page.

1. Select the AWS Region closest to your geographical location. You can change your region using the drop-down list at the top of the screen. Later in the tutorial, you must create your Lambda Event Function in the same Region.

1. Choose **Create bucket**.

1. Under **General configuration**, do the following:

   1. For **Bucket type**, ensure **General purpose** is selected.

   1. For **Bucket name**, enter a globally unique name that meets the Amazon S3 [Bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html). Bucket names can contain only lower case letters, numbers, dots (.), and hyphens (-).

1. Leave all other options set to their default values and choose **Create bucket**.

### Upload a test object to your bucket

**To upload a test object**

1. Open the [Buckets](https://console.aws.amazon.com/s3/buckets) page of the Amazon S3 console and choose the bucket you created during the previous step.

1. Choose **Upload**.

1. Choose **Add files** and select the object that you want to upload. You can select any file (for example, `HappyFace.jpg`).

1. Choose **Open**, then choose **Upload**.

Later in the tutorial, you'll test your Lambda Event Function using this object.

### Create a permissions policy

Create a permissions policy that allows Lambda to get objects from an Amazon S3 bucket and to write to Amazon CloudWatch Logs.

**To create the policy**

1. Open the [Policies page](https://console.aws.amazon.com/iam/home#/policies) of the IAM console.

1. Choose **Create Policy**.

1. Choose the **JSON** tab, and then paste the following custom policy into the JSON editor.

#### JSON

Adapted (not in the official docs): the `s3:GetObject` Resource is limited to the objects of the bucket you create for this tutorial (replace `amzn-s3-demo-bucket` with its name) instead of every bucket.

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
               "Resource": "arn:aws:s3:::amzn-s3-demo-bucket/*"
           }
       ]
   }
   ```

1. Choose **Next: Tags**.

1. Choose **Next: Review**.

1. Under **Review policy**, for the policy **Name**, enter **s3-trigger-tutorial**.

1. Choose **Create policy**.

### Create an execution role

An [execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html) is an AWS Identity and Access Management (IAM) role that grants a Lambda Event Function permission to access AWS services and resources. In this step, create an execution role using the permissions policy that you created in the previous step.

**To create an execution role and attach your custom permissions policy**

1. Open the [Roles page](https://console.aws.amazon.com/iam/home#/roles) of the IAM console.

1. Choose **Create role**.

1. For the type of trusted entity, choose **AWS service**, then for the use case, choose **Lambda**.

1. Choose **Next**.

1. In the policy search box, enter **s3-trigger-tutorial**.

1. In the search results, select the policy that you created (`s3-trigger-tutorial`), and then choose **Next**.

1. Under **Role details**, for the **Role name**, enter **lambda-s3-trigger-role**, then choose **Create role**.

### Create the Lambda Event Function

Create a Lambda Event Function in the console using the Python 3.14 runtime.

**To create the Lambda Event Function**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Make sure you're working in the same AWS Region you created your Amazon S3 bucket in. You can change your Region using the drop-down list at the top of the screen.

1. Choose **Create Event Function**.

1. Choose **Author from scratch**

1. Under **Basic information**, do the following:

   1. For **Function name**, enter `s3-trigger-tutorial`

   1. For **Runtime**, choose **Python 3.14**.

   1. For **Architecture**, choose **x86\_64**.

1. In the **Change default execution role** tab, do the following:

   1. Expand the tab, then choose **Use an existing role**.

   1. Select the `lambda-s3-trigger-role` you created earlier.

1. Choose **Create Event Function**.

### Deploy the Event Function code

This tutorial uses the Python 3.14 runtime, but we've also provided example code files for other runtimes. You can select the tab in the following box to see the code for the runtime you're interested in.

The Lambda Event Function retrieves the key name of the uploaded object and the name of the bucket from the `event` parameter it receives from Amazon S3. The function then uses the [get\_object](https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/s3/client/get_object.html) method from the AWS SDK for Python (Boto3) to retrieve the object's metadata, including the content type (MIME type) of the uploaded object.

**To deploy the Event Function code**

1. Choose the **Python** tab in the following box and copy the code.

#### JavaScript

**SDK for JavaScript (v3)**
There's more on GitHub. Find the complete example and learn how to set up and run in the [Serverless examples](https://github.com/aws-samples/serverless-snippets/tree/main/integration-s3-to-lambda) repository.
Consuming an S3 event with Lambda using JavaScript.

Adapted (not in the official docs): the handler loops over every record in `event.Records` instead of only the first, and a failure is thrown so that the invocation is reported as failed.

   ```javascript
   import { S3Client, HeadObjectCommand } from "@aws-sdk/client-s3";
   
   const client = new S3Client();
   
   export const handler = async (event, context) => {

       const contentTypes = [];

       // Process every record in the event; a failure is thrown so that Lambda reports the invocation as failed
       for (const record of event.Records) {
           // Get the object from the record and show its content type
           const bucket = record.s3.bucket.name;
           const key = decodeURIComponent(record.s3.object.key.replace(/\+/g, ' '));

           try {
               const { ContentType } = await client.send(new HeadObjectCommand({
                   Bucket: bucket,
                   Key: key,
               }));

               console.log('CONTENT TYPE:', ContentType);
               contentTypes.push(ContentType);

           } catch (err) {
               console.log(err);
               const message = `Error getting object ${key} from bucket ${bucket}. Make sure they exist and your bucket is in the same region as this function.`;
               console.log(message);
               throw new Error(message);
           }
       }

       return contentTypes;
   };
   ```
Consuming an S3 event with Lambda using TypeScript.

Adapted (not in the official docs): the handler loops over every record in `event.Records` instead of only the first, and a failure is thrown so that the invocation is reported as failed.

   ```javascript
   // Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
   // SPDX-License-Identifier: Apache-2.0
   import { S3Event } from 'aws-lambda';
   import { S3Client, HeadObjectCommand } from '@aws-sdk/client-s3';
   
   const s3 = new S3Client({ region: process.env.AWS_REGION });
   
   export const handler = async (event: S3Event): Promise<(string | undefined)[]> => {
     const contentTypes: (string | undefined)[] = [];
     // Process every record in the event; a failure is thrown so that Lambda reports the invocation as failed
     for (const record of event.Records) {
       // Get the object from the record and show its content type
       const bucket = record.s3.bucket.name;
       const key = decodeURIComponent(record.s3.object.key.replace(/\+/g, ' '));
       const params = {
         Bucket: bucket,
         Key: key,
       };
       try {
         const { ContentType } = await s3.send(new HeadObjectCommand(params));
         console.log('CONTENT TYPE:', ContentType);
         contentTypes.push(ContentType);
       } catch (err) {
         console.log(err);
         const message = `Error getting object ${key} from bucket ${bucket}. Make sure they exist and your bucket is in the same region as this function.`;
         console.log(message);
         throw new Error(message);
       }
     }
     return contentTypes;
   };
   ```

#### Python

**SDK for Python (Boto3)**
There's more on GitHub. Find the complete example and learn how to set up and run in the [Serverless examples](https://github.com/aws-samples/serverless-snippets/tree/main/integration-s3-to-lambda) repository.
Consuming an S3 event with Lambda using Python.

Adapted (not in the official docs): the handler loops over every record in `event['Records']` instead of only the first, and a failure is re-raised so that the invocation is reported as failed.

   ```python
   # Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
   # SPDX-License-Identifier: Apache-2.0
   import json
   import urllib.parse
   import boto3
   
   print('Loading function')
   
   s3 = boto3.client('s3')
   
   
   def lambda_handler(event, context):
       #print("Received event: " + json.dumps(event, indent=2))
   
       content_types = []
       # Process every record in the event; a failure is re-raised so that Lambda reports the invocation as failed
       for record in event['Records']:
           # Get the object from the record and show its content type
           bucket = record['s3']['bucket']['name']
           key = urllib.parse.unquote_plus(record['s3']['object']['key'], encoding='utf-8')
           try:
               response = s3.get_object(Bucket=bucket, Key=key)
               print("CONTENT TYPE: " + response['ContentType'])
               content_types.append(response['ContentType'])
           except Exception as e:
               print(e)
               print('Error getting object {} from bucket {}. Make sure they exist and your bucket is in the same region as this function.'.format(key, bucket))
               raise e
       return content_types
   ```

#### Rust

**SDK for Rust**
There's more on GitHub. Find the complete example and learn how to set up and run in the [Serverless examples](https://github.com/aws-samples/serverless-snippets/tree/main/integration-s3-to-lambda) repository.
Consuming an S3 event with Lambda using Rust.

   Adapted (not in the official docs): the handler returns the S3 `GetObject` error instead of logging it and reporting success, and the object key from the event is URL-decoded (using the `urlencoding` crate) before it is passed to `GetObject`, and every record in the event is processed (not only the first).

   ```rust
   // Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
   // SPDX-License-Identifier: Apache-2.0
   use aws_lambda_events::event::s3::S3Event;
   use aws_sdk_s3::{Client};
   use lambda_runtime::{run, service_fn, Error, LambdaEvent};
   
   
   /// Main function
   #[tokio::main]
   async fn main() -> Result<(), Error> {
       tracing_subscriber::fmt()
           .with_max_level(tracing::Level::INFO)
           .with_target(false)
           .without_time()
           .init();
   
       // Initialize the AWS SDK for Rust
       let config = aws_config::load_from_env().await;
       let s3_client = Client::new(&config);
   
       let res = run(service_fn(|request: LambdaEvent<S3Event>| {
           function_handler(&s3_client, request)
       })).await;
   
       res
   }
   
   async fn function_handler(
       s3_client: &Client,
       evt: LambdaEvent<S3Event>
   ) -> Result<(), Error> {
       tracing::info!(records = ?evt.payload.records.len(), "Received request from SQS");
   
       if evt.payload.records.len() == 0 {
           tracing::info!("Empty S3 event received");
       }
   
       // Process every record in the event
       for record in &evt.payload.records {
           let bucket = record.s3.bucket.name.as_ref().expect("Bucket name to exist");
           let raw_key = record.s3.object.key.as_ref().expect("Object key to exist");
           // The key in the event is URL-encoded: replace '+' with a space, then percent-decode
           let key = urlencoding::decode(&raw_key.replace('+', " ")).expect("Object key to be valid UTF-8").into_owned();

           tracing::info!("Request is for {} and object {}", bucket, key);

           let s3_get_object_result = s3_client
               .get_object()
               .bucket(bucket)
               .key(&key)
               .send()
               .await;

           match s3_get_object_result {
               Ok(_) => tracing::info!("S3 Get Object success, the s3GetObjectResult contains a 'body' property of type ByteStream"),
               Err(e) => {
                   tracing::error!("Failure with S3 Get Object request");
                   // Return the error so that the invocation is reported as failed
                   return Err(e.into());
               }
           }
       }

       Ok(())
   }
   ```

1. In the **Code source** pane on the Lambda console, paste the code into the code editor, replacing the code that Lambda created.

1. In the **DEPLOY** section, choose **Deploy** to update your function's code:

### Create the Amazon S3 trigger

**To create the Amazon S3 trigger**

1. In the **Function overview** pane, choose **Add trigger**.

1. Select **S3**.

1. Under **Bucket**, select the bucket you created earlier in the tutorial.

1. Under **Event types**, be sure that **All object create events** is selected.

1. Under **Recursive invocation**, select the check box to acknowledge that using the same Amazon S3 bucket for input and output is not recommended.

1. Choose **Add**.

> [!NOTE]
> When you create an Amazon S3 trigger for a Lambda Event Function using the Lambda console, Amazon S3 configures an [event notification](https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventNotifications.html) on the bucket you specify. Before configuring this event notification, Amazon S3 performs a series of checks to confirm that the event destination exists and has the required IAM policies. Amazon S3 also performs these tests on any other event notifications configured for that bucket.
> Because of this check, if the bucket has previously configured event destinations for resources that no longer exist, or for resources that don't have the required permissions policies, Amazon S3 won't be able to create the new event notification. You'll see the following error message indicating that your trigger couldn't be created:

```
An error occurred when creating the trigger: Unable to validate the following destination configurations.
```
You can see this error if you previously configured a trigger for another Lambda Event Function using the same bucket, and you have since deleted the function or modified its permissions policies.

### Test your Lambda Event Function with a dummy event

**To test the Lambda Event Function with a dummy event**

1. In the Lambda console page for your function, choose the **Test** tab.

1. For **Event name**, enter `MyTestEvent`.

1. In the **Event JSON**, paste the following test event. Be sure to replace these values:
   - Replace `us-east-1` with the region you created your Amazon S3 bucket in.
   - Replace both instances of `amzn-s3-demo-bucket` with the name of your own Amazon S3 bucket.
   - Replace `test%2FKey` with the name of the test object you uploaded to your bucket earlier (for example, `HappyFace.jpg`).

   ```JSON
   {
     "Records": [
       {
         "eventVersion": "2.0",
         "eventSource": "aws:s3",
         "awsRegion": "{{us-east-1}}",
         "eventTime": "1970-01-01T00:00:00.000Z",
         "eventName": "ObjectCreated:Put",
         "userIdentity": {
           "principalId": "EXAMPLE"
         },
         "requestParameters": {
           "sourceIPAddress": "127.0.0.1"
         },
         "responseElements": {
           "x-amz-request-id": "EXAMPLE123456789",
           "x-amz-id-2": "EXAMPLE123/5678abcdefghijklambdaisawesome/mnopqrstuvwxyzABCDEFGH"
         },
         "s3": {
           "s3SchemaVersion": "1.0",
           "configurationId": "testConfigRule",
           "bucket": {
             "name": "{{amzn-s3-demo-bucket}}",
             "ownerIdentity": {
               "principalId": "EXAMPLE"
             },
             "arn": "arn:aws:s3:::{{amzn-s3-demo-bucket}}"
           },
           "object": {
             "key": "{{test%2Fkey}}",
             "size": 1024,
             "eTag": "0123456789abcdef0123456789abcdef",
             "sequencer": "0A1B2C3D4E5F678901"
           }
         }
       }
     ]
   }
   ```

1. Choose **Save**.

1. Choose **Test**.

1. If your function runs successfully, you'll see output similar to the following in the **Execution results** tab.

   ```
   Response
   ["image/jpeg"]
   
   Function Logs
   START RequestId: 12b3cae7-5f4e-415e-93e6-416b8f8b66e6 Version: $LATEST
   2021-02-18T21:40:59.280Z    12b3cae7-5f4e-415e-93e6-416b8f8b66e6    INFO    INPUT BUCKET AND KEY:  { Bucket: 'amzn-s3-demo-bucket', Key: 'HappyFace.jpg' }
   2021-02-18T21:41:00.215Z    12b3cae7-5f4e-415e-93e6-416b8f8b66e6    INFO    CONTENT TYPE: image/jpeg
   END RequestId: 12b3cae7-5f4e-415e-93e6-416b8f8b66e6
   REPORT RequestId: 12b3cae7-5f4e-415e-93e6-416b8f8b66e6    Duration: 976.25 ms    Billed Duration: 977 ms    Memory Size: 128 MB    Max Memory Used: 90 MB    Init Duration: 430.47 ms        
   
   Request ID
   12b3cae7-5f4e-415e-93e6-416b8f8b66e6
   ```

#### Test the Lambda Event Function with the Amazon S3 trigger

To test your function with the configured trigger, upload an object to your Amazon S3 bucket using the console. To verify that your Lambda Event Function ran as expected, use CloudWatch Logs to view your function's output.

**To upload an object to your Amazon S3 bucket**

1. Open the [Buckets](https://console.aws.amazon.com/s3/buckets) page of the Amazon S3 console and choose the bucket that you created earlier.

1. Choose **Upload**.

1. Choose **Add files** and use the file selector to choose an object you want to upload. This object can be any file you choose.

1. Choose **Open**, then choose **Upload**.

**To verify the Event Function invocation using CloudWatch Logs**

1. Open the [CloudWatch](https://console.aws.amazon.com/cloudwatch/home) console.

1. Make sure you're working in the same AWS Region you created your Lambda Event Function in. You can change your Region using the drop-down list at the top of the screen.

1. Choose **Logs**, then choose **Log groups**.

1. Choose the log group for your function (`/aws/lambda/s3-trigger-tutorial`).

1. Under **Log streams**, choose the most recent log stream.

1. If your function was invoked correctly in response to your Amazon S3 trigger, you'll see output similar to the following. The `CONTENT TYPE` you see depends on the type of file you uploaded to your bucket.

   ```
   2022-05-09T23:17:28.702Z	0cae7f5a-b0af-4c73-8563-a3430333cc10	INFO	CONTENT TYPE: {{image/jpeg}}
   ```

### Clean up your resources

You can now delete the resources that you created for this tutorial, unless you want to retain them. By deleting AWS resources that you're no longer using, you prevent unnecessary charges to your AWS account.

**To delete the Lambda Event Function**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Select the Event Function that you created.

1. Choose **Actions**, **Delete**.

1. Type **confirm** in the text input field and choose **Delete**.

**To delete the execution role**

1. Open the [Roles page](https://console.aws.amazon.com/iam/home#/roles) of the IAM console.

1. Select the execution role that you created.

1. Choose **Delete**.

1. Enter the name of the role in the text input field and choose **Delete**.

**To delete the S3 bucket**

Adapted (not in the official docs): a step that empties the bucket is added before it is deleted, because Amazon S3 does not delete a bucket that still holds objects.

1. Open the [Amazon S3 console.](https://console.aws.amazon.com/s3/home#)

1. Select the bucket you created.

1. Choose **Empty**, type **permanently delete** in the text input field and choose **Empty** to delete the objects in the bucket (a bucket that still contains objects cannot be deleted).

1. Choose **Delete**.

1. Enter the name of the bucket in the text input field.

1. Choose **Delete bucket**.

### Next steps

In [Tutorial: Using an Amazon S3 trigger to create thumbnail images](https://docs.aws.amazon.com/lambda/latest/dg/with-s3-tutorial.html), the Amazon S3 trigger invokes a function that creates a thumbnail image for each image file that is uploaded to a bucket. This tutorial requires a moderate level of AWS and Lambda domain knowledge. It demonstrates how to create resources using the AWS Command Line Interface (AWS CLI) and how to create a .zip file archive deployment package for the function and its dependencies.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/with-s3-example.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/with-s3-example.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Dropped languages: .NET, Go, Java, PHP, Ruby (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Distance: Amazon S3 here is AWS object storage and invokes AWS Lambda; for Cloudflare R2, Google Cloud Storage and Supabase Storage see `cloudflare-storage`, `gcp-storage` and `supabase`.
- Adapted from the official docs: the `s3:GetObject` permission in the tutorial IAM policy is limited to `arn:aws:s3:::amzn-s3-demo-bucket/*` instead of all buckets, the Rust handler returns the `GetObject` error and URL-decodes the object key from the event (add the `urlencoding` crate), the clean-up steps empty the bucket before deleting it, and all language examples process every record in the S3 event instead of only the first.

## Related

- [integrating-other-services](./README.md)
- [with-s3](./with-s3.md)
- [lambda-services](./lambda-services.md)
