---
source: https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs-stop.html
---

# Stopping executions in bulk

## Signature / Usage

To stop many durable executions of a function at once, call [StopDurableExecutionsByFunction](https://docs.aws.amazon.com/lambda/latest/api/API_StopDurableExecutionsByFunction.html). You specify which executions to stop by status, function version, and start time, and Lambda starts a [durable execution job](https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs.html) that stops the matching executions. By default, the job stops only executions that started before you started the job.

For example, you might stop executions in bulk when:
- A bug or an incident leaves many executions in a bad state, and you want to end all of them.
- You deployed a fix in a new version, and you want to stop the executions that are still running on the old version.
- You want to clean up paused executions that you no longer need.

Each execution that the job stops ends the same way as an execution that you stop with [StopDurableExecution](https://docs.aws.amazon.com/lambda/latest/api/API_StopDurableExecution.html). Its status changes to `STOPPED`, and you can't resume it. Stopping an execution doesn't undo work that completed steps already did. For more information, see [Stopping an execution](https://docs.aws.amazon.com/lambda/latest/dg/durable-managing-executions.html#durable-managing-executions-stop).

A job can leave some matching executions open:
- The job doesn't stop an execution while it's `PAUSING`.
- The job finds executions the same way as [ListDurableExecutionsByFunction](https://docs.aws.amazon.com/lambda/latest/api/API_ListDurableExecutionsByFunction.html), which is eventually consistent, so it can miss an execution that started before the job but isn't in the list yet.

To check for executions that are still open after the job ends, call [ListDurableExecutionsByFunction](https://docs.aws.amazon.com/lambda/latest/api/API_ListDurableExecutionsByFunction.html). To stop them, start another job with the same version and statuses, and pass the first job's `StartedBefore` value as `--started-before`.

### Start a stop job

To start a stop job, the principal needs `lambda:StopDurableExecutionsByFunction` on the function and `lambda:StopDurableExecution` on the function's durable executions. For details and an example policy, see [Permissions for stopping executions in bulk](https://docs.aws.amazon.com/lambda/latest/dg/durable-security.html#durable-bulk-stop-permissions).

Call [StopDurableExecutionsByFunction](https://docs.aws.amazon.com/lambda/latest/api/API_StopDurableExecutionsByFunction.html) with the function name and the statuses of the executions to stop. In the following example, replace the function name, version, and reason with your own values:

```bash
aws lambda stop-durable-executions-by-function \
  --function-name {{arn:aws:lambda:us-east-1:123456789012:function:myDurableFunction}} \
  --qualifier {{3}} \
  --execution-statuses RUNNING PAUSED \
  --stop-reason "{{Order service outage}}"
```

If your policy grants only a version ARN, include the version in the function name instead of using `--qualifier`.

To stop the executions of every version, leave out `--qualifier` and use the function name without a version.

The response includes the job ID:

```json
{
    "JobId": "0k3m9x2q7vh1z5r8c4EXAMPLE",
    "JobStatus": "IN_PROGRESS",
    "JobType": "StopDurableExecutionsByFunction",
    "StartTimestamp": "2026-07-14T08:30:00Z"
}
```

The job first counts the executions that match your filters, and then stops them. A stop job can run for up to 12 hours. It ends when it has processed every matching execution, when it fails, or when you cancel it. If it's still running after 12 hours, its status changes to `TIMED_OUT`.

A stop job stops executions at a rate that Lambda manages, and it doesn't use your quota for [StopDurableExecution](https://docs.aws.amazon.com/lambda/latest/api/API_StopDurableExecution.html) requests. While a job runs, you can still call [StopDurableExecution](https://docs.aws.amazon.com/lambda/latest/api/API_StopDurableExecution.html) to stop individual executions yourself.

#### Preview a stop job with a dry run

To see how many executions a job would stop before you stop them, add `--dry-run`. The job counts the matching executions and completes without stopping any of them:

```bash
aws lambda stop-durable-executions-by-function \
  --function-name {{arn:aws:lambda:us-east-1:123456789012:function:myDurableFunction}} \
  --execution-statuses RUNNING \
  --dry-run
```

### Stop job progress

To get a stop job's progress, call [GetDurableExecutionJob](https://docs.aws.amazon.com/lambda/latest/api/API_GetDurableExecutionJob.html). For a stop job, the response includes `StopDurableExecutionsByFunctionDetails`. For more information, see [Tracking jobs](https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs.html#durable-execution-jobs-track).

```json
{
    "JobId": "0k3m9x2q7vh1z5r8c4EXAMPLE",
    "JobStatus": "COMPLETED",
    "JobType": "StopDurableExecutionsByFunction",
    "StartTimestamp": "2026-07-14T08:30:00Z",
    "EndTimestamp": "2026-07-14T08:35:22Z",
    "StopDurableExecutionsByFunctionDetails": {
        "Qualifier": "3",
        "ExecutionStatuses": ["RUNNING", "PAUSED"],
        "StartedBefore": "2026-07-14T08:30:00Z",
        "DryRun": false,
        "ApproximateExecutionsToStopCount": 4800,
        "StoppedExecutionCount": 4795,
        "StopReason": "Order service outage"
    }
}
```

`ApproximateExecutionsToStopCount` is the number of executions that matched your filters when the job counted them. It can increase while the job has `IN_PROGRESS` status. `StoppedExecutionCount` is the number of executions that the job processed, including executions that had already ended when the job reached them.

Both counts are approximate because executions can change status while the job runs.

### Troubleshooting stop jobs

**Find out why a job failed**

If a stop job has `FAILED` or `TIMED_OUT` status, call [GetDurableExecutionJob](https://docs.aws.amazon.com/lambda/latest/api/API_GetDurableExecutionJob.html) and check `FailureReason`. To stop the remaining executions after you fix the cause, start a new job with the same version and statuses, and pass the first job's `StartedBefore` value as `--started-before`. If you leave out `--started-before`, the new job can also stop executions that started after the first job.

A common reason for a failed job is that the principal that started it isn't allowed `lambda:StopDurableExecution`. The job fails at the first denied request, and `FailureReason` shows the error for that request:

```json
{
    "JobStatus": "FAILED",
    "FailureReason": "Failed to stop execution arn:aws:lambda:us-east-1:123456789012:function:myDurableFunction:3/durable-execution/my-execution-name/my-execution-id: User: arn:aws:sts::123456789012:assumed-role/my-role/my-session is not authorized to perform: lambda:StopDurableExecution on resource: arn:aws:lambda:us-east-1:123456789012:function:myDurableFunction:3/durable-execution/my-execution-name/my-execution-id because no identity-based policy allows the lambda:StopDurableExecution action",
    ...
}
```

To fix it, allow `lambda:StopDurableExecution` on the function's durable executions, and make sure that no policy denies it. For more information, see [Permissions for stopping executions in bulk](https://docs.aws.amazon.com/lambda/latest/dg/durable-security.html#durable-bulk-stop-permissions).

**Find out which job stopped an execution and why**

Call [GetDurableExecution](https://docs.aws.amazon.com/lambda/latest/api/API_GetDurableExecution.html) for the stopped execution. If a job stopped it, the execution's error has the type `StoppedByDurableExecutionJob` and the message `Stopped by Job: {{job-id}}`:

```bash
aws lambda get-durable-execution \
  --durable-execution-arn {{arn:aws:lambda:us-east-1:123456789012:function:myDurableFunction:3/durable-execution/my-execution-name/my-execution-id}}
```

```json
{
    "Status": "STOPPED",
    "Error": {
        "ErrorType": "StoppedByDurableExecutionJob",
        "ErrorMessage": "Stopped by Job: 0k3m9x2q7vh1z5r8c4EXAMPLE"
    },
    ...
}
```

Then call [GetDurableExecutionJob](https://docs.aws.amazon.com/lambda/latest/api/API_GetDurableExecutionJob.html) with the function name and that job ID. The response shows the job's filters, its progress, and the `StopReason` that was provided when the job started. The reason isn't copied to the executions.

```bash
aws lambda get-durable-execution-job \
  --function-name {{arn:aws:lambda:us-east-1:123456789012:function:myDurableFunction}} \
  --job-id {{0k3m9x2q7vh1z5r8c4EXAMPLE}}
```

### Stop job limits

The following limits apply to stop jobs, in addition to the rules in [Job limits](https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs.html#durable-execution-jobs-limits). You can't increase them.
- **Active stop jobs** – 5 per account in each AWS Region, including dry runs. If you already have 5 active stop jobs, [StopDurableExecutionsByFunction](https://docs.aws.amazon.com/lambda/latest/api/API_StopDurableExecutionsByFunction.html) returns a `TooManyRequestsException`.
- **Maximum duration** – 12 hours. A stop job that's still running after 12 hours ends with `TIMED_OUT` status.

### Stop job events in CloudTrail

When you start a stop job, CloudTrail logs a `StopDurableExecutionsByFunction` management event. Its `responseElements` include the job ID. The job then creates a `StopDurableExecution` data event for each execution that it stops. To link a data event to the job and to the request that started it, use the `jobId` and `parentRequestId` fields in `additionalEventData`. For more information, see [Logging jobs with CloudTrail](https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs.html#durable-execution-jobs-cloudtrail).

The following example shows the event for a [StopDurableExecutionsByFunction](https://docs.aws.amazon.com/lambda/latest/api/API_StopDurableExecutionsByFunction.html) request:

```json
{
  "eventVersion": "1.11",
  "userIdentity": {
    "type": "AssumedRole",
    "principalId": "A1B2C3D4E5F6G7EXAMPLE:my-session",
    "arn": "arn:aws:sts::111122223333:assumed-role/MyOperatorRole/my-session",
    "accountId": "111122223333",
    "sessionContext": {
      "sessionIssuer": {
        "type": "Role",
        "principalId": "A1B2C3D4E5F6G7EXAMPLE",
        "arn": "arn:aws:iam::111122223333:role/MyOperatorRole",
        "accountId": "111122223333",
        "userName": "MyOperatorRole"
      }
    }
  },
  "eventTime": "2026-07-14T08:30:00Z",
  "eventSource": "lambda.amazonaws.com",
  "eventName": "StopDurableExecutionsByFunction",
  "awsRegion": "{{us-east-1}}",
  "sourceIPAddress": "192.0.2.1",
  "requestParameters": {
    "functionName": "arn:aws:lambda:{{us-east-1}}:111122223333:function:myDurableFunction",
    "executionStatuses": [
      "RUNNING"
    ],
    "stopReason": "Order service outage"
  },
  "responseElements": {
    "jobId": "3n8w1c6r9k2v5x0m7qEXAMPLE",
    "jobStatus": "IN_PROGRESS",
    "jobType": "StopDurableExecutionsByFunction",
    "startTimestamp": 1784017800.123
  },
  "additionalEventData": {
    "functionVersion": "arn:aws:lambda:{{us-east-1}}:111122223333:function:myDurableFunction"
  },
  "requestID": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
  "eventID": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
  "readOnly": false,
  "resources": [
    {
      "accountId": "111122223333",
      "type": "AWS::Lambda::Function",
      "ARN": "arn:aws:lambda:{{us-east-1}}:111122223333:function:myDurableFunction"
    }
  ],
  "eventType": "AwsApiCall",
  "managementEvent": true,
  "recipientAccountId": "111122223333",
  "eventCategory": "Management"
}
```

The following example shows a `StopDurableExecution` event for a stop that the job in the previous example made:

```json
{
  "eventVersion": "1.11",
  "userIdentity": {
    "type": "AssumedRole",
    "principalId": "A1B2C3D4E5F6G7EXAMPLE:my-session",
    "arn": "arn:aws:sts::111122223333:assumed-role/MyOperatorRole/my-session",
    "accountId": "111122223333",
    "sessionContext": {
      "sessionIssuer": {
        "type": "Role",
        "principalId": "A1B2C3D4E5F6G7EXAMPLE",
        "arn": "arn:aws:iam::111122223333:role/MyOperatorRole",
        "accountId": "111122223333",
        "userName": "MyOperatorRole"
      }
    },
    "invokedBy": "lambda.amazonaws.com"
  },
  "eventTime": "2026-07-14T08:30:01Z",
  "eventSource": "lambda.amazonaws.com",
  "eventName": "StopDurableExecution",
  "awsRegion": "{{us-east-1}}",
  "sourceIPAddress": "lambda.amazonaws.com",
  "userAgent": "lambda.amazonaws.com",
  "requestParameters": {
    "error": "HIDDEN_DUE_TO_SECURITY_REASONS",
    "durableExecutionArn": "arn:aws:lambda:{{us-east-1}}:111122223333:function:myDurableFunction:$LATEST/durable-execution/my-execution-name/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
  },
  "responseElements": {
    "stopTimestamp": 1784017801.456
  },
  "additionalEventData": {
    "jobId": "3n8w1c6r9k2v5x0m7qEXAMPLE",
    "parentRequestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "functionVersion": "arn:aws:lambda:{{us-east-1}}:111122223333:function:myDurableFunction:$LATEST"
  },
  "requestID": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
  "eventID": "a1b2c3d4-5678-90ab-cdef-EXAMPLE55555",
  "readOnly": false,
  "resources": [
    {
      "accountId": "111122223333",
      "type": "AWS::Lambda::Function",
      "ARN": "arn:aws:lambda:{{us-east-1}}:111122223333:function:myDurableFunction"
    }
  ],
  "eventType": "AwsApiCall",
  "managementEvent": false,
  "recipientAccountId": "111122223333",
  "eventCategory": "Data"
}
```

Data events are logged only if you configure a trail to log Lambda data events. For more information, see [CloudTrail logging](https://docs.aws.amazon.com/lambda/latest/dg/durable-security.html#durable-cloudtrail-logging).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs-stop.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs-stop.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-17)
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.

## Related

- [README](./README.md)
- [durable-execution-jobs](./durable-execution-jobs.md)
- [durable-managing-executions](./durable-managing-executions.md)
- [durable-security](./durable-security.md)
