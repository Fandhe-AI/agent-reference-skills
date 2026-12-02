---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-microvms-guide.html
---

# AWS Lambda MicroVMs

## Signature / Usage

If you're building an application where multiple users or AI agents connect to a compute environment and run code (for example, interactive development environments, CI/CD systems, or sandboxes for AI) – you need compute environments that start fast, stay isolated between tenants, and don't require you to manage servers or networking.

AWS Lambda MicroVMs are purpose-built for these use cases. They are serverless compute environments that provide VM-level isolation with full operating system capabilities (for example, installing system packages or mounting filesystems), snapshot-based rapid startup speeds, and fine-grained control over ingress networking (port access, support for HTTP/2, gRPC, WebSockets) and egress networking (public internet access and VPC access).

For interactive use cases such as interactive development environments and AI sandboxes, environments can experience long periods of idleness when end-users context switch to other tasks or when waiting for AI. MicroVMs can be suspended when idle, preserving memory and disk state while reducing costs. When traffic arrives, they are resumed. You can enable automatic or programmatic suspend-resume to lower idle costs, while maintaining near-instant readiness when your end-users return.

AWS Lambda MicroVMs deliver these core capabilities through Firecracker virtualization, which powers Lambda Functions' 15 trillion\+ monthly invocations.

To get started, see [Create your first MicroVM](https://docs.aws.amazon.com/lambda/latest/dg/microvms-getting-started.html). For pricing information, see [AWS Lambda Pricing](https://aws.amazon.com/lambda/pricing/). For security and permissions, see [Security and permissions](https://docs.aws.amazon.com/lambda/latest/dg/microvms-security.html). For observability, see [Monitoring](https://docs.aws.amazon.com/lambda/latest/dg/microvms-monitoring.html). For operational guidance, see [Best practices for Lambda MicroVMs](https://docs.aws.amazon.com/lambda/latest/dg/microvms-best-practices.html).

### How Lambda MicroVMs work

1. You package your application code and a `Dockerfile` into a zip archive and upload it to Amazon S3.

1. You call the Lambda API to create a MicroVM image. Lambda executes your `Dockerfile`, starts your application, and captures a snapshot of the fully initialized environment.

1. When your application needs an isolated environment – for a user session, a job, or a sandbox – you call `run-microvm`. Lambda launches a MicroVM from the snapshot with rapid startup times.

1. Clients connect to the running MicroVM through its dedicated HTTPS endpoint. No load balancers or ingress infrastructure required.

1. When idle, the MicroVM suspends, preserving memory and disk state while reducing costs. It resumes with memory and disk state intact when traffic returns. Suspend-resume behavior can be configured automatically through lifecycle policies or triggered directly through API invocations to `suspend-microvm` and `resume-microvm`.

1. When the session ends, you terminate the MicroVM to release all resources.

### When to use Lambda MicroVMs

Lambda MicroVMs is a good fit for use cases that execute user or AI-generated code and require execution environments that offer strong isolation, rapid launch and resume latency, and developer control over environment lifecycle and state retention. Typical use cases include:
- **Interactive code environments** – Development environments where users write and execute code in real time.
- **AI code execution sandboxes** – Ephemeral sandboxes for executing AI-generated code safely.
- **Data analytics applications** – Jupyter notebooks and ephemeral data processing workloads that execute user-supplied scripts.
- **Security scanning** – Vulnerability assessment tools that need isolated execution environments.
- **Reinforcement learning environments** – Isolated sandboxes for AI agent evaluation and training, where fresh environments are spun up for every run.
- **Multi-tenant CI/CD** – Task executors that require isolation between tenants.
- **Game servers** – Hosting environments that execute user-supplied scripts with strong isolation.

### Key features
- **Rapid startup** – MicroVMs resume from pre-initialized snapshots, skipping application initialization. See [MicroVM Images](https://docs.aws.amazon.com/lambda/latest/dg/microvms-images.html).
- **Lifecycle control** – Suspend, resume, and terminate MicroVMs programmatically or automatically through configurable idle policies. See [Running MicroVMs](https://docs.aws.amazon.com/lambda/latest/dg/microvms-launching.html).
- **Flexible networking** – MicroVMs support inbound HTTPS traffic on configurable ports, with service-provided JWE authentication. Outbound access is configurable. Access the public internet or your VPC. For details, see the chapter on [Networking](https://docs.aws.amazon.com/lambda/latest/dg/microvms-networking.html).
- **Flexible resource allocation** – Provision each MicroVM for baseline or average usage, with the flexibility to vertically scale to 4x of configured baseline during peak activity. Pay the baseline rate while your MicroVM is running and only pay for active use above the baseline.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/microvms-getting-started.html

```javascript
// Minimal HTTP server — listens on port 8080
const http = require('http');

const server = http.createServer((req, res) => {
  res.writeHead(200, { 'Content-Type': 'application/json' });
  res.end(JSON.stringify({ status: 'ok', path: req.url }));
});

server.listen(8080, () => {
  console.log('Listening on port 8080');
});
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-microvms-guide.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-microvms-guide.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/microvms-getting-started.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page introduces Lambda MicroVMs, and the borrowed Node.js server is the minimal application of the Lambda MicroVMs getting-started tutorial.

## Related

- [overview](./README.md)
- [welcome](./welcome.md)
- [lambda-functions-chapter](./lambda-functions-chapter.md)
- [web-functions](./web-functions.md)
