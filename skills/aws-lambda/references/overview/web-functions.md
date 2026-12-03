---
source: https://docs.aws.amazon.com/lambda/latest/dg/web-functions.html
---

# AWS Lambda Web Functions

## Signature / Usage

With AWS Lambda Web Functions, you can run web applications and API backends as serverless HTTP applications. Use standard Node.js HTTP servers or Python web applications with familiar frameworks and application structures.

You deploy your code as a .zip file. Lambda creates an HTTPS endpoint, manages the execution environments, and scales your application with traffic, including to zero when it's idle. To reduce latency for globally distributed users, you can deploy across multiple AWS Regions behind a single endpoint. Lambda uses latency-based routing to send each request to one of those Regions. You pay for requests, active CPU time, memory consumed over the life of each execution environment, and data transfer.

### When to use Web Functions

Use Web Functions for workloads that receive and respond to HTTP traffic directly. Common use cases include:
- **Web applications** – Deploy full-stack or front-end applications that serve HTML, assets, and API routes from a single deployment.
- **REST and GraphQL APIs** – Build API backends that serve high request volumes.
- **Microservices** – Run HTTP services that scale independently with traffic, including to zero when idle.
- **Server-side rendering (SSR)** – Serve pages that are rendered on the server at request time rather than pre-built. A Web Function runs your framework's production server directly. It handles SSR requests, streaming, and API routes without a separate hosting layer. It also scales with traffic. This suits applications that render personalized or frequently changing content on each request.
- **Streaming responses** – Stream output to the client as it is produced, such as responses from a large language model.

For event-driven processing, such as handling queue messages or file uploads, use [Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/lambda-functions-chapter.html#lambda-functions-use-cases) instead.

### How Web Functions work

A Web Function contains revisions and endpoints. A revision is an immutable snapshot of your code and configuration. An endpoint routes HTTP requests to one or two revisions. Lambda runs your server in execution environments that each handle multiple concurrent requests. Lambda scales these execution environments with traffic. For details, see [Core concepts](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-how-it-works.html).

### Key benefits

Web Functions provide the following benefits for web applications and API backends:
- **Standard web development experience** – Deploy standard Node.js HTTP servers or Python web applications. Use familiar web frameworks and your normal application structure.
- **Adaptive scaling** – Each execution environment serves multiple concurrent requests, like a standard web server. As a result, fewer execution environments handle more traffic. Existing execution environments can absorb small traffic increases, so fewer requests wait for a new execution environment to start.
- **Usage-based billing** – You pay for requests, CPU time that your application and runtime actively consume, memory over the life of each execution environment, and data transfer. A request that waits on a database query or an external API call consumes little CPU while it waits. However, memory continues to accrue while the execution environment exists, including idle time between requests.
- **Response streaming** – Stream responses to clients as your application produces them, without additional configuration.
- **Scale to zero** – Lambda removes idle execution environments when there is no traffic and creates new ones when requests arrive. A request might wait while an execution environment initializes. For details about how scaling and throttling work, see [Scaling behavior for Lambda Web Functions](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-scaling.html).
- **Built-in HTTPS endpoint** – Each endpoint provides an HTTPS domain with TLS. You choose IAM authentication or application-managed authentication for each endpoint. For details, see [Lambda Web Function endpoint access control](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-endpoint-access-control.html). To use a custom domain or AWS WAF protection, put an Amazon CloudFront distribution in front of the endpoint.
- **Endpoint-level traffic controls** – Set a request rate limit (requests per second) on each HTTPS endpoint, which Lambda enforces in each Region, and a maximum number of execution environments (`maxEnvironments`), also enforced in each Region. Together, these let you cap the traffic an endpoint accepts. They also let you limit how much load the endpoint passes to downstream dependencies such as databases and external APIs. For more information, see [Scaling behavior for Lambda Web Functions](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-scaling.html).

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/web-functions-create.html

```bash
aws lambda-web deploy \
  --name my-web-app \
  --code ./my-web-app
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/web-functions.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/web-functions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/web-functions-create.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page introduces Lambda Web Functions, and the borrowed command deploys a web function package with the `aws lambda-web deploy` command.
- Distance: this page describes AWS Lambda only; for other serverless platforms see `cloudflare-workers`, `vercel` (Functions) and `gcp-run` (Cloud Run functions).
- Omitted: the Topics link list (page navigation).

## Related

- [overview](./README.md)
- [welcome](./welcome.md)
- [lambda-functions-chapter](./lambda-functions-chapter.md)
- [lambda-microvms-guide](./lambda-microvms-guide.md)
