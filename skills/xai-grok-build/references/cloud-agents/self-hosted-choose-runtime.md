---
source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/choose-runtime
---

# Choose where Cloud Agents run

Managed Cloud Agents run each agent in an isolated cloud VM. Self-Hosted Machines runs tool calls on hardware you control through My Machines or pools; the agent loop still runs in Grok Build's cloud. Managed VMs run on x86\_64 (amd64); for arm64 run a self-hosted worker on arm64 hardware.

## Signature / Usage

Start a worker on your own hardware instead of a managed VM (My Machines):

Snippet taken from https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/my-machines

```bash
cursor-agent worker start
```

## Options / Props

| Option | Choose it when | What you manage |
| :--- | :--- | :--- |
| **Managed Cloud Agents** | You want Grok Build to manage VM provisioning, isolation, snapshots, startup, artifacts, capacity, and environment deployment after setup. This is the recommended path for most teams. | First-time environment configuration, secrets, repository access, and network policy. Grok Build manages the host and environment lifecycle after that. |
| **My Machines** | You want a personal laptop, devbox, or remote VM to execute tool calls for a specific user and repo. | The machine, worker process, local checkout, credentials, uptime, disk, network access, and keeping the machine in a clean working state. |
| **Pools** | You need an org-managed worker fleet with service account auth, pool routing, labels, Kubernetes, autoscaling, or dedicated hardware. | Hosts, images, VM resets, capacity, autoscaling, worker updates, monitoring, secrets, network access, and incident response. |

Security model differences:

| Question | Managed Cloud Agents | My Machines | Pools |
| :--- | :--- | :--- | :--- |
| Where does the agent loop run? | Grok Build's cloud | Grok Build's cloud | Grok Build's cloud |
| Where do tool calls run? | Managed isolated VM | Your machine | Your worker |
| Who manages host and environment lifecycle? | Grok Build, after first-time environment configuration | You | Your team |
| How do agents reach private resources? | Environment networking, allowlists, Tailscale or similar clients, and private connectivity for supported source control paths | Your machine's existing network | Your worker fleet's network |
| Which environment settings apply? | All of them | Repository list only | Repository list only |
| Which dashboard secrets reach the machine? | Team, user, and environment-scoped secrets | None | Team and user secrets, with Secret sync |
| Best operational fit | Most teams and repos | Individual users and specific machines | Centralized enterprise fleets |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/choose-runtime (retrieved 2026-12-07)
- Decision tree: (1) Do written policies require the checkout and tool execution to stay inside your perimeter? (2) Do agents need internal services unreachable through Tailscale, PrivateLink or egress allowlists? (3) Do you need a custom OS, special hardware or persistent local disk for a large repo? Any yes: Self-Hosted Machines (Pools for teams and enterprises, My Machines for personal workflows). Every answer no: managed Cloud Agents.
- Managed path: Cloud Agent environments (setup commands, Dockerfiles, snapshots, secrets), network access controls, Tailscale or a similar client, and private connectivity.
- My Machines is not an org-wide fleet system: each worker belongs to the user who started it, targets the repo where it was started, and must stay online; you own cleanup.
- Pools: service account authentication, Kubernetes, autoscaling, labels, fleet monitoring, dedicated hardware (GPU or high-memory); the tradeoff is operational ownership. If your primary requirement is private network access, try managed Cloud Agents first.
- All three options support Privacy Mode.

## Related

- [self-hosted.md](./self-hosted.md)
- [self-hosted-my-machines.md](./self-hosted-my-machines.md)
- [self-hosted-pool.md](./self-hosted-pool.md)
- [setup.md](./setup.md)
