---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-functions-chapter.html
---

# AWS Lambda Event Functions (formerly Lambda functions)

## Signature / Usage

> [!TIP]
> Join Serverless experts for free hands-on workshops to learn how to build Serverless applications with best practices. [Sign up for free serverless workshops](https://aws-experience.com/amer/smb/events/series/Get-Hands-On-With-Serverless?trk=188abe3e-9f94-4e84-aefb-398d944ad567%26sc_channel%3del) on the AWS Experience website.

AWS Lambda Event Functions, formerly called Lambda functions, run your code in response to events from sources such as Amazon Simple Storage Service (Amazon S3), Amazon Simple Queue Service (Amazon SQS), and EventBridge, without the need to manage servers. A function receives an event, runs your handler, and returns a response. Functions scale up and down automatically with pay-per-use pricing. To get started, see [Create your first function](https://docs.aws.amazon.com/lambda/latest/dg/getting-started.html). For information about [best practices](https://docs.aws.amazon.com/lambda/latest/dg/best-practices.html), [programming languages](https://docs.aws.amazon.com/lambda/latest/dg/lambda-programming-languages.html), [tenant isolation](https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation.html), and [tools for development and deployment](https://docs.aws.amazon.com/lambda/latest/dg/tools-to-develop-deploy-manage.html), see the related topics below.

> [!NOTE]
> **Event Functions** is the name for the original Lambda function type, and the Lambda console labels it **Event function**. The underlying resource is unchanged: the API operations (such as `CreateFunction` and `Invoke`), the AWS SDKs, the AWS CLI, and the `AWS::Lambda::Function` resource type still use *function*, so you don't need to change any code or configuration.

For pricing information, see [AWS Lambda Pricing](https://aws.amazon.com/lambda/pricing/).

### When to use Event Functions

You can use Event Functions for:
- **File processing**: Process files automatically when uploaded to Amazon Simple Storage Service. See [file processing examples](https://docs.aws.amazon.com/lambda/latest/dg/example-apps.html#examples-apps-file) for details.
- **Long-running workflows**: Build stateful, multi-step workflows that can run for up to one year. See [durable Lambda functions](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html) for details.
- **Database operations and integration examples**: Respond to database changes and automate data workflows. See [database examples](https://docs.aws.amazon.com/lambda/latest/dg/example-apps.html#examples-apps-database) for details.
- **Scheduled and periodic tasks**: Run automated operations on a regular schedule using EventBridge. See [scheduled task examples](https://docs.aws.amazon.com/lambda/latest/dg/example-apps.html#examples-apps-scheduled) for details.
- **Stream processing**: Process real-time data streams for analytics and monitoring. See [Kinesis Data Streams](https://docs.aws.amazon.com/lambda/latest/dg/with-kinesis.html) for details.
- **Web applications**: Handle web and API requests through Amazon API Gateway, Application Load Balancer, or [Lambda function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html). By default, each execution environment handles one request at a time. On Lambda Managed Instances, an execution environment handles multiple requests concurrently.
- **Mobile backends**: Create secure API backends for mobile and web applications.
- **IoT backends**: Handle web, mobile, IoT, and third-party API requests. See [IoT](https://docs.aws.amazon.com/lambda/latest/dg/services-iot.html) for details.

To serve HTTP traffic directly from a standard web server, use Lambda Web Functions. For more information, see [AWS Lambda Web Functions](https://docs.aws.amazon.com/lambda/latest/dg/web-functions.html).

### Event Functions and durable functions

[Lambda functions](https://docs.aws.amazon.com/lambda/latest/dg/lambda-functions-chapter.html) run for up to 30 minutes per invocation and are ideal for event-driven tasks like processing API requests, handling file uploads, or responding to database changes. On Lambda Managed Instances, functions can run for up to 90 minutes for asynchronous and event source mapping (ESM) invocations. [Durable functions](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html) extend this model for workloads that need to run longer and survive interruptions. They automatically checkpoint their progress so they resume reliably after failures, and they can run for up to one year when invoked asynchronously. Use durable functions when you need multi-step workflows, human-in-the-loop approvals, or coordination across services over extended periods.

### How Lambda works

When using Lambda, you are responsible only for your code. Lambda runs your code on a high-availability compute infrastructure and manages all the computing resources, including server and operating system maintenance, capacity provisioning, automatic scaling, and logging.

Because Lambda is a serverless, event-driven compute service, it uses a different programming approach than traditional web applications. The following model illustrates how Lambda works:

1. You write and organize your code in [Lambda functions](https://docs.aws.amazon.com/lambda/latest/dg/concepts-basics.html#gettingstarted-concepts-function), which are the basic building blocks you use to create a Lambda application.

1. You control security and access through [Lambda permissions](https://docs.aws.amazon.com/lambda/latest/dg/lambda-permissions.html), using [execution roles](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html) to manage what AWS services your functions can interact with and what resource policies can interact with your code.

1. Event sources and AWS services [trigger](https://docs.aws.amazon.com/lambda/latest/dg/concepts-event-driven-architectures.html) your Lambda functions, passing event data in JSON format, which your functions process (this includes event source mappings).

1. [Lambda runs your code](https://docs.aws.amazon.com/lambda/latest/dg/concepts-how-lambda-runs-code.html) with language-specific runtimes (like Node.js and Python) in execution environments that package your runtime, layers, and extensions.

> [!TIP]
> To learn how to build **serverless solutions**, check out the [Serverless Developer Guide](https://docs.aws.amazon.com/serverless/latest/devguide/).

### Key features

**Configure, control, and deploy secure applications:**
- [Environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html) modify application behavior without new code deployments.
- [Versions](https://docs.aws.amazon.com/lambda/latest/dg/configuration-versions.html) safely test new features while maintaining stable production environments.
- [Layers](https://docs.aws.amazon.com/lambda/latest/dg/chapter-layers.html) optimize code reuse and maintenance by sharing common components across multiple functions.
- [Code signing](https://docs.aws.amazon.com/lambda/latest/dg/configuration-codesigning.html) enforce security compliance by ensuring only approved code reaches production systems.

**Scale and perform reliably:**
- [Concurrency and scaling controls](https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html) precisely manage application responsiveness and resource utilization during traffic spikes.
- [SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html) significantly reduce cold start times. Lambda SnapStart can provide as low as sub-second startup performance, typically with no changes to your Event Function code.
- [Response streaming](https://docs.aws.amazon.com/lambda/latest/dg/configuration-response-streaming.html) optimize function performance by delivering large payloads incrementally for real-time processing.
- [Container images](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html) package functions with complex dependencies using container workflows.

**Connect and integrate seamlessly:**
- [VPC networks](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html) secure sensitive resources and internal services.
- [File systems](https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem.html) integration that shares persistent data and manage stateful operations across function invocations.
- [Function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html) create public-facing APIs and endpoints without additional services.
- [Extensions](https://docs.aws.amazon.com/lambda/latest/dg/lambda-extensions.html) augment functions with monitoring, security, and operational tools.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/getting-started.html

```python
import json
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)

def lambda_handler(event, context):
    
    # Get the length and width parameters from the event object. The 
    # runtime converts the event object to a Python dictionary
    length = event['length']
    width = event['width']
    
    area = calculate_area(length, width)
    print(f"The area is {area}")
        
    logger.info(f"CloudWatch logs group: {context.log_group_name}")
    
    # return the calculated area as a JSON string
    data = {"area": area}
    return json.dumps(data)
    
def calculate_area(length, width):
    return length*width
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-functions-chapter.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-functions-chapter.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/getting-started.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page introduces Lambda Event Functions, and the borrowed Python handler is the first Event Function created in the Lambda getting-started tutorial.
- Distance: this page describes AWS Lambda only; for other serverless platforms see `cloudflare-workers`, `vercel` (Functions) and `gcp-run` (Cloud Run functions).
- Omitted: the `Related information` section (links to other pages).

## Related

- [overview](./README.md)
- [welcome](./welcome.md)
- [lambda-security](./lambda-security.md)
- [concepts-basics](../core-concepts/concepts-basics.md)
- [getting-started](../core-concepts/getting-started.md)
- [example-apps](../core-concepts/example-apps.md)
