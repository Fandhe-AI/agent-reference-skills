---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/test-and-debug-durable-functions.html
---

# Testing and debugging durable functions

## Signature / Usage

Testing and debugging durable functions locally works similarly to regular Lambda functions, with automatic support for checkpointing and replay. This guide covers common testing scenarios and troubleshooting techniques.

### Local testing workflow

When testing durable functions locally, the workflow differs from regular Lambda functions:

**Durable function testing workflow**

1. Build your application:

   ```
   $ sam build
   ```

1. Invoke your durable function:

   ```
   $ sam local invoke MyDurableFunction --durable-execution-name test
   ```

1. Check execution history if needed:

   ```
   $ sam local execution history <execution-id>
   ```

### Common testing scenarios

#### Testing checkpointing behavior

To test that your function properly checkpoints state:

Adapted (not in the official docs): the handler has the `@durable_execution` decorator, the wait time is a `Duration`, and both are imported.

```python
from aws_durable_execution_sdk_python import DurableContext, durable_execution
from aws_durable_execution_sdk_python.config import Duration

# Example Python durable function
@durable_execution
def handler(event, context: DurableContext):
    # This will create a checkpoint
    context.wait(Duration.from_seconds(10))  # Wait 10 seconds

    # Function resumes here after wait
    return {"message": "Function resumed after wait"}
```

When you invoke this function locally, the wait period is handled automatically.

#### Testing callback scenarios

For functions that wait for external callbacks:

1. Start your durable function that waits for a callback

1. In another terminal, resolve the callback:

   ```
   $ sam local callback succeed <callback-id>
   ```

1. Observe the function resume execution

### Troubleshooting

#### Durable function not executing properly

**Problem:** The function doesn't behave as a durable function.

**Solutions:**
- Verify that `DurableConfig` is set in your SAM template
- Ensure your function code uses durable function SDK methods (e.g., `context.wait()`)
- Check that you're using a supported runtime (Node.js (JavaScript/TypeScript), Python, Java, C# (.NET), or a container image)

#### Cannot retrieve execution history

**Problem:** The `local execution history` command returns no results.

**Solutions:**
- Verify the execution ID is correct
- Check that the function has been invoked at least once

#### Callback commands not working

**Problem:** Callback commands don't resolve pending operations.

**Solutions:**
- Verify the callback ID is correct
- Ensure the function is actually waiting for a callback
- Verify you're using the correct callback command syntax

### Debugging tips
- **Use execution history** - Review execution history to understand the flow of your durable function
- **Test incrementally** - Start with simple wait operations before adding complex logic
- **Use verbose logging** - Enable detailed logging to trace execution flow

### Learn more

For more information about testing and debugging, see:
- [Introduction to testing with sam local invoke](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-local-invoke.html) - Local invoke documentation
- [sam local execution history](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-execution-history.html) - Execution history

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/test-and-debug-durable-functions.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/test-and-debug-durable-functions.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; links are written as absolute URLs of the official pages; trailing spaces in the code are removed; the wording is unchanged except for the correction below.
- The source writes `execution-id` and `callback-id` in the `sam local` commands in double curly braces; they are written as `<...>`.
- Adapted from the official docs: the source example has no decorator and passes the number `10` to `context.wait()`; https://docs.aws.amazon.com/lambda/latest/dg/durable-getting-started.html (retrieved 2026-12-24) decorates the Python handler with `@durable_execution`, which provides the `DurableContext`, and calls `context.wait(Duration.from_seconds(10))`.
- Corrected from the official docs: the source says "Check that you're using a supported runtime (TypeScript, JavaScript, Python)"; https://docs.aws.amazon.com/lambda/latest/dg/durable-supported-runtimes.html (retrieved 2026-12-24) shows "Durable functions are available for selected managed runtimes and OCI container images for additional runtime version flexibility. You can create durable functions for Node.js, Python, Java, and C# (.NET) using managed runtimes".

## Related

- [README](./README.md)
- [Testing and debugging functions that use customer-managed runtimes](./test-and-debug-customer-managed-runtimes.md)
- [Generate sample event payloads with AWS SAM](./serverless-sam-cli-using-generate-event.md)
