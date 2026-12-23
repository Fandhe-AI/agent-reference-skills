---
source: https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs.html
---

# Durable execution jobs

## Signature / Usage

A *durable execution job* (job) acts on many executions of a durable function with one request. You describe the executions with filters, such as status and function version, and Lambda finds and processes them in the background, so you don't need to know their execution ARNs. A job doesn't prevent new executions from starting.

Each job has a job ID and a job type. The job type is the name of the operation that started the job. Lambda supports the following job types:
- `StopDurableExecutionsByFunction` – Stops running or paused executions. For more information, see [Stopping executions in bulk](https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs-stop.html).

Each job type has its own operation to start a job, but you track and cancel jobs of every type the same way. To track jobs, use [ListDurableExecutionJobs](https://docs.aws.amazon.com/lambda/latest/api/API_ListDurableExecutionJobs.html) or [GetDurableExecutionJob](https://docs.aws.amazon.com/lambda/latest/api/API_GetDurableExecutionJob.html). To cancel a job, use [CancelDurableExecutionJob](https://docs.aws.amazon.com/lambda/latest/api/API_CancelDurableExecutionJob.html).

### Tracking jobs

To check the status and progress of a job, call [GetDurableExecutionJob](https://docs.aws.amazon.com/lambda/latest/api/API_GetDurableExecutionJob.html) with the function name and the job ID:

```bash
aws lambda get-durable-execution-job \
  --function-name {{arn:aws:lambda:us-east-1:123456789012:function:myDurableFunction}} \
  --job-id {{0k3m9x2q7vh1z5r8c4EXAMPLE}}
```

Use the function name or ARN without a version to get any job for the function. If you include a version, Lambda returns the job only if it was started for that version.

The response includes the job ID, type, status, start and end time, and `FailureReason` if the job failed or timed out. It also includes a details object for the job type, such as `StopDurableExecutionsByFunctionDetails`, with the job's filters and progress.

A job's final status doesn't undo its work. For example, executions that a stop job already stopped stay stopped, even if the job is cancelled, fails, or times out.

To find the jobs for a function, call [ListDurableExecutionJobs](https://docs.aws.amazon.com/lambda/latest/api/API_ListDurableExecutionJobs.html). The list starts with the most recent job. You can filter it by version, job status, job type, and whether the job is a dry run:

```bash
aws lambda list-durable-execution-jobs \
  --function-name {{arn:aws:lambda:us-east-1:123456789012:function:myDurableFunction}} \
  --qualifier {{3}} \
  --job-statuses IN_PROGRESS CANCELLING
```

If your policy grants only a version ARN, include the version in the function name instead of using `--qualifier`.

Lambda keeps each job for at least 90 days after it ends. If you delete the function, its jobs are no longer available.

### Cancelling a job

To stop a job that's in progress, call [CancelDurableExecutionJob](https://docs.aws.amazon.com/lambda/latest/api/API_CancelDurableExecutionJob.html):

```bash
aws lambda cancel-durable-execution-job \
  --function-name {{arn:aws:lambda:us-east-1:123456789012:function:myDurableFunction}} \
  --job-id {{0k3m9x2q7vh1z5r8c4EXAMPLE}}
```

The job status changes to `CANCELLING`, and then to `CANCELLED`. If the job completes, fails, or times out before it handles the cancellation, it ends with that status instead. Executions that the job already stopped stay stopped.

### Job limits

The following limits apply to active jobs, which are jobs that are `IN_PROGRESS` or `CANCELLING`, including dry runs. The values depend on the job type.
- **One active job for each function version** – A job that you start with the unqualified function name covers all versions and blocks every other job of the same type for that function. A job for a version blocks jobs for that version and jobs for all versions. Jobs for different versions can run at the same time.
- **Active jobs per account** – Each account can have a limited number of active jobs of each type in each AWS Region, across all of its functions.
- **Maximum duration** – A job that doesn't finish within the maximum duration for its type ends with `TIMED_OUT` status.

If a new job conflicts with an active job for the same function version, or would exceed your account's limit on active jobs, Lambda rejects the request. Cancel an active job or wait for one to end, and try again. For the limits of each job type, see the page for the job type, such as [Stop job limits](https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs-stop.html#durable-execution-jobs-stop-limits), and [Durable functions](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html#durable-functions-quotas) in [Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html).

### Logging jobs with CloudTrail

**Events for job operations**

AWS CloudTrail logs job operations as management events. These include the operation that starts each job type, such as [StopDurableExecutionsByFunction](https://docs.aws.amazon.com/lambda/latest/api/API_StopDurableExecutionsByFunction.html), plus [ListDurableExecutionJobs](https://docs.aws.amazon.com/lambda/latest/api/API_ListDurableExecutionJobs.html), [GetDurableExecutionJob](https://docs.aws.amazon.com/lambda/latest/api/API_GetDurableExecutionJob.html), and [CancelDurableExecutionJob](https://docs.aws.amazon.com/lambda/latest/api/API_CancelDurableExecutionJob.html).

The following example shows the event for a [CancelDurableExecutionJob](https://docs.aws.amazon.com/lambda/latest/api/API_CancelDurableExecutionJob.html) request:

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
  "eventTime": "2026-07-14T08:31:00Z",
  "eventSource": "lambda.amazonaws.com",
  "eventName": "CancelDurableExecutionJob",
  "awsRegion": "{{us-east-1}}",
  "sourceIPAddress": "192.0.2.1",
  "requestParameters": {
    "jobId": "3n8w1c6r9k2v5x0m7qEXAMPLE",
    "functionName": "arn:aws:lambda:{{us-east-1}}:111122223333:function:myDurableFunction"
  },
  "responseElements": {
    "jobId": "3n8w1c6r9k2v5x0m7qEXAMPLE",
    "jobStatus": "CANCELLING",
    "jobType": "StopDurableExecutionsByFunction"
  },
  "additionalEventData": {
    "functionVersion": "arn:aws:lambda:{{us-east-1}}:111122223333:function:myDurableFunction"
  },
  "requestID": "a1b2c3d4-5678-90ab-cdef-EXAMPLE66666",
  "eventID": "a1b2c3d4-5678-90ab-cdef-EXAMPLE77777",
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

**Find the job that made a request**

CloudTrail also logs the requests that a job makes for each execution. For example, a `StopDurableExecutionsByFunction` job creates a `StopDurableExecution` data event for each execution that it stops. Lambda makes these requests as the principal that started the job, and `userIdentity` includes `invokedBy` to show that Lambda made the request.

To find the job that made a request, check the event's `additionalEventData`:
- `jobId` – The ID of the job. Use it with [GetDurableExecutionJob](https://docs.aws.amazon.com/lambda/latest/api/API_GetDurableExecutionJob.html).
- `parentRequestId` – The `requestID` of the event for the request that started the job.

For example events for a stop job, see [Stop job events in CloudTrail](https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs-stop.html#durable-execution-jobs-stop-cloudtrail). Data events are logged only if you configure a trail to log Lambda data events. For more information, see [CloudTrail logging](https://docs.aws.amazon.com/lambda/latest/dg/durable-security.html#durable-cloudtrail-logging).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-17)
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.

## Related

- [README](./README.md)
- [durable-execution-jobs-stop](./durable-execution-jobs-stop.md)
- [durable-managing-executions](./durable-managing-executions.md)
- [durable-security](./durable-security.md)
