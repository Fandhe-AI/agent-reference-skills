---
source: https://docs.aws.amazon.com/lambda/latest/dg/durable-getting-started-cli.html
---

# Deploy and invoke Lambda durable functions with the AWS CLI

## Signature / Usage

Use the AWS CLI to create and deploy Lambda durable functions with imperative commands. This approach gives you direct control over each step of the deployment process.

### Prerequisites

- Install and configure the AWS CLI. For instructions, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html).
- Create a deployment package with your function code and the durable execution SDK.
- Create an IAM execution role with checkpoint permissions.

### Create the execution role

Create an IAM role with permissions for basic Lambda execution and checkpoint operations.

**To create the execution role**

1. Create a trust policy document that allows Lambda to assume the role. Save this as `trust-policy.json`:

   ```json
   {
     "Version": "2012-10-17",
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

1. Create the role:

   ```bash
   aws iam create-role \
     --role-name {{durable-function-role}} \
     --assume-role-policy-document file://trust-policy.json
   ```

1. Attach the durable execution policy for checkpoint operations and basic execution:

   ```bash
   aws iam attach-role-policy \
     --role-name {{durable-function-role}} \
     --policy-arn arn:aws:iam::aws:policy/service-role/AWSLambdaBasicDurableExecutionRolePolicy
   ```

The `AWSLambdaBasicDurableExecutionRolePolicy` managed policy includes the required permissions for checkpoint operations (`lambda:CheckpointDurableExecution` and `lambda:GetDurableExecutionState`) and basic Lambda execution.

### Create the durable function

Create your durable function with the `--durable-config` parameter.

**To create a durable function**

1. Package your function code with dependencies into a .zip file:

   ```bash
   zip -r function.zip index.mjs node_modules/
   ```
> [!NOTE]
> For Java-based durable functions, you need to compile your function code and dependencies into a single .zip file or Java Archive (JAR) file. For more information, see [Deploy Java Lambda functions with .zip or JAR file archives](https://docs.aws.amazon.com/lambda/latest/dg/java-package.html).

1. Create the function with durable execution enabled:

   ```bash
   aws lambda create-function \
     --function-name {{myDurableFunction}} \
     --runtime nodejs22.x \
     --role {{arn:aws:iam::123456789012:role/durable-function-role}} \
     --handler index.handler \
     --zip-file fileb://function.zip \
     --durable-config '{"ExecutionTimeout": 3600, "RetentionPeriodInDays": 7}'
   ```

> [!NOTE]
> You can only enable durable execution when creating the function. You cannot enable it on existing functions.

### Publish a version

While durable functions can be invoked using the `$LATEST` version qualifier, you must always use a qualified ARN pointing to a stable version to ensure deterministic execution of your code.

```bash
aws lambda publish-version \
  --function-name {{myDurableFunction}} \
  --description "Initial version"
```

The command returns the version ARN. Note the version number (for example, `:1`) at the end of the ARN.

Optionally, create an alias that points to the version:

```bash
aws lambda create-alias \
  --function-name {{myDurableFunction}} \
  --name prod \
  --function-version 1
```

### Invoke the durable function

Invoke your durable function using the qualified ARN (version or alias).

> [!NOTE]
> **Idempotent invocations:** To prevent duplicate executions when retrying failed invocations, you can provide an execution name that ensures at-most-once execution semantics. See [Idempotency](https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-idempotency.html) for details.

**Synchronous invocation**  
For executions that complete within 30 minutes, use synchronous invocation:

```bash
aws lambda invoke \
  --function-name {{myDurableFunction:1}} \
  --payload '{"orderId": "order-12345"}' \
  --cli-binary-format raw-in-base64-out \
  response.json
```

Or using an alias:

```bash
aws lambda invoke \
  --function-name {{myDurableFunction:prod}} \
  --payload '{"orderId": "order-12345"}' \
  --cli-binary-format raw-in-base64-out \
  response.json
```

**Asynchronous invocation**  
For long-running executions, use asynchronous invocation:

```bash
aws lambda invoke \
  --function-name {{myDurableFunction:prod}} \
  --invocation-type Event \
  --payload '{"orderId": "order-12345"}' \
  --cli-binary-format raw-in-base64-out \
  response.json
```

With asynchronous invocation, Lambda returns immediately. The function continues executing in the background.

> [!NOTE]
> You can use `$LATEST` for prototyping and testing in the console. For production workloads, use a published version or alias.

### Manage durable executions

Use the following commands to manage and monitor durable function executions.

**List executions**  
List all executions for a durable function:

```bash
aws lambda list-durable-executions-by-function \
  --function-name {{myDurableFunction}}
```

**Get execution details**  
Get details about a specific execution:

```bash
aws lambda get-durable-execution \
  --durable-execution-arn {{arn:aws:lambda:us-east-1:123456789012:function:myDurableFunction:my-function-version/durable-execution/my-execution-name/my-execution-id}}
```

**Get execution history**  
View the checkpoint history for an execution:

```bash
aws lambda get-durable-execution-history \
  --durable-execution-arn {{arn:aws:lambda:us-east-1:123456789012:function:myDurableFunction:my-function-version/durable-execution/my-execution-name/my-execution-id}}
```

**Stop an execution**  
Stop a running durable execution:

```bash
aws lambda stop-durable-execution \
  --durable-execution-arn {{arn:aws:lambda:us-east-1:123456789012:function:myDurableFunction:my-function-version/durable-execution/my-execution-name/my-execution-id}}
```

**Pause an execution**  
Pause a running durable execution so that Lambda stops invoking your function. In the following example, replace the execution ARN and reason with your own values:

```bash
aws lambda pause-durable-execution \
  --durable-execution-arn {{arn:aws:lambda:us-east-1:123456789012:function:myDurableFunction:my-function-version/durable-execution/my-execution-name/my-execution-id}} \
  --reason "{{Investigating downstream errors}}"
```

This command uses the following options:
- `--durable-execution-arn` – The ARN of the durable execution to pause.
- `--reason` – (Optional) A description of why you're pausing the execution.

**Resume an execution**  
Resume a paused durable execution from its last checkpoint. In the following example, replace the execution ARN with your own value:

```bash
aws lambda resume-durable-execution \
  --durable-execution-arn {{arn:aws:lambda:us-east-1:123456789012:function:myDurableFunction:my-function-version/durable-execution/my-execution-name/my-execution-id}}
```

This command uses the following option:
- `--durable-execution-arn` – The ARN of the paused durable execution to resume.

For more information about pausing and resuming executions, see [Pausing and resuming durable executions](https://docs.aws.amazon.com/lambda/latest/dg/durable-pause-resume.html).

To delete a durable execution that has reached a terminal state, together with its data, run the following command:

```bash
aws lambda delete-durable-execution \
  --durable-execution-arn {{arn:aws:lambda:us-east-1:123456789012:function:myDurableFunction:my-function-version/durable-execution/my-execution-name/my-execution-id}}
```

### Update function code

Update your durable function code and publish a new version:

**To update and publish a new version**

1. Update the function code:

   ```bash
   aws lambda update-function-code \
     --function-name {{myDurableFunction}} \
     --zip-file fileb://function.zip
   ```

1. Wait for the update to complete:

   ```bash
   aws lambda wait function-updated \
     --function-name {{myDurableFunction}}
   ```

1. Publish a new version:

   ```bash
   aws lambda publish-version \
     --function-name {{myDurableFunction}} \
     --description "Updated order processing logic"
   ```

1. Update the alias to point to the new version:

   ```bash
   aws lambda update-alias \
     --function-name {{myDurableFunction}} \
     --name prod \
     --function-version 2
   ```

> [!IMPORTANT]
> Running executions continue using the version they started with. New invocations use the updated alias version.

### View function logs

View your durable function's logs in CloudWatch Logs:

```bash
aws logs tail /aws/lambda/myDurableFunction --follow
```

Filter logs for a specific execution:

```bash
aws logs filter-log-events \
  --log-group-name /aws/lambda/myDurableFunction \
  --filter-pattern "exec-abc123"
```

### Clean up resources

Delete your durable function and associated resources:

```bash
# Delete the function
aws lambda delete-function --function-name {{myDurableFunction}}

# Delete the IAM role policies
aws iam detach-role-policy \
  --role-name {{durable-function-role}} \
  --policy-arn arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole

aws iam detach-role-policy \
  --role-name {{durable-function-role}} \
  --policy-arn arn:aws:iam::aws:policy/service-role/AWSLambdaBasicDurableExecutionRolePolicy

# Delete the role
aws iam delete-role --role-name {{durable-function-role}}
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/durable-getting-started-cli.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/durable-getting-started-cli.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Destructive: `aws lambda delete-durable-execution` permanently removes a finished execution and its data, and `aws lambda delete-function` and `aws iam delete-role` in the clean-up commands remove the function and the role; check the execution ARN, function name and role name before running them. Every command keeps its target flag.
- Caution: the function on this page is created with `--durable-config '{"ExecutionTimeout": 3600, "RetentionPeriodInDays": 7}'`, and the page then shows synchronous invocations of it. https://docs.aws.amazon.com/lambda/latest/dg/durable-configuration.html (retrieved 2026-12-02) states that "To invoke the function synchronously or through a function URL, set the execution timeout to 1,800 seconds (30 minutes) or less."

## Related

- [README](./README.md)
- [Idempotency](./durable-execution-idempotency.md)
