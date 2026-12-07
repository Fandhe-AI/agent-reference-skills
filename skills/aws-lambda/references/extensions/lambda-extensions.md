---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-extensions.html
---

# Augment Lambda Event Functions using Lambda extensions

## Signature / Usage

You can use Lambda extensions to augment your Lambda Event Functions. For example, use Lambda extensions to integrate Event Functions with your preferred monitoring, observability, security, and governance tools. You can choose from a broad set of tools that [AWS Lambda Partners](https://aws.amazon.com/lambda/partners/) provides, or you can [create your own Lambda extensions](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-extensions-api.html).

Lambda supports external and internal extensions. An external extension runs as an independent process in the execution environment and continues to run after the Event Function invocation is fully processed. Because extensions run as separate processes, you can write them in a different language than the Event Function. All [Lambda Event Function runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html) support extensions.

An internal extension runs as part of the runtime process. Your Event Function accesses internal extensions by using wrapper scripts or in-process mechanisms such as `JAVA_TOOL_OPTIONS`. For more information, see [Modifying the runtime environment](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-modify.html).

You can add extensions to an Event Function using the Lambda console, the AWS Command Line Interface (AWS CLI), or infrastructure as code (IaC) services and tools such as CloudFormation, AWS Serverless Application Model (AWS SAM), and Terraform.

You are charged for the execution time that the extension consumes (in 1 ms increments). There is no cost to install your own extensions. For more pricing information for extensions, see [AWS Lambda Pricing](https://aws.amazon.com/lambda/pricing/). For pricing information for partner extensions, see those partners' websites. See [AWS Lambda extensions partners](https://docs.aws.amazon.com/lambda/latest/dg/extensions-api-partners.html) for a list of official partner extensions.

### Execution environment

Lambda invokes your Event Function in an [execution environment](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html), which provides a secure and isolated runtime environment. The execution environment manages the resources required to run your Event Function and provides lifecycle support for the Event Function's runtime and extensions.

The lifecycle of the execution environment includes the following phases:
- `Init`: In this phase, Lambda creates or unfreezes an execution environment with the configured resources, downloads the code for the function and all layers, initializes any extensions, initializes the runtime, and then runs the function’s initialization code (the code outside the main handler). The `Init` phase happens either during the first invocation, or in advance of function invocations if you have enabled [provisioned concurrency](https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html).

  The `Init` phase is split into three sub-phases: `Extension init`, `Runtime init`, and `Function init`. These sub-phases ensure that all extensions and the runtime complete their setup tasks before the function code runs.

  When [SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html) is activated, the `Init` phase happens when you publish a function version. Lambda saves a snapshot of the memory and disk state of the initialized execution environment, persists the encrypted snapshot, and caches it for low-latency access. If you have a before-checkpoint [runtime hook](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-runtime-hooks.html), then the code runs at the end of `Init` phase.
- `Restore` (SnapStart only): When you first invoke a [SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html) function and as the function scales up, Lambda resumes new execution environments from the persisted snapshot instead of initializing the function from scratch. If you have an after-restore [runtime hook](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-runtime-hooks.html), the code runs at the end of the `Restore` phase. You are charged for the duration of after-restore runtime hooks. The runtime must load and after-restore runtime hooks must complete within the timeout limit (10 seconds). Otherwise, you'll get a SnapStartTimeoutException. When the `Restore` phase completes, Lambda invokes the function handler (the [Invoke phase](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html#runtimes-lifecycle-invoke)).
- `Invoke`: In this phase, Lambda invokes the function handler. After the function runs to completion, Lambda prepares to handle another function invocation.
- `Shutdown`: This phase is triggered if the Lambda function does not receive any invocations for a period of time. In the `Shutdown` phase, Lambda shuts down the runtime, alerts the extensions to let them stop cleanly, and then removes the environment. Lambda sends a `Shutdown` event to each extension, which tells the extension that the environment is about to be shut down.

During the `Init` phase, Lambda extracts layers containing extensions into the `/opt` directory in the execution environment. Lambda looks for extensions in the `/opt/extensions/` directory, interprets each file as an executable bootstrap for launching the extension, and starts all extensions in parallel.

### Impact on performance and resources

The size of your Event Function's extensions counts towards the deployment package size limit. For a .zip file archive, the total unzipped size of the Event Function and all extensions cannot exceed the unzipped deployment package size limit of 250 MB.

Extensions can impact the performance of your Event Function because they share Event Function resources such as CPU, memory, and storage. For example, if an extension performs compute-intensive operations, you might see your Event Function's execution duration increase.

Each extension must complete its initialization before Lambda invokes the Event Function. Therefore, an extension that consumes significant initialization time can increase the latency of the Event Function invocation.

To measure the extra time that the extension takes after the Event Function execution, you can use the `PostRuntimeExtensionsDuration` [function metric](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics.html). To measure the increase in memory used, you can use the `MaxMemoryUsed` metric. To understand the impact of a specific extension, you can run different versions of your Event Functions side by side.

> [!NOTE]
> `MaxMemoryUsed` metric is one of the [Metrics collected by Lambda Insights](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Lambda-Insights-metrics.html) and not a Lambda native metric.

### Permissions

Extensions have access to the same resources as Event Functions. Because extensions are executed within the same environment as the Event Function, permissions are shared between the Event Function and the extension.

For a .zip file archive, you can create an CloudFormation template to simplify the task of attaching the same extension configuration—including AWS Identity and Access Management (IAM) permissions—to multiple Event Functions.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/extensions-configuration.html

Adapted (not in the official docs): `ADD` does not unpack a `.zip` file, and the shell-form `CMD` is not a handler for the Lambda base image. The extension is copied as already extracted files, and the handler is passed as a JSON array with the code placed in `${LAMBDA_TASK_ROOT}`.

```dockerfile
FROM public.ecr.aws/lambda/python:3.11

# Copy and install the app into the task root
COPY app.py requirements.txt ${LAMBDA_TASK_ROOT}/
RUN pip install -r ${LAMBDA_TASK_ROOT}/requirements.txt

# Copy an already extracted extension (unzip my-extension.zip beforehand) into /opt/extensions
COPY extensions/ /opt/extensions/
RUN chmod -R +x /opt/extensions

# Handler as module.function in JSON array form
CMD ["app.handler"]
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-extensions.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-extensions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/extensions-configuration.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page describes extensions and how Lambda loads them from the `/opt/extensions` directory, and the borrowed Dockerfile adds an extension to that directory in a container image.
- Adapted from the official docs: the official example uses `ADD my-extension.zip /opt/extensions` (Docker `ADD` copies a local `.zip` file without extracting it) and the shell-form `CMD python ./my-function.py` (the Lambda Python base image expects a handler such as `module.function`). The example here copies extracted extension files and uses `CMD ["app.handler"]`.

## Related

- [extensions](./README.md)
- [layers-sam](./layers-sam.md)
- [extensions-configuration](./extensions-configuration.md)
