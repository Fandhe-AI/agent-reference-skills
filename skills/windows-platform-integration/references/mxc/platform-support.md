# MXC containment options and platform support

You describe a policy and manage a container's lifecycle with MXC, but the selected containment backend does the enforcement. Start from what the workload needs and confirm a backend can deliver it on the target hosts.

## Signature / Usage

Check host support before launching. Snippet taken from https://learn.microsoft.com/en-us/windows/apps/develop/mxc/quickstart

```csharp
var support = MxcPlatform.GetPlatformSupport();
if (!support.IsSupported ||
    !support.AvailableMethods.Contains(ContainmentBackend.ProcessContainer))
{
    Console.Error.WriteLine(support.Reason ?? "Windows ProcessContainer is unavailable.");
    return 1;
}
```

## Options / Props

| Host | Default process backend | Other environments |
| --- | --- | --- |
| Windows | ProcessContainer | A separate Windows session, a Windows VM, or Linux workloads through WSLc, where supported |
| Linux | Bubblewrap | LXC and specialized virtualization backends, where supported |
| macOS | Seatbelt | Check the release you install for other supported options |

| SDK | Discovery API | What to check |
| --- | --- | --- |
| .NET | `MxcPlatform.GetPlatformSupport()` | `IsSupported`, `Reason`, and `AvailableMethods` (the backends the SDK can launch) |
| .NET | `MxcPlatform.GetAvailableBackends()` | Host availability, optional capabilities, and warnings. Some execution APIs can't use every backend listed |
| .NET | `MxcContainer.Probe()` | On Windows, the ProcessContainer isolation tier the request would get and compatibility diagnostics, without creating a container |
| TypeScript | `getPlatformSupport()` | `isSupported`, `reason`, `availableMethods`, and host-specific warnings and capability fields |
| TypeScript | `getAvailableBackends()` | Host availability, optional capabilities, and warnings. Some execution APIs can't use every backend listed |
| TypeScript | `probe()` | On Windows, the isolation tier and compatibility diagnostics, without creating a container |
| Rust | `v1::platform_support()` | `is_supported`, `reason`, `available_methods`, and, on Linux, Bubblewrap network capability |
| Rust | `v1::available_backends()` | Host availability, optional capabilities, and warnings. Some execution APIs can't use every backend listed |
| Rust | `v1::probe()` | On Windows, the isolation tier and compatibility diagnostics, without creating a container |

| Area | Questions to ask of a backend |
| --- | --- |
| Files | Can it express the read, write, and deny grants you need, including overlapping ones? Does it share, mount, or copy host files? |
| Network | Can it enforce your network model (direct or proxy), including private-network and host-loopback rules? |
| UI | Can it apply the window, clipboard, and input restrictions you need? |
| Lifecycle | Does each command run independently, or can the environment persist? What is kept after a stop? |
| Learning Mode | Does the host support ProcessContainer denial capture? If not, what diagnosis workflow is provided? |

## Notes

- In [MXC v1.0.0](https://github.com/microsoft/mxc/releases/tag/v1.0.0), the V1 SDKs can create containers with ProcessContainer, IsolationSession, and WSLc on Windows, Bubblewrap and LXC on Linux, and Seatbelt on macOS. Windows Sandbox, MicroVM, and Hyperlight are experimental: they require explicit experimental authorization and can't be created through the V1 SDK APIs.
- In the V1 SDKs, lifecycle APIs work only with IsolationSession and WSLc; one-shot PTY execution works with IsolationSession, Bubblewrap, LXC, and Seatbelt; PTY execution in an existing container works only with IsolationSession.
- Rust only: to use IsolationSession or WSLc, enable the `mxc-sdk` crate's `isolation_session` or `wslc` feature.
- WSLc runs a Linux workload on a Windows host, with its own prerequisites and resource sharing.
- Discovery fields that don't apply or can't be detected might be missing, and discovery doesn't validate your whole policy. Keep handling launch errors. Missing components or administrator setup don't give your app or a coding agent permission to change the host.
- A Windows version can be supported by MXC and still lack a particular policy feature. See [OS-version support](https://github.com/microsoft/mxc/blob/main/docs/backends/process-container/os-version-support.md); at v1.3.0 it lists a minimum build revision per Windows 11 release for process and session isolation (for example 26100.9278 for process isolation on 24H2).
- Test every host configuration with positive and negative tests; a successful launch only shows that MXC accepted the configuration.
- The [v1.1.0 release notes](https://github.com/microsoft/mxc/releases/tag/v1.1.0) add an experimental Windows 365 for Agents backend and require native PSEC support for ProcessContainer execution and denial capture.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/mxc/platform-support (ms.date 2026-10-15, retrieved 2026-12-26)

## Related

- [Architecture and containment models](./architecture.md)
- [Author and validate a policy](./policy.md)
- [Learning Mode](./learning-mode.md)
