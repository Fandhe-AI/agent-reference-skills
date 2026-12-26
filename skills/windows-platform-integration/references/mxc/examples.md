# MXC policy examples

Raw execution configurations for the MXC `1.0.0` schema (Windows). Replace paths with existing resources, grant tool dependencies deliberately, and confirm the SDK release and backend support the controls.

## Signature / Usage

Run a repository-scoped tool (complete configuration; create `C:\src\my-app\input.txt` and `C:\src\mxc-output` first):

```json
{
  "$schema": "https://raw.githubusercontent.com/microsoft/mxc/main/schemas/stable/mxc-config.schema.1.0.0.json",
  "version": "1.0.0",
  "containment": "process",
  "process": {
    "commandLine": "C:\\Windows\\System32\\cmd.exe /d /c type input.txt > C:\\src\\mxc-output\\result.txt",
    "cwd": "C:\\src\\my-app",
    "env": [
      "SystemRoot=C:\\Windows",
      "LOCALAPPDATA=C:\\src\\mxc-output",
      "TEMP=C:\\src\\mxc-output",
      "TMP=C:\\src\\mxc-output"
    ],
    "timeout": 30000
  },
  "filesystem": {
    "readonlyPaths": ["C:\\src\\my-app", "C:\\Windows\\System32\\cmd.exe"],
    "readwritePaths": ["C:\\src\\mxc-output"]
  },
  "network": {
    "egress": { "default": "deny" },
    "ingress": { "default": "deny", "hostLoopback": "deny" }
  },
  "ui": {
    "disable": true,
    "clipboard": "none",
    "injection": false
  }
}
```

Protect credentials inside a broader grant (fragment inside the existing `filesystem` section):

```json
{
  "deniedPaths": [
    "C:\\src\\my-app\\.env",
    "C:\\src\\my-app\\secrets"
  ]
}
```

Allow direct access to an IP range (replaces the `network` section):

```json
{
  "network": {
    "egress": {
      "default": "deny",
      "allow": [
        {
          "to": [{ "cidr": "192.0.2.0/24" }],
          "ports": [{ "protocol": "tcp", "port": 443 }]
        }
      ]
    },
    "ingress": { "default": "deny", "hostLoopback": "deny" }
  }
}
```

Use an application-provided proxy (fragment for Windows ProcessContainer with a supported OS-scoped proxy enforcement path):

```json
{
  "containment": "processcontainer",
  "network": {
    "egress": { "default": "deny" },
    "ingress": { "default": "allow", "hostLoopback": "deny" }
  },
  "runtimeConfig": {
    "networkProxy": "http://127.0.0.1:8080"
  },
  "processContainer": {
    "network": {
      "allowedProxyPeer": "<package-family-name-or-appcontainer-profile-name>"
    }
  }
}
```

Allow a visible tool without broad UI access (replaces `ui`):

```json
{
  "ui": {
    "disable": false,
    "clipboard": "read",
    "injection": false
  }
}
```

## Options / Props

| Verify | Expectation |
| --- | --- |
| Inputs and outputs | Required inputs can be read and required outputs written |
| Credentials and unrelated files | Remain inaccessible |
| Network | Direct, local-network, loopback, and inbound connections match the policy; with a proxy, approved requests succeed and direct internet fails |
| UI | Clipboard, input injection, and visible windows match the policy |
| Lifecycle | Timeouts and cleanup work after success, failure, and cancellation |

## Notes

- The first example assumes Windows is at `C:\Windows`. A ProcessContainer request with an explicit `env` list must include `SystemRoot` and `LOCALAPPDATA`. For build tools, point caches and temporary files at the writable directory rather than granting write access to the repository.
- Keep secrets outside granted trees when possible; some mounted-directory backends reject nested denies.
- `192.0.2.0/24` is a documentation-only range. The rule permits TCP on that port, not exclusively HTTPS or one service; hostname resolution can need a separate DNS rule. Don't combine it with `runtimeConfig.networkProxy`.
- The proxy example doesn't start or implement a proxy. `allowedProxyPeer` identifies the proxy's installed package or unpackaged AppContainer profile. Its Windows mapping requires `ingress.default: "allow"`, which also permits private-network server traffic; it isn't an all-inbound-denied configuration. Don't remove `allowedProxyPeer` and assume the same restrictions remain. See [proxy deployment choices](https://github.com/microsoft/mxc/blob/main/docs/backends/process-container/networking.md#proxy-deployment-choices).
- In a V1 `ContainerRequest`, the UI properties are `disable`, `clipboard`, and `allowInputInjection`.
- State-aware reuse: provision and start, execute, then stop and deprovision, with cleanup after failure and cancellation. Calls use a `ProvisionRequest` and an `ExecutionRequest` per command (`MxcLifecycle` in .NET, functions such as `provisionContainer` in TypeScript, `v1::container` such as `provision_container` in Rust), with IsolationSession or WSLc. IsolationSession applies no MXC filesystem, UI, or network filtering and needs all network traffic allowed; WSLc networking is fully isolated or fully bridged, without per-destination rules (MXC 1.0 text; later releases added a WSLc built-in proxy, see [releases](https://github.com/microsoft/mxc/releases)).
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/mxc/examples (ms.date 2026-10-27, retrieved 2026-12-26)

## Related

- [Author and validate a policy](./policy.md)
- [Architecture and containment models](./architecture.md)
- [Learning Mode](./learning-mode.md)
