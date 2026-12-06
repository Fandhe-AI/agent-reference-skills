---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-invoke-lambda.html
---

# Invoke AWS Lambda function

## Signature / Usage

You can use Amazon S3 Batch Operations to perform large-scale batch operations on Amazon S3 objects. The **Invoke AWS Lambda function** Batch Operations operation initiates AWS Lambda functions to perform custom actions on objects that are listed in a manifest. This section describes how to create a Lambda function to use with S3 Batch Operations and how to create a job to invoke the function. The S3 Batch Operations job uses the `LambdaInvoke` operation to run a Lambda function on every object listed in a manifest.

You can work with S3 Batch Operations by using the Amazon S3 console, AWS Command Line Interface (AWS CLI), AWS SDKs, or Amazon S3 REST API. For more information about using Lambda, see [Getting Started with AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/getting-started.html) in the *AWS Lambda Developer Guide*. 

The following sections explain how you can get started using S3 Batch Operations with Lambda.

### Using Lambda with Batch Operations

When using S3 Batch Operations with AWS Lambda, you must create new Lambda functions specifically for use with S3 Batch Operations. You can't reuse existing Amazon S3 event-based functions with S3 Batch Operations. Event functions can only receive messages; they don't return messages. The Lambda functions that are used with S3 Batch Operations must accept and return messages. For more information about using Lambda with Amazon S3 events, see [Using AWS Lambda with Amazon S3](https://docs.aws.amazon.com/lambda/latest/dg/with-s3.html) in the *AWS Lambda Developer Guide*.

You create an S3 Batch Operations job that invokes your Lambda function. The job runs the same Lambda function on all of the objects listed in your manifest. You can control what versions of your Lambda function to use while processing the objects in your manifest. S3 Batch Operations support unqualified Amazon Resource Names (ARNs), aliases, and specific versions. For more information, see [Introduction to AWS Lambda Versioning](https://docs.aws.amazon.com/lambda/latest/dg/versioning-intro.html) in the *AWS Lambda Developer Guide*.

If you provide the S3 Batch Operations job with a function ARN that uses an alias or the `$LATEST` qualifier, and you update the version that either of those points to, S3 Batch Operations starts calling the new version of your Lambda function. This can be useful when you want to update functionality part of the way through a large job. If you don't want S3 Batch Operations to change the version that's used, provide the specific version in the `FunctionARN` parameter when you create your job.

A single AWS Lambda job with S3 Batch Operations can support a manifest with up to 20 billion objects.

#### Using Lambda and Batch Operations with directory buckets

Directory buckets are a type of Amazon S3 bucket that's designed for workloads or performance-critical applications that require consistent single-digit millisecond latency. For more information, see [Directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html).

There are special requirements for using Batch Operations to invoke Lambda functions that act on directory buckets. For example, you must structure your Lambda request using an updated JSON schema, and specify [InvocationSchemaVersion](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_LambdaInvokeOperation.html#AmazonS3-Type-control_LambdaInvokeOperation-InvocationSchemaVersion) 2.0 (not 1.0) when you create the job. This updated schema allows you to specify optional key-value pairs for [UserArguments](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_LambdaInvokeOperation.html#AmazonS3-Type-control_LambdaInvokeOperation-UserArguments), which you can use to modify certain parameters of existing Lambda functions. For more information, see [Automate object processing in Amazon S3 directory buckets with S3 Batch Operations and AWS Lambda](https://aws.amazon.com/blogs/storage/automate-object-processing-in-amazon-s3-directory-buckets-with-s3-batch-operations-and-aws-lambda/) in the AWS Storage Blog.

#### Response and result codes

S3 Batch Operations invokes the Lambda function with one or more keys, each of which has a `TaskID` associated with it. S3 Batch Operations expects a per-key result code from Lambda functions. Any task IDs sent in the request which aren't returned with a per-key result code will be given the result code from the `treatMissingKeysAs` field. `treatMissingKeysAs` is an optional request field and defaults to `TemporaryFailure`. The following table contains the other possible result codes and values for the `treatMissingKeysAs` field. 

| Response code | Description | 
| --- | --- | 
| Succeeded | The task completed normally. If you requested a job completion report, the task's result string is included in the report. | 
| TemporaryFailure | The task suffered a temporary failure and will be redriven before the job completes. The result string is ignored. If this is the final redrive, the error message is included in the final report. | 
| PermanentFailure | The task suffered a permanent failure. If you requested a job-completion report, the task is marked as Failed and includes the error message string. Result strings from failed tasks are ignored. | 

### Creating a Lambda function to use with S3 Batch Operations

This section provides example AWS Identity and Access Management (IAM) permissions that you must use with your Lambda function. It also contains an example Lambda function to use with S3 Batch Operations. If you have never created a Lambda function before, see [Tutorial: Using AWS Lambda with Amazon S3](https://docs.aws.amazon.com/lambda/latest/dg/with-s3-example.html) in the *AWS Lambda Developer Guide*.

You must create Lambda functions specifically for use with S3 Batch Operations. You can't reuse existing Amazon S3 event-based Lambda functions because Lambda functions that are used for S3 Batch Operations must accept and return special data fields. 

> [!IMPORTANT]
> AWS Lambda functions written in Java accept either [RequestHandler](https://github.com/aws/aws-lambda-java-libs/blob/master/aws-lambda-java-core/src/main/java/com/amazonaws/services/lambda/runtime/RequestHandler.java) or [RequestStreamHandler](https://github.com/aws/aws-lambda-java-libs/blob/master/aws-lambda-java-core/src/main/java/com/amazonaws/services/lambda/runtime/RequestStreamHandler.java) handler interfaces. However, to support S3 Batch Operations request and response format, AWS Lambda requires the `RequestStreamHandler` interface for custom serialization and deserialization of a request and response. This interface allows Lambda to pass an InputStream and OutputStream to the Java `handleRequest` method.   
> Be sure to use the `RequestStreamHandler` interface when using Lambda functions with S3 Batch Operations. If you use a `RequestHandler` interface, the batch job will fail with "Invalid JSON returned in Lambda payload" in the completion report.   
> For more information, see [Handler interfaces](https://docs.aws.amazon.com/lambda/latest/dg/java-handler.html#java-handler-interfaces) in the *AWS Lambda User Guide*.

#### Example IAM permissions

The following are examples of the IAM permissions that are necessary to use a Lambda function with S3 Batch Operations. 

**Example — S3 Batch Operations trust policy**  
The following is an example of the trust policy that you can use for the Batch Operations IAM role. This IAM role is specified when you create the job and gives Batch Operations permission to assume the IAM role.    

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "Service": "batchoperations.s3.amazonaws.com"
            },
            "Action": "sts:AssumeRole"
        }
    ]
}
```

**Example — Lambda IAM policy**  
The following is an example of an IAM policy that gives S3 Batch Operations permission to invoke the Lambda function and read the input manifest.    

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "BatchOperationsLambdaPolicy",
            "Effect": "Allow",
            "Action": [
                "s3:GetObject",
                "s3:GetObjectVersion",
                "s3:PutObject",
                "lambda:InvokeFunction"
            ],
            "Resource": "*"
        }
    ]
}
```

#### Example request and response

This section provides request and response examples for the Lambda function.

**Example Request**  
The following is a JSON example of a request for the Lambda function.  

Adapted (not in the official docs): `s3BucketArn` is written as an S3 bucket ARN without Region and account ID (see Notes).

```json
{
    "invocationSchemaVersion": "1.0",
    "invocationId": "YXNkbGZqYWRmaiBhc2RmdW9hZHNmZGpmaGFzbGtkaGZza2RmaAo",
    "job": {
        "id": "f3cc4f60-61f6-4a2b-8a21-d07600c373ce"
    },
    "tasks": [
        {
            "taskId": "dGFza2lkZ29lc2hlcmUK",
            "s3Key": "customerImage1.jpg",
            "s3VersionId": "1",
            "s3BucketArn": "arn:aws:s3:::amzn-s3-demo-bucket1"
        }
    ]
}
```

**Example Response**  
The following is a JSON example of a response for the Lambda function.  

Adapted (not in the official docs): the quote after `Mary Major` in `resultString` is escaped so that the JSON is valid (see Notes).

```json
{
  "invocationSchemaVersion": "1.0",
  "treatMissingKeysAs" : "PermanentFailure",
  "invocationId" : "YXNkbGZqYWRmaiBhc2RmdW9hZHNmZGpmaGFzbGtkaGZza2RmaAo",
  "results": [
    {
      "taskId": "dGFza2lkZ29lc2hlcmUK",
      "resultCode": "Succeeded",
      "resultString": "[\"Mary Major\", \"John Stiles\"]"
    }
  ]
}
```

#### Example Lambda function for S3 Batch Operations

The following example Python Lambda removes a delete marker from a versioned object.

As the example shows, keys from S3 Batch Operations are URL encoded. To use Amazon S3 with other AWS services, it's important that you URL decode the key that is passed from S3 Batch Operations.

Adapted (not in the official docs): the handler loops over every task in `event["tasks"]` and returns one result per `taskId`.

```python
import logging
from urllib import parse
import boto3
from botocore.exceptions import ClientError

logger = logging.getLogger(__name__)
logger.setLevel("INFO")

s3 = boto3.client("s3")


def lambda_handler(event, context):
    """
    Removes a delete marker from the specified versioned object.

    :param event: The S3 batch event that contains the ID of the delete marker
                  to remove.
    :param context: Context about the event.
    :return: A result structure that Amazon S3 uses to interpret the result of the
             operation. When the result code is TemporaryFailure, S3 retries the
             operation.
    """
    # Parse job parameters from Amazon S3 batch operations
    invocation_id = event["invocationId"]
    invocation_schema_version = event["invocationSchemaVersion"]

    results = []

    for task in event["tasks"]:
        result_code = None
        result_string = None
        task_id = task["taskId"]

        try:
            obj_key = parse.unquote_plus(task["s3Key"], encoding="utf-8")
            obj_version_id = task["s3VersionId"]
            bucket_name = task["s3BucketArn"].split(":")[-1]

            logger.info(
                "Got task: remove delete marker %s from object %s.", obj_version_id, obj_key
            )

            try:
                # If this call does not raise an error, the object version is not a delete
                # marker and should not be deleted.
                response = s3.head_object(
                    Bucket=bucket_name, Key=obj_key, VersionId=obj_version_id
                )
                result_code = "PermanentFailure"
                result_string = (
                    f"Object {obj_key}, ID {obj_version_id} is not " f"a delete marker."
                )

                logger.debug(response)
                logger.warning(result_string)
            except ClientError as error:
                delete_marker = error.response["ResponseMetadata"]["HTTPHeaders"].get(
                    "x-amz-delete-marker", "false"
                )
                if delete_marker == "true":
                    logger.info(
                        "Object %s, version %s is a delete marker.", obj_key, obj_version_id
                    )
                    try:
                        s3.delete_object(
                            Bucket=bucket_name, Key=obj_key, VersionId=obj_version_id
                        )
                        result_code = "Succeeded"
                        result_string = (
                            f"Successfully removed delete marker "
                            f"{obj_version_id} from object {obj_key}."
                        )
                        logger.info(result_string)
                    except ClientError as error:
                        # Mark request timeout as a temporary failure so it will be retried.
                        if error.response["Error"]["Code"] == "RequestTimeout":
                            result_code = "TemporaryFailure"
                            result_string = (
                                f"Attempt to remove delete marker from  "
                                f"object {obj_key} timed out."
                            )
                            logger.info(result_string)
                        else:
                            raise
                else:
                    raise ValueError(
                        f"The x-amz-delete-marker header is either not "
                        f"present or is not 'true'."
                    )
        except Exception as error:
            # Mark all other exceptions as permanent failures.
            result_code = "PermanentFailure"
            result_string = str(error)
            logger.exception(error)
        finally:
            results.append(
                {
                    "taskId": task_id,
                    "resultCode": result_code,
                    "resultString": result_string,
                }
            )
    return {
        "invocationSchemaVersion": invocation_schema_version,
        "treatMissingKeysAs": "PermanentFailure",
        "invocationId": invocation_id,
        "results": results,
    }
```

### Creating an S3 Batch Operations job that invokes a Lambda function

When creating an S3 Batch Operations job to invoke a Lambda function, you must provide the following:
- The ARN of your Lambda function (which might include the function alias or a specific version number)
- An IAM role with permission to invoke the function
- The action parameter `LambdaInvoke`

For more information about creating an S3 Batch Operations job, see [Creating an S3 Batch Operations job](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-create-job.html) and [Operations supported by S3 Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-operations.html).

The following example creates an S3 Batch Operations job that invokes a Lambda function by using the AWS CLI. To use this example, replace the {{`user input placeholders`}} with your own information.

Adapted (not in the official docs): line-continuation backslashes are added and `ObjectArn` is the manifest object ARN (see Notes).

```bash
aws s3control create-job \
    --account-id {{account-id}} \
    --operation  '{"LambdaInvoke": { "FunctionArn": "arn:aws:lambda:{{region}}:{{account-id}}:function:{{LambdaFunctionName}}" } }' \
    --manifest '{"Spec":{"Format":"S3BatchOperations_CSV_20180820","Fields":["Bucket","Key"]},"Location":{"ObjectArn":"arn:aws:s3:::{{amzn-s3-demo-manifest-bucket}}/{{manifest-key}}","ETag":"{{ManifestETag}}"}}' \
    --report '{"Bucket":"arn:aws:s3:::{{amzn-s3-demo-bucket}}","Format":"Report_CSV_20180820","Enabled":true,"Prefix":"{{ReportPrefix}}","ReportScope":"AllTasks"}' \
    --priority {{2}} \
    --role-arn arn:aws:iam::{{account-id}}:role/{{BatchOperationsRole}} \
    --region {{region}} \
    --description "{{Lambda Function}}"
```

### Providing task-level information in Lambda manifests

When you use AWS Lambda functions with S3 Batch Operations, you might want additional data to accompany each task or key that's operated on. For example, you might want to have both a source object key and a new object key provided. Your Lambda function could then copy the source key to a new S3 bucket under a new name. By default, Batch Operations lets you specify only the destination bucket and a list of source keys in the input manifest to your job. The following examples describe how you can include additional data in your manifest so that you can run more complex Lambda functions.

To specify per-key parameters in your S3 Batch Operations manifest to use in your Lambda function's code, use the following URL-encoded JSON format. The `key` field is passed to your Lambda function as if it were an Amazon S3 object key. But it can be interpreted by the Lambda function to contain other values or multiple keys, as shown in the following examples. 

> [!NOTE]
> The maximum number of characters for the `key` field in the manifest is 1,024.

**Example — Manifest substituting the "Amazon S3 keys" with JSON strings**  
The URL-encoded version must be provided to S3 Batch Operations.  

```python
{{amzn-s3-demo-bucket}},{"origKey": "{{object1key}}", "newKey": "{{newObject1Key}}"}
{{amzn-s3-demo-bucket}},{"origKey": "{{object2key}}", "newKey": "{{newObject2Key}}"}
{{amzn-s3-demo-bucket}},{"origKey": "{{object3key}}", "newKey": "{{newObject3Key}}"}
```

**Example — Manifest URL-encoded**  
This URL-encoded version must be provided to S3 Batch Operations. The non-URL-encoded version does not work.  

```python
{{amzn-s3-demo-bucket}},%7B%22origKey%22%3A%20%22{{object1key}}%22%2C%20%22newKey%22%3A%20%22{{newObject1Key}}%22%7D
{{amzn-s3-demo-bucket}},%7B%22origKey%22%3A%20%22{{object2key}}%22%2C%20%22newKey%22%3A%20%22{{newObject2Key}}%22%7D
{{amzn-s3-demo-bucket}},%7B%22origKey%22%3A%20%22{{object3key}}%22%2C%20%22newKey%22%3A%20%22{{newObject3Key}}%22%7D
```

**Example — Lambda function with manifest format writing results to the job report**  
This URL-encoded manifest example contains pipe-delimited object keys for the following Lambda function to parse.  

```python
{{amzn-s3-demo-bucket}},{{object1key}}%7Clower
{{amzn-s3-demo-bucket}},{{object2key}}%7Cupper
{{amzn-s3-demo-bucket}},{{object3key}}%7Creverse
{{amzn-s3-demo-bucket}},{{object4key}}%7Cdelete
```
This Lambda function shows how to parse a pipe-delimited task that's encoded into the S3 Batch Operations manifest. The task indicates which revision operation is applied to the specified object.  

Adapted (not in the official docs): the handler loops over every task in `event["tasks"]` and returns one result per `taskId`.

```python
import logging
from urllib import parse
import boto3
from botocore.exceptions import ClientError

logger = logging.getLogger(__name__)
logger.setLevel("INFO")

s3 = boto3.resource("s3")


def lambda_handler(event, context):
    """
    Applies the specified revision to the specified object.

    :param event: The Amazon S3 batch event that contains the ID of the object to
                  revise and the revision type to apply.
    :param context: Context about the event.
    :return: A result structure that Amazon S3 uses to interpret the result of the
             operation.
    """
    # Parse job parameters from Amazon S3 batch operations
    invocation_id = event["invocationId"]
    invocation_schema_version = event["invocationSchemaVersion"]

    results = []

    for task in event["tasks"]:
        result_code = None
        result_string = None
        task_id = task["taskId"]
        obj_key = task.get("s3Key")
        revision = None

        try:
            # The revision type is packed with the object key as a pipe-delimited string.
            obj_key, revision = parse.unquote_plus(task["s3Key"], encoding="utf-8").split("|")
            bucket_name = task["s3BucketArn"].split(":")[-1]

            logger.info("Got task: apply revision %s to %s.", revision, obj_key)

            stanza_obj = s3.Bucket(bucket_name).Object(obj_key)
            stanza = stanza_obj.get()["Body"].read().decode("utf-8")
            if revision == "lower":
                stanza = stanza.lower()
            elif revision == "upper":
                stanza = stanza.upper()
            elif revision == "reverse":
                stanza = stanza[::-1]
            elif revision == "delete":
                pass
            else:
                raise TypeError(f"Can't handle revision type '{revision}'.")

            if revision == "delete":
                stanza_obj.delete()
                result_string = f"Deleted stanza {stanza_obj.key}."
            else:
                stanza_obj.put(Body=bytes(stanza, "utf-8"))
                result_string = (
                    f"Applied revision type '{revision}' to " f"stanza {stanza_obj.key}."
                )

            logger.info(result_string)
            result_code = "Succeeded"
        except ClientError as error:
            if error.response["Error"]["Code"] == "NoSuchKey":
                result_code = "Succeeded"
                result_string = (
                    f"Stanza {obj_key} not found, assuming it was deleted "
                    f"in an earlier revision."
                )
                logger.info(result_string)
            else:
                result_code = "PermanentFailure"
                result_string = (
                    f"Got exception when applying revision type '{revision}' "
                    f"to {obj_key}: {error}."
                )
                logger.exception(result_string)
        except Exception as error:
            # Parsing errors (ValueError, KeyError), unknown revisions (TypeError) and
            # decode errors must fail only this task, not the whole invocation.
            result_code = "PermanentFailure"
            result_string = f"Got exception for task {task_id}: {error}."
            logger.exception(result_string)
        finally:
            results.append(
                {
                    "taskId": task_id,
                    "resultCode": result_code,
                    "resultString": result_string,
                }
            )
    return {
        "invocationSchemaVersion": invocation_schema_version,
        "treatMissingKeysAs": "PermanentFailure",
        "invocationId": invocation_id,
        "results": results,
    }
```

### S3 Batch Operations tutorial

The following tutorial presents complete end-to-end procedures for some Batch Operations tasks with Lambda. In this tutorial, you learn how to set up Batch Operations to invoke a Lambda function for batch-transcoding of videos stored in an S3 source bucket. The Lambda function calls AWS Elemental MediaConvert to transcode the videos. 
- [Tutorial: Batch-transcoding videos with S3 Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tutorial-s3-batchops-lambda-mediaconvert-video.html)

## Notes

- Adapted from the official docs: in the revision handler, key parsing moved inside the per-task `try` and a broad `except Exception` records a `PermanentFailure` for that task only, so one bad task never drops the other tasks' results or triggers a retry of the whole invocation.
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-invoke-lambda.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-invoke-lambda.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the source says "`LambdaInvokeFunction`"; the JobOperation data type in the S3 Control API reference (https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_JobOperation.html, retrieved 2026-12-06) names the member `LambdaInvoke`, as the CLI example on this page does.
- Adapted from the official docs: The CLI example lacked line-continuation backslashes, so they were added to every line except the last. In it, `JobManifestLocation.ObjectArn` must be the manifest object ARN including its key (`arn:aws:s3:::<bucket>/<key>`), not the bucket ARN. In the example request, `s3BucketArn` is an S3 bucket ARN, which has no Region or account ID (`arn:aws:s3:::amzn-s3-demo-bucket1`); the Python examples take the bucket name from the last `:`-separated field. In the example response, the quote after `Mary Major` in `resultString` is escaped so the JSON is valid.
- Adapted (not in the official docs): the two Python handlers iterate over every entry of `event["tasks"]` and return one result per `taskId`, instead of processing only `event["tasks"][0]`; with `treatMissingKeysAs` set to `PermanentFailure`, any task left without a result would otherwise fail.
- The example Lambda IAM policy uses `"Resource": "*"` with `s3:GetObject`, `s3:GetObjectVersion`, `s3:PutObject`, and `lambda:InvokeFunction`. It is intentionally broad as an example; narrow `Resource` to the specific bucket and function ARNs before real use.
- The example Python function calls `delete_object` with a `VersionId`, which permanently removes that object version (here, a delete marker) from the bucket. Run it only against a bucket and manifest that you have checked.
- This page covers only AWS Lambda invoked by S3 Batch Operations; for other serverless runtimes see the cloudflare-workers, vercel, and gcp-run skills.

## Related

- [Performing object operations in bulk with Batch Operations](./batch-ops.md)
- [Granting permissions for Batch Operations](./batch-ops-iam-role-policies.md)
- [Creating an S3 Batch Operations job](./batch-ops-create-job.md)
- [working-with-objects](./README.md)
