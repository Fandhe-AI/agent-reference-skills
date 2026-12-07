---
source: https://docs.aws.amazon.com/lambda/latest/dg/snapstart-troubleshooting.html
---

# Troubleshooting SnapStart errors for Lambda Event Functions

## Signature / Usage

This page addresses common issues that occur when using Lambda SnapStart, including snapshot creation errors, timeout errors, and internal service errors.

### SnapStartNotReadyException

**Error:** An error occurred (SnapStartNotReadyException) when calling the Invoke20150331 operation: Lambda is initializing your Event Function. It will be ready to invoke once your function state becomes ACTIVE.

#### Common causes

This error occurs when you try to invoke a function version that is in the `Inactive` [state](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-activate.html#snapstart-function-states). Your function version becomes `Inactive` when it hasn't been invoked for 14 days or when Lambda periodically recycles the execution environment

#### Resolution

Wait until the function version reaches the `Active` state, and then invoke it again.

### SnapStartTimeoutException

**Issue:** You receive a `SnapStartTimeoutException` when you try to invoke a SnapStart function version.

#### Common cause

During the [Restore](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html#runtimes-lifecycle-restore) phase, Lambda restores the Java runtime and runs any after-restore [runtime hooks](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-runtime-hooks.html). If an after-restore runtime hook runs for longer than 10 seconds, the `Restore` phase times out and you get an error when you try to invoke the function. Network connection and credentials issues can also cause `Restore` phase timeouts.

#### Resolution

Check the function's CloudWatch logs for timeout errors that happened during the [Restore](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html#runtimes-lifecycle-restore) phase. Make sure that all after-restore hooks complete in less than 10 seconds.

**Example CloudWatch log**  

```
{ "cause": "Lambda couldn't restore the snapshot within the timeout limit. (Service: Lambda, Status Code: 408, Request ID: 11a222c3-410f-427c-ab22-931d6bcbf4f2)", "error": "Lambda.SnapStartTimeoutException"}
```

### 500 Internal Service Error

**Error:** Lambda was unable to create a new snapshot because you have reached your concurrent snapshot creation limit.

#### Common cause

A 500 error is an internal error within the Lambda service itself, rather than an issue with your function or code. These errors are often intermittent.

#### Resolution

Try to publish the function version again.

### 401 Unauthorized

**Error:** Bad session token or header key

#### Common cause

This error occurs when you use the [AWS Systems Manager Parameter Store and AWS Secrets Manager extension](https://docs.aws.amazon.com/lambda/latest/dg/with-secrets-manager.html) with Lambda SnapStart. When your function uses SnapStart, it obtains credentials from a container endpoint, and Lambda doesn't set the `AWS_SESSION_TOKEN` environment variable. If your function sets the `X-Aws-Parameters-Secrets-Token` header from that environment variable, the header is empty and the extension rejects the request.

#### Resolution

To fix this error, use the AWS SDK credential provider chain to retrieve the session token instead of reading the `AWS_SESSION_TOKEN` environment variable directly. Set the `X-Aws-Parameters-Secrets-Token` header to the token returned by the provider chain. The credential provider chain returns the correct session token in all initialization modes, including SnapStart. For example code, see [Use Secrets Manager secrets in Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/with-secrets-manager.html).

### UnknownHostException (Java)

**Error:** Unable to execute HTTP request: Certificate for `abc.us-east-1.amazonaws.com` doesn't match any of the subject alternative names.

#### Common cause

Lambda Event Functions already cache DNS responses. If you use another DNS cache with SnapStart, then you might experience connection timeouts when the function resumes from a snapshot.

#### Resolution

To prevent `UnknownHostException` failures in the Java 11 runtime, we recommend setting `networkaddress.cache.negative.ttl` to 0. In Java 17 and later runtimes, this step isn't necessary. You can set this property for a Lambda Event Function with the `AWS_LAMBDA_JAVA_NETWORKADDRESS_CACHE_NEGATIVE_TTL=0` environment variable.

### Snapshot creation failures

**Error:** AWS Lambda could not invoke your SnapStart function. If this error persists, check your function's CloudWatch logs for initialization errors.

#### Resolution

Review your function's Amazon CloudWatch logs for before-checkpoint [runtime hook](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-runtime-hooks.html) timeouts. You can also try publishing a new function version, which can sometimes resolve the issue.

### Snapshot creation latency

**Issue:** When you publish a new function version, the function stays in the `Pending` [state](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-activate.html#snapstart-function-states) for a long time.

#### Common cause

When Lambda creates a snapshot, your initialization code can run for up to 15 minutes. The time limit is 130 seconds or the [configured function timeout](https://docs.aws.amazon.com/lambda/latest/dg/configuration-timeout.html) (maximum 900 seconds, even if the function timeout is longer), whichever is higher.

If your function is [attached to a VPC](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html#configuration-vpc-attaching), Lambda might also need to create network interfaces before the function becomes `Active`. If you try to invoke the function version while the function is `Pending`, you might get a 409 `ResourceConflictException`. If the function is invoked using an Amazon API Gateway endpoint, you might get a 500 error in API Gateway.

#### Resolution

Wait at least 15 minutes for the function version to initialize before invoking it.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/snapstart-troubleshooting.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/snapstart-troubleshooting.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)

## Related

- [README](./README.md)
- [Monitoring for Lambda SnapStart](./snapstart-monitoring.md)
- [Maximize Lambda SnapStart performance](./snapstart-best-practices.md)
