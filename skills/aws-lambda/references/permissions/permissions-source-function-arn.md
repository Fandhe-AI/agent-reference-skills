---
source: https://docs.aws.amazon.com/lambda/latest/dg/permissions-source-function-arn.html
---

# Using source function ARN to control function access behavior

## Signature / Usage

It's common for your Lambda Event Function code to make API requests to other AWS services. To make these requests, Lambda generates an ephemeral set of credentials by assuming your function's execution role. These credentials are available as environment variables during your function's invocation. When working with AWS SDKs, you don't need to provide credentials for the SDK directly in code. By default, the credential provider chain sequentially checks each place where you can set credentials and selects the first one available—usually the environment variables (`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, and `AWS_SESSION_TOKEN`).

Lambda injects the source function ARN into the credentials context if the request is an AWS API request that comes from within your execution environment. Lambda also injects the source function ARN for the following AWS API requests that Lambda makes on your behalf outside of your execution environment:

| Service | Action | Reason |
| --- | --- | --- |
| CloudWatch Logs | CreateLogGroup, CreateLogStream, PutLogEvents | To store logs into a CloudWatch Logs log group |
| X-Ray | PutTraceSegments | To send trace data to X-Ray |
| Amazon EFS | ClientMount | To connect your function to an Amazon Elastic File System (Amazon EFS) file system |

Other AWS API calls that Lambda makes outside of your execution environment on your behalf using the same execution role don't contain the source function ARN. Examples of such API calls outside the execution environment include:
- Calls to AWS Key Management Service (AWS KMS) to automatically encrypt and decrypt your environment variables.
- Calls to Amazon Elastic Compute Cloud (Amazon EC2) to create elastic network interfaces (ENIs) for a VPC-enabled function.
- Calls to AWS services, such as Amazon Simple Queue Service (Amazon SQS), to read from an event source that's set up as an [event source mapping](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html).

With the source function ARN in the credentials context, you can verify whether a call to your resource came from a specific Lambda function's code. To verify this, use the `lambda:SourceFunctionArn` condition key in an IAM identity-based policy or [service control policy (SCP)](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html).

> [!NOTE]
> You cannot use the `lambda:SourceFunctionArn` condition key in resource-based policies.

With this condition key in your identity-based policies or SCPs, you can implement security controls for the API actions that your function code makes to other AWS services. This has a few key security applications, such as helping you identify the source of a credential leak.

> [!NOTE]
> The `lambda:SourceFunctionArn` condition key is different from the `lambda:FunctionArn` and `aws:SourceArn` condition keys. The `lambda:FunctionArn` condition key applies only to [event source mappings](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html) and helps define which functions your event source can invoke. The `aws:SourceArn` condition key applies only to policies where your Lambda function is the target resource, and helps define which other AWS services and resources can invoke that function. The `lambda:SourceFunctionArn` condition key can apply to any identity-based policy or SCP to define the specific Lambda functions that have permissions to make specific AWS API calls to other resources.

To use `lambda:SourceFunctionArn` in your policy, include it as a condition with any of the [ARN condition operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_ARN). The value of the key must be a valid ARN.

For example, suppose your Lambda function code makes an `s3:PutObject` call that targets a specific Amazon S3 bucket. You might want to allow only one specific Lambda function to have `s3:PutObject` access that bucket. In this case, your function's execution role should have a policy attached that looks like this:

**Example policy granting a specific Event Function access to an Amazon S3 resource**

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "ExampleSourceFunctionArn",
            "Effect": "Allow",
            "Action": "s3:PutObject",
            "Resource": "arn:aws:s3:::lambda_bucket/*",
            "Condition": {
                "ArnEquals": {
                    "lambda:SourceFunctionArn": "arn:aws:lambda:us-east-1:123456789012:function:source_lambda"
                }
            }
        }
    ]
}
```

This policy allows only `s3:PutObject` access if the source is the Lambda function with ARN `arn:aws:lambda:us-east-1:123456789012:function:source_lambda`. This policy doesn't allow `s3:PutObject` access to any other calling identity. This is true even if a different function or entity makes an `s3:PutObject` call with the same execution role.

> [!NOTE]
> The `lambda:SourceFunctionARN` condition key doesn't support Lambda function versions or function aliases. If you use the ARN for a particular function version or alias, your function won't have permission to take the action you specify. Be sure to use the unqualified ARN for your function without a version or alias suffix.

You can also use `lambda:SourceFunctionArn` in SCPs. For example, suppose you want to restrict access to your bucket to either a single Lambda function's code or to calls from a specific Amazon Virtual Private Cloud (VPC). The following SCP illustrates this.

Adapted (not in the official docs): the official example uses two separate Deny statements, which deny the request if either condition holds (an AND of the allowances). The example below uses a single Deny statement with both conditions, so access is denied only when the request is outside the VPC and does not come from the function (an OR of the allowances).

**Example policy denying access to Amazon S3 under specific conditions**

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Action": [
                "s3:*"
            ],
            "Resource": "arn:aws:s3:::lambda_bucket/*",
            "Effect": "Deny",
            "Condition": {
                "StringNotEqualsIfExists": {
                    "aws:SourceVpc": [
                        "vpc-12345678"
                    ]
                },
                "ArnNotEqualsIfExists": {
                    "lambda:SourceFunctionArn": "arn:aws:lambda:us-east-1:123456789012:function:source_lambda"
                }
            }
        }
    ]
}
```

This policy denies all S3 actions unless they come from a specific Lambda function with ARN `arn:aws:lambda:*:123456789012:function:source_lambda`, or unless they come from the specified VPC. The `StringNotEqualsIfExists` and `ArnNotEqualsIfExists` operators evaluate to true when the condition key is missing from the request, so a missing key does not by itself exempt the request. If both `aws:SourceVpc` and `lambda:SourceFunctionArn` are missing, both conditions are true and the Deny applies.

## Notes

- Adapted from the official docs: the two independent Deny statements of the SCP example are merged into one Deny statement with both conditions. Independent Deny statements are evaluated separately, and the `IfExists` operators evaluate to true when the key is missing, so the official form denies requests that satisfy only one of the two allowances.
- Source: https://docs.aws.amazon.com/lambda/latest/dg/permissions-source-function-arn.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/permissions-source-function-arn.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)

## Related

- [permissions](./README.md)
- [lambda-intro-execution-role](./lambda-intro-execution-role.md)
- [permissions-executionrole-update](./permissions-executionrole-update.md)
- [permissions-managed-policies](./permissions-managed-policies.md)
- [permissions-user-function](./permissions-user-function.md)
- [permissions-user-layer](./permissions-user-layer.md)
- [access-control-resource-based](./access-control-resource-based.md)
- [permissions-function-services](./permissions-function-services.md)
- [permissions-function-organization](./permissions-function-organization.md)
- [permissions-function-cross-account](./permissions-function-cross-account.md)
- [permissions-layer-cross-account](./permissions-layer-cross-account.md)
- [attribute-based-access-control](./attribute-based-access-control.md)
- [attribute-based-access-control-example](./attribute-based-access-control-example.md)
- [lambda-api-permissions-ref](./lambda-api-permissions-ref.md)
