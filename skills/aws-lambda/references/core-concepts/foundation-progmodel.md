---
source: https://docs.aws.amazon.com/lambda/latest/dg/foundation-progmodel.html
---

# Understanding the Lambda programming model

## Signature / Usage

Lambda Event Functions run for up to 30 minutes per invocation. Asynchronous and event source mapping (ESM) invocations on Lambda Managed Instances can run for up to 90 minutes. Durable Functions can run for up to one year. While both share core concepts, Durable Functions add capabilities for long-running, stateful workflows.

Lambda provides a programming model that is common to all of the runtimes. The programming model defines the interface between your code and the Lambda system. You tell Lambda the entry point to your function by defining a *handler* in the function configuration. The runtime passes in objects to the handler that contain the invocation *event* and the *context*, such as the function name and request ID.

**For Durable Functions, the handler also receives a DurableContext object that provides:**
- Checkpointing capabilities through step()
- Wait state management through wait() and waitForCallback()
- Automatic state persistence between invocations

When the handler finishes processing the first event, the runtime sends it another. For Durable Functions, the handler can pause execution between steps, and Lambda automatically saves and restores state when the function resumes. The function's class stays in memory, so clients and variables that are declared outside of the handler method in *initialization code* can be reused. To save processing time on subsequent events, create reusable resources like AWS SDK clients during initialization. Once initialized, each instance of your function can process thousands of requests.

Your function also has access to local storage in the `/tmp` directory, a transient cache that can be used for multiple invocations. For more information, see [Execution environment](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html).

When [AWS X-Ray tracing](https://docs.aws.amazon.com/lambda/latest/dg/services-xray.html) is enabled, the runtime records separate subsegments for initialization and execution.

The runtime captures logging output from your function and sends it to Amazon CloudWatch Logs. In addition to logging your function's output, the runtime also logs entries when function invocation starts and ends. This includes a report log with the request ID, billed duration, initialization duration, and other details. If your function throws an error, the runtime returns that error to the invoker.

> [!NOTE]
> Logging is subject to [CloudWatch Logs quotas](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/cloudwatch_limits_cwl.html). Log data can be lost due to throttling or, in some cases, when an instance of your function is stopped.

**Key differences for Durable Functions:**
- State is automatically persisted between steps
- Functions can pause execution without consuming resources
- Steps are automatically retried on failure
- Progress is tracked through checkpoints

Lambda scales your function by running additional instances of it as demand increases, and by stopping instances as demand decreases. This model leads to variations in application architecture, such as:
- Unless noted otherwise, incoming requests might be processed out of order or concurrently.
- Do not rely on instances of your function being long lived, instead store your application's state elsewhere.
- Use local storage and class-level objects to increase performance, but keep to a minimum the size of your deployment package and the amount of data that you transfer onto the execution environment.

For a hands-on introduction to the programming model in your preferred programming language, see the following chapters.
- [Building Lambda Event Functions with Node.js](https://docs.aws.amazon.com/lambda/latest/dg/lambda-nodejs.html)
- [Building Lambda Event Functions with Python](https://docs.aws.amazon.com/lambda/latest/dg/lambda-python.html)
- [Building Lambda Event Functions with Ruby](https://docs.aws.amazon.com/lambda/latest/dg/lambda-ruby.html)
- [Building Lambda Event Functions with Java](https://docs.aws.amazon.com/lambda/latest/dg/lambda-java.html)
- [Building Lambda Event Functions with Go](https://docs.aws.amazon.com/lambda/latest/dg/lambda-golang.html)
- [Building Lambda Event Functions with C\#](https://docs.aws.amazon.com/lambda/latest/dg/lambda-csharp.html)
- [Building Lambda Event Functions with PowerShell](https://docs.aws.amazon.com/lambda/latest/dg/lambda-powershell.html)

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/concepts-basics.html

```
{
  "Location": "SEA",
  "WeatherData":{
    "TemperaturesF":{
      "MinTempF": 22,
      "MaxTempF": 78
    },
    "PressuresHPa":{
      "MinPressureHPa": 1015,
      "MaxPressureHPa": 1027
    }
  }
}
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/foundation-progmodel.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/foundation-progmodel.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/concepts-basics.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page explains the Lambda programming model, and the borrowed JSON document is an example event that Lambda passes to a function handler.

## Related

- [core-concepts](./README.md)
- [concepts-how-lambda-runs-code](./concepts-how-lambda-runs-code.md)
- [lambda-runtime-environment](./lambda-runtime-environment.md)
