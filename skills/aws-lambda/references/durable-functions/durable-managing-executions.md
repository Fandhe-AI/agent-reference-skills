---
source: https://docs.aws.amazon.com/lambda/latest/dg/durable-managing-executions.html
---

# Managing durable executions

## Signature / Usage

After a durable execution starts, you can change what happens to it without changing your function code. Each of the following operations acts on one execution, identified by its execution ARN. New invocations of your function and other executions aren't affected.
- **Stop** – End an execution permanently. Stopping an execution doesn't undo work that completed steps already did. For more information, see [Stopping an execution](https://docs.aws.amazon.com/lambda/latest/dg/durable-managing-executions.html#durable-managing-executions-stop).
- **Pause and resume** – Temporarily prevent an execution from continuing, then continue it later from its last checkpoint. For more information, see [Pausing and resuming durable executions](https://docs.aws.amazon.com/lambda/latest/dg/durable-pause-resume.html).
- **Delete** – Permanently remove a finished execution and its data. For more information, see [Deleting durable executions](https://docs.aws.amazon.com/lambda/latest/dg/durable-delete.html).

To act on many executions of a durable function with one request, start a durable execution job. For example, to stop running or paused executions in bulk, use [StopDurableExecutionsByFunction](https://docs.aws.amazon.com/lambda/latest/api/API_StopDurableExecutionsByFunction.html). For more information, see [Durable execution jobs](https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs.html).

To find the executions to act on, use [ListDurableExecutionsByFunction](https://docs.aws.amazon.com/lambda/latest/api/API_ListDurableExecutionsByFunction.html). You can filter the list by status and by start time.

### Stopping an execution

To end a running or paused execution permanently, call [StopDurableExecution](https://docs.aws.amazon.com/lambda/latest/api/API_StopDurableExecution.html). The execution status changes to `STOPPED`, and Lambda doesn't invoke your function for that execution again. You can't resume a stopped execution.

```bash
aws lambda stop-durable-execution \
  --durable-execution-arn {{arn:aws:lambda:us-east-1:123456789012:function:myDurableFunction:my-function-version/durable-execution/my-execution-name/my-execution-id}}
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/durable-managing-executions.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/durable-managing-executions.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-17)
- Adapted (not in the official docs): in-page links of the form `(#fragment)` were changed to `(<this page URL>#fragment)` so that the fragments stay valid in this page layout.
- Caution: `stop-durable-execution` ends an execution permanently and cannot be resumed (as the page states); it does not undo work that completed steps already did. Check the execution ARN before running it.

## Related

- [README](./README.md)
- [Durable execution jobs](./durable-execution-jobs.md)
