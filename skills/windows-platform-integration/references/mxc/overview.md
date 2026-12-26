# Microsoft Execution Containers (MXC)

Open-source, policy-driven execution technology that runs a workload (command, script, or process) with defined resource permissions, through a .NET, TypeScript, or Rust SDK.

## Signature / Usage

Install the SDK package for your language. Snippet taken from https://learn.microsoft.com/en-us/windows/apps/develop/mxc/quickstart

.NET:

```powershell
dotnet new console -n MxcQuickstart
Set-Location MxcQuickstart
dotnet add package Microsoft.Mxc.Sdk
```

TypeScript:

```powershell
New-Item -ItemType Directory MxcQuickstart
Set-Location MxcQuickstart
npm init -y
npm pkg set type=module
npm install @microsoft/mxc-sdk
npm install --save-dev tsx
```

Rust:

```powershell
cargo new mxc-quickstart
Set-Location mxc-quickstart
cargo add mxc-sdk
```

## Options / Props

| Concept | Meaning |
| --- | --- |
| Host app | Your trusted app or agent runtime, which invokes the SDK, selects permissions, supplies inputs, and handles results |
| Workload | The command, script, or process that runs under containment |
| Policy | A configuration describing the resource access you permit, such as readable files, writable output directories, network destinations, and UI access |
| Execution configuration | The policy together with the command, working directory, runtime settings, and containment selection |
| Backend | The platform mechanism that implements the supported restrictions (for example an operating-system process sandbox, separate user session, or virtualized environment) |

| SDK | Package | Detailed guidance |
| --- | --- | --- |
| .NET | [`Microsoft.Mxc.Sdk` on NuGet.org](https://www.nuget.org/packages/Microsoft.Mxc.Sdk) | [.NET SDK guide](https://github.com/microsoft/mxc/blob/main/sdk/dotnet/README.md) |
| Node.js / TypeScript | [`@microsoft/mxc-sdk` on npm](https://www.npmjs.com/package/@microsoft/mxc-sdk) | [TypeScript SDK guide](https://github.com/microsoft/mxc/blob/main/sdk/node/README.md) |
| Rust | [`mxc-sdk` on crates.io](https://crates.io/crates/mxc-sdk) | [Rust SDK guide](https://github.com/microsoft/mxc/blob/main/src/mxc-sdk/README.md) |

| Command-line tool | Purpose |
| --- | --- |
| `wxc-exec.exe` | Runs a workload from a JSON configuration, probes host support, and runs Learning Mode audits without host code |
| `wxc-host-prep.exe` | Performs one-time host preparation that some Windows isolation tiers require. It requires administrator approval (see Notes) |

## Notes

- MXC supports Windows, Linux, and macOS through platform-specific containment backends. A container doesn't necessarily mean a virtual machine or a container image. Available features and restrictions depend on the MXC release, backend, and host.
- Typical uses: run generated commands, scripts, or external tools without granting the host app's full access; separate readable inputs from writable outputs and keep credentials out of reach; deny network access, permit selected direct connections, or use an application-provided HTTP(S) proxy on supported backends; restrict windows, clipboard access, and synthetic input; create and refine permissions with [Learning Mode](./learning-mode.md) for Windows ProcessContainer workloads.
- Containment limits what a workload can do; it doesn't make generated instructions, outputs, or permitted actions trustworthy. Keep policy decisions in trusted host code and validate results before your app acts on them.
- Flow: the host discovers supported backend containers, creates a policy and execution request, starts the workload through the SDK, then handles output, exit status, warnings, and cleanup.
- Intune configuration of MXC policies is in private preview, and support varies by agent and scenario.
- Release binaries: each GitHub release includes `mxc-release-binaries.zip` with signed Windows binaries in `x64` and `arm64` folders. Installing an SDK package doesn't add the tools to your `PATH`; run them by full path or add the folder yourself, and use the binaries from the same release as your SDK package.
- SDK packages follow Semantic Versioning; a new major version can include breaking API changes. The SDK package version is independent of the policy schema version (see [policy](./policy.md)). Version-specific notes: https://github.com/microsoft/mxc/releases
- The Learn articles describe the MXC 1.0 V1 SDK APIs. The latest release at retrieval time is v1.3.0 (2026-12-19), and releases after 1.0 change behavior that some Learn text still describes: the [v1.1.0 release notes](https://github.com/microsoft/mxc/releases/tag/v1.1.0) say the legacy ProcessContainer filesystem-broker and host-permission fallbacks were removed, and that execution and denial capture now require native PSEC support. The `wxc-host-prep.exe` row above reflects those older fallback tiers, and the host preparation document the Learn pages link to (`docs/backends/process-container/host-prep.md`) is no longer in the repository.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/mxc/ (ms.date 2026-12-02, retrieved 2026-12-26)
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/mxc/releases (ms.date 2026-10-27, retrieved 2026-12-26)

## Related

- [Quickstart](./quickstart.md)
- [Architecture and containment models](./architecture.md)
- [Containment options and platform support](./platform-support.md)
