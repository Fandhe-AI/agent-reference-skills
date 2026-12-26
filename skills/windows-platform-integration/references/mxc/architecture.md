# MXC architecture and containment models

MXC separates workload intent from the platform mechanism that runs the workload: the host app describes resource permissions and requests execution, and MXC translates the request into a containment backend's operations.

## Signature / Usage

Language-neutral policy settings (TypeScript `ContainerRequest` property names; not a complete request). Snippet taken from https://learn.microsoft.com/en-us/windows/apps/develop/mxc/policy

```json
{
  "filesystem": {
    "readonlyPaths": ["C:\\src\\my-app"],
    "readwritePaths": ["C:\\src\\mxc-output"],
    "deniedPaths": ["C:\\src\\my-app\\.env"]
  },
  "network": {
    "egress": { "default": "deny" },
    "ingress": { "default": "deny", "hostLoopback": "deny" }
  },
  "ui": {
    "disable": true,
    "clipboard": "none",
    "allowInputInjection": false
  },
  "timeoutMs": 30000
}
```

## Options / Props

| Layer | Responsibility |
| --- | --- |
| Host app or agent runtime | Classifies the task, selects trusted policy defaults, supplies inputs, and handles output and approval |
| MXC SDK and policy contract | Discovers support, converts workload intent into a versioned configuration, starts sandboxes, and exposes lifecycle and diagnostics |
| MXC execution layer | Validates the configuration, resolves a backend, and translates the supported contract to platform operations |
| Containment backend | Creates the execution environment and enforces the policy features that the platform and backend support |

| Workload need | Starting containment type | Why |
| --- | --- | --- |
| Commands that need selected host tools and paths with low startup cost | Process isolation | Runs near the host environment with permissions scoped to the task |
| Workload that needs a separate Windows profile or interactive session | Session isolation | Separates user and session state from the interactive user's environment, without MXC file, network, or UI filtering |
| Workload that requires a separate kernel or guest operating environment | Virtualized environment | Uses a VM or micro-VM boundary, subject to the selected backend's capabilities |

## Notes

- The host app remains responsible for policy decisions. A coding agent can suggest a model or resource grant, but must not choose or expand its own authority without trusted logic or human approval. Code the host runs outside MXC stays outside the containment.
- A V1 `ContainerRequest` carries both access (filesystem, network, UI) and execution settings (command, working directory, environment, timeout, containment). The SDK converts it to the stable `1.0.0` schema. The JSON execution configuration isn't interchangeable with a serialized SDK object (for example `ui.allowInputInjection` and `timeoutMs` map to `ui.injection` and `process.timeout`).
- One-shot execution creates the sandbox, runs one workload, and tears it down. State-aware execution exposes provision, start, execute, stop, and deprovision; provisioning returns an opaque `ContainerId` to pass unchanged to later phases. In MXC 1.0, the V1 SDK lifecycle APIs support IsolationSession and WSLc. The caller owns the identifier and lifecycle; stopping and deprovisioning are different operations.
- Run returns captured output when execution finishes, spawn gives live standard input, output, and error streams, and PTY connects the workload to a pseudoterminal the host controls. Check the SDK and backend for supported combinations.
- Set an execution timeout and handle workload failure, launch failure, and cancellation separately. Cancelling an SDK wait isn't necessarily the same as terminating the workload. Arrange cleanup even when a later phase fails.
- Sandbox teardown doesn't generally undo writes to granted host directories or actions performed through permitted network services.
- Session isolation doesn't restrict what the workload can access. On Windows, IsolationSession rejects filesystem and UI policies, and its request must set egress, ingress, and host loopback to `allow` with no network rules or proxy. See [Backend selection and settings](https://github.com/microsoft/mxc/blob/main/docs/containment-policy/1.0.0/policy.md#backend-selection-and-settings).
- An abstract intent such as `process` lets MXC resolve a platform-specific backend. Neither an abstract intent nor a stronger isolation mechanism guarantees support for every file, network, or UI control.
- Questions to evaluate when choosing: target OS and architectures; needed files, network paths, UI, devices, and host tools; whether commands are independent or need persistent state; startup, resource, deployment, and interaction constraints; required guest environment; trust assumptions; which policy features each backend can enforce.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/mxc/architecture (ms.date 2026-10-27, retrieved 2026-12-26)

## Related

- [Containment options and platform support](./platform-support.md)
- [Author and validate a policy](./policy.md)
- [Learning Mode](./learning-mode.md)
