# Author and validate an MXC policy

Start with deny-by-default permissions, add only the resources a specific task needs, and validate with representative inputs on every supported platform.

## Signature / Usage

A repository-scoped task, using TypeScript `ContainerRequest` property names (.NET uses PascalCase such as `ReadonlyPaths`, Rust snake_case such as `readonly_paths`). Not a complete request: no command or backend.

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

| File access | Use it for |
| --- | --- |
| Read-only | Source, tools, libraries, and configuration the workload must inspect but not change |
| Read-write | A task-specific output, cache, or temporary directory |
| Denied | Credentials, unrelated repositories, sensitive configuration, and narrower paths inside a broader grant |

| Network model | Use it for |
| --- | --- |
| No external access | Analysis or transformation that needs only granted local resources |
| Direct access with IP/CIDR, protocol, and port rules | A task that needs specific direct connections, such as TCP to a known service endpoint |
| HTTP(S) through an application-provided proxy | Requests whose destinations or application-level permissions your proxy controls |

| Compatibility axis | What to check |
| --- | --- |
| SDK and product release | Which APIs and runtime components the package provides |
| Policy schema | Which exact configuration contract the release accepts |
| Host capabilities | Which restrictions the selected environment can enforce at run time |

## Notes

- Keep policy decisions in trusted app code. A tool, plugin, script, or AI-generated command can report what it needs but shouldn't select its containment model or expand its access.
- The V1 SDKs use the stable `1.0.0` schema, so a `ContainerRequest` has no schema version. A raw configuration (for `wxc-exec`) must declare an exact registered `version`. Per the Learn page, MXC 1.0 accepts `1.0.0` (stable) and `0.9.0-alpha` (minimum supported), and rejects a missing version, `0.8.0-alpha` and earlier, and spellings such as `1.0` or `1.0.1`. `1.1.0-alpha` is a development contract that can change; don't use it for production configurations. Selecting it doesn't authorize experimental backends.
- Shapes differ between SDK request and raw configuration: `timeoutMs` maps to `process.timeout`, `ui.allowInputInjection` to `ui.injection`, and `network.runtimeConfig` to the top-level `runtimeConfig`.
- Setting a working directory doesn't grant access to it. Discovery helpers' results aren't an approved policy. Avoid relying on overlapping path rules unless tested on the selected backend; some can't represent a deny inside a mapped or mounted directory.
- Directional network policy separates egress, ingress, and host loopback. IP/CIDR and port rules don't identify a protocol or hostname: allowing TCP 443 doesn't establish HTTPS or a single service. DNS can also require access. Retired fields `defaultPolicy`, `allowedHosts`, `blockedHosts`, and `network.proxy` are rejected; use `egress` and `ingress`.
- Proxy: the host app supplies and starts it; MXC doesn't provide one. `network.runtimeConfig.networkProxy` names an HTTP(S) loopback endpoint with an explicit port. Proxy mode requires default-deny egress and can't be combined with direct egress allow or deny rules. Proxy environment variables alone don't prevent direct connections, and MXC doesn't redirect SSH, arbitrary TCP/UDP, or other non-HTTP protocols through the proxy.
- By default don't allow a background workload to create windows, use the clipboard, or inject input. UI controls are host- and backend-dependent.
- Set a timeout for every action, supply only needed environment variables, keep secrets out of the environment and readable paths, and don't assume an omitted environment is empty. Prefer one-shot execution for independent commands.
- Validate: run discovery; handle policy or backend errors without weakening the policy; run success cases; run negative cases (read secrets, write outside output, unapproved network path, disallowed UI); investigate with [Learning Mode](./learning-mode.md); remove learning or audit settings and run a final enforcing test. Fail when a required control can't be enforced; don't silently pick a broader backend or drop a policy field.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/mxc/policy (ms.date 2026-10-15, retrieved 2026-12-26)

## Related

- [Policy examples](./examples.md)
- [Containment options and platform support](./platform-support.md)
- [Learning Mode](./learning-mode.md)
