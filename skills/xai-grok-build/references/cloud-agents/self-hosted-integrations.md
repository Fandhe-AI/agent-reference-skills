---
source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/integrations
---

# Self-hosted integrations

Run pool workers on an infrastructure partner's platform, or start from a reference template you clone and adapt. Every option runs the same worker: the Grok Build TUI opens an outbound HTTPS connection to Grok Build, and Grok Build sends agent tool calls over that connection.

## Signature / Usage

Every template runs a worker controller with a `--spawn` hook. Controller form:

```bash
cursor-agent worker controller --spawn <path>
```

## Options / Props

Partner guides (each partner maintains its own guide):

| Platform | Guide |
| :--- | :--- |
| AWS Lambda | https://docs.aws.amazon.com/lambda/latest/dg/microvms-integrations-cursor-self-hosted-machines.html |
| Cloudflare | https://developers.cloudflare.com/sandbox/tutorials/cursor-cloud-agents/ |
| Namespace | https://namespace.so/docs/integrations/cursor |
| Modal | https://modal.com/docs/cursor |
| Daytona | https://www.daytona.io/docs/en/guides/cursor/cursor-self-hosted-machines |
| E2B | https://docs.e2b.dev/agents/cursor |
| Vercel | https://vercel.com/kb/guide/cursor-vercel-sandbox |
| Tensorlake | https://docs.tensorlake.ai/sandboxes/cursor-cloud-agents |
| Coder | https://coder.com/docs/@main/ai-coder/agent-relay |
| Superserve | https://docs.superserve.ai/integrations/managed-agents/cursor-cloud-agents |
| Render | https://render.com/docs/sandboxes-cursor-cloud-agents |

Reference templates:

| Template | Repository | Behavior |
| :--- | :--- | :--- |
| AWS Lambda MicroVMs | https://github.com/anysphere/aws-lambda-workers | A `--spawn` hook launches one Firecracker-isolated Lambda MicroVM per claimed request. |
| Cloudflare Containers | https://github.com/anysphere/cloudflare-workers | A Cloudflare Worker acts as the controller and starts one Cloudflare Container per claimed request. |
| Kubernetes | https://github.com/anysphere/k8s-workers | A Helm sample that runs `cursor-agent worker controller --spawn` in your cluster and creates one Pod per claimed request, or keeps warm idle Pods with `--warm-idle`, without a CRD. This is the Kubernetes path for new deployments. |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/integrations (retrieved 2026-12-07)
- Partner guides and templates are reference architectures; you own the worker image, infrastructure, secrets, scaling policy, and production validation.
- The Grok Build Kubernetes operator and `WorkerDeployment` Helm chart are deprecated. Clusters that already run the operator can keep using it (see [self-hosted-kubernetes.md](./self-hosted-kubernetes.md)); don't start new deployments on it.
- What every integration needs: a Grok Build Enterprise plan with Self-Hosted Machines enabled by a team admin (https://grok.com/dashboard/cloud-agents/machines); a service account API key in `CURSOR_API_KEY`; outbound HTTPS to `api2.cursor.sh`, `api2direct.cursor.sh`, `api3.cursor.sh`, `downloads.cursor.com`, `agent-stores.s3.us-east-1.amazonaws.com`, and `cloud-agent-artifacts.s3.us-east-1.amazonaws.com`; a pool name or labels so Grok Build routes the right requests to workers on that platform.
- For a single personal machine use My Machines instead. These are Grok Build integrations, unrelated to Claude Code or Codex sandbox providers (skills `anthropic-claude-code-deploy`, `openai-codex`).

## Related

- [self-hosted-pool.md](./self-hosted-pool.md)
- [self-hosted-my-machines.md](./self-hosted-my-machines.md)
- [self-hosted-kubernetes.md](./self-hosted-kubernetes.md)
