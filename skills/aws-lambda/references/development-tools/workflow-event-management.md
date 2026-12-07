---
source: https://docs.aws.amazon.com/lambda/latest/dg/workflow-event-management.html
---

# Managing Lambda workflows and events

## Signature / Usage

When building serverless applications with Lambda, you often need ways to orchestrate function execution and handle events. AWS provides several approaches for coordinating Lambda Event Functions:
- [Lambda durable functions](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html) for code-first workflow orchestration within Lambda
- AWS Step Functions for visual workflow orchestration across multiple services
- Amazon EventBridge for event-driven architectures and Amazon EventBridge Scheduler for time-based scheduling

You can also integrate these approaches together. For example, you might use EventBridge to trigger durable functions or Step Functions workflows when specific events occur, use EventBridge Scheduler to start them at a set time or on a cron or rate schedule, or configure workflows to publish events to EventBridge at defined execution points. The following topics in this section provide more information on how you can use these orchestration options.

### Code-first orchestration with durable functions

Lambda durable functions provide a code-first approach to workflow orchestration, allowing you to build stateful, long-running workflows directly within your Lambda functions. Unlike external orchestration services, durable functions keep your workflow logic in code, making it easier to version, test, and maintain alongside your business logic.

Durable functions are ideal when you need:
- **Use standard programming languages:** Define workflows using familiar programming languages like JavaScript and Python
- **Long-running processes:** Execute workflows that can run for up to one year, far beyond the 30-minute invocation limit
- **Simplified development:** Keep workflow logic and business logic in the same codebase for easier maintenance and testing
- **Cost-effective waiting:** Pause execution during wait states without consuming compute resources
- **Built-in state management:** Automatic checkpointing and state persistence without external storage configuration

For help choosing between durable functions and Step Functions, see [Durable functions or Step Functions](https://docs.aws.amazon.com/lambda/latest/dg/durable-step-functions.html).

For more information on durable functions, see [Lambda durable functions](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html).

### Orchestrating workflows with Step Functions

AWS Step Functions is a workflow orchestration service that helps you coordinate multiple Lambda functions and other AWS services into structured workflows. These workflows can maintain state, handle errors with sophisticated retry mechanisms, and process data at scale.

Step Functions offers two types of workflows to meet different orchestration needs:

**Standard workflows**
Ideal for long-running, auditable workflows that require exactly-once execution semantics. Standard workflows can run for up to one year, provide detailed execution history, and support visual debugging. They are suitable for processes like order fulfillment, data processing pipelines, or multi-step analytics jobs.

**Express workflows**
Designed for high-event-rate, short-duration workloads with at-least-once execution semantics. Express workflows can run for up to five minutes and are ideal for high-volume event processing, streaming data transformations, or IoT data ingestion scenarios. They offer higher throughput and potentially lower cost compared to Standard workflows.

> [!NOTE]
> For more information on Step Functions workflow types, see [Choosing workflow type in Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/choosing-workflow-type.html).

Within these workflows, Step Functions provides two types of Map states for parallel processing:

**Inline Map**
Processes items from a JSON array within the execution history of the parent workflow. Inline Map supports up to 40 concurrent iterations and is suitable for smaller datasets or when you need to keep all processing within a single execution. For more information, see [Using Map state in Inline mode](https://docs.aws.amazon.com/step-functions/latest/dg/amazon-states-language-map-state.html).

**Distributed Map**
Enables processing of large-scale parallel workloads by iterating over datasets that exceed 256 KiB or require more than 40 concurrent iterations. With support for up to 10,000 parallel child workflow executions, Distributed Map excels at processing semi-structured data stored in Amazon S3, such as JSON or CSV files, making it ideal for batch processing and ETL operations. For more information, see [Using Map state in Distributed mode](https://docs.aws.amazon.com/step-functions/latest/dg/state-map-distributed.html).

By combining these workflow types and Map states, Step Functions provides a flexible and powerful toolset for orchestrating complex serverless applications, from small-scale operations to large-scale data processing pipelines.

To get started with using Lambda with Step Functions, see [Orchestrating Lambda functions with Step Functions](https://docs.aws.amazon.com/lambda/latest/dg/with-step-functions.html).

### Managing events with EventBridge and EventBridge Scheduler

Amazon EventBridge is an event bus service that helps you build event-driven architectures. It routes events between AWS services, integrated applications, and software as a service (SaaS) applications. EventBridge Scheduler is a serverless scheduler. With EventBridge Scheduler, you can create, run, and manage tasks from one central service, invoke Lambda functions on a schedule using cron and rate expressions, or configure one-time invocations.

Amazon EventBridge and EventBridge Scheduler help you build event-driven architectures with Lambda. EventBridge routes events between AWS services, integrated applications, and SaaS applications, while EventBridge Scheduler provides specific scheduling capabilities for invoking Lambda functions on a recurring or one-time basis.

These services provide several key capabilities for working with Lambda functions:
- Create rules that match and route events to Lambda functions using EventBridge
- Set up recurring function invocations using cron and rate expressions with EventBridge Scheduler
- Configure one-time function invocations at specific dates and times
- Define flexible time windows and retry policies for scheduled invocations

For more information, see [Invoke a Lambda Event Function on a schedule](https://docs.aws.amazon.com/lambda/latest/dg/with-eventbridge-scheduler.html).

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/durable-basic-concepts.html

```typescript
import {
  DurableContext,
  withDurableExecution,
} from "@aws/durable-execution-sdk-js";

export const handler = withDurableExecution(
  async (event: any, context: DurableContext) => {
    const result = await context.step(async () => {
      return "step completed";
    });
    return result;
  },
);
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/workflow-event-management.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/workflow-event-management.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Corrected from the official docs: the source describes EventBridge Scheduler as a destination for events; EventBridge Scheduler starts targets at a time or on a cron or rate schedule, while events are routed and published through EventBridge. The sentences in the overview are reworded accordingly.
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/durable-basic-concepts.html (retrieved 2026-12-02): an example of a Lambda durable function, the code-first orchestration option this page describes.

## Related

- [development-tools](./README.md)
- [tools-to-develop-deploy-manage](./tools-to-develop-deploy-manage.md)
- [foundation-iac-local-development](./foundation-iac-local-development.md)
- [deploying-github-actions](./deploying-github-actions.md)
- [foundation-iac-getting-started](./foundation-iac-getting-started.md)
- [lambda-cdk-tutorial](./lambda-cdk-tutorial.md)
- [powertools-for-lambda](./powertools-for-lambda.md)
- [testing-guide](./testing-guide.md)
