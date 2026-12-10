# Use the Windows App SDK Runtime (Bootstrapper API)

How framework-dependent unpackaged apps add the Windows App SDK Framework package to their process package graph at startup, via automatic initialization (`WindowsPackageType=None`) or by calling the Bootstrapper API explicitly.

## Signature / Usage

```cpp
#include <MddBootstrap.h>

const UINT32 majorMinorVersion{ 0x00010005 };  // e.g. version 1.5
PCWSTR versionTag{ L"" };
const PACKAGE_VERSION minVersion{};

const HRESULT hr{ MddBootstrapInitialize2(majorMinorVersion, versionTag, minVersion, MddBootstrapInitializeOptions_None) };
if (FAILED(hr)) { /* handle error */ }

// ... use Windows App SDK features ...

MddBootstrapShutdown();
```

```csharp
using Microsoft.Windows.ApplicationModel.DynamicDependency;

Bootstrap.Initialize(0x00010005); // version 1.5
// ... use Windows App SDK features ...
Bootstrap.Shutdown();
```

## Options / Props

| API | Description |
|---|---|
| `MddBootstrapInitialize` (C/C++, `mddbootstrap.h`) | Initializes the process to use the best-matching Windows App SDK Framework package version; also initializes the DDLM where the OS requires it (supported Windows 11 versions can use OS-native dynamic dependency lifetime management instead). Must be one of the first calls in app startup. |
| `MddBootstrapInitialize2` | Available from version 1.1; extended-criteria variant of `MddBootstrapInitialize` taking an additional `MddBootstrapInitializeOptions` argument (`MddBootstrapInitializeOptions_None` for default behavior). |
| `MddBootstrapShutdown` | Reverses `MddBootstrapInitialize`; also shuts down the DDLM. |
| `Bootstrap.Initialize` / `TryInitialize` / `Shutdown` (`Microsoft.WindowsAppRuntime.Bootstrap.Net.dll`) | .NET wrapper around the C/C++ bootstrapper functions for common scenarios. |
| `<WindowsPackageType>None</WindowsPackageType>` | Simplest option: auto-generates the bootstrapper call via an auto-initializer, no manual code needed. |

### `WindowsAppSDKBootstrapAutoInitializeOptions_*` properties

| Property | Effect |
|---|---|
| `..._Default` | Use default options. |
| `..._None` | Use no options. |
| `..._OnError_DebugBreak` | Call `DebugBreak()` on error. |
| `..._OnError_DebugBreak_IfDebuggerAttached` | `DebugBreak()` on error, only if a debugger is attached. |
| `..._OnError_FailFast` | Fail-fast on error. |
| `..._OnNoMatch_ShowUI` | Prompt the user to acquire the runtime if no match is found. |
| `..._OnPackageIdentity_NoOp` | Succeed as a no-op if called in a process that already has package identity. |

## Notes

- A framework-dependent app must have the Windows App SDK Framework package in its process package graph before using APIs from that package (WinUI 3, App Lifecycle, MRT Core, DWriteCore). For unpackaged apps without a static Framework dependency, the Bootstrapper API establishes it dynamically.
- Packaged apps, including apps packaged with external location (sparse packages), declare the Framework dependency statically with `<PackageDependency>` in `AppxManifest.xml` and don't need Bootstrapper initialization; packaging with external location isn't, by itself, a reason to use either technique. Self-contained apps carry the Framework binaries app-locally and don't need a Framework MSIX dependency or Bootstrapper initialization for them.
- Bootstrapper initialization doesn't add a dependency in a process with package identity (including an app packaged with external location); it returns an error unless the `OnPackageIdentity_NoOp` option is enabled, in which case it succeeds without doing any work and adds no Framework dependency for that process.
- To control initialization explicitly (custom error handling, a specific Framework version), disable the auto-initializer with `WindowsAppSdkBootstrapInitialize=false` and call the Bootstrapper API early in startup.
- Include a side-by-side application manifest declaring `maxversiontested`/`supportedOS` to avoid the Windows App SDK defaulting to Windows 8 compatibility behavior (potential crashes) for unpackaged apps.
- A C++ wrapper for the bootstrapper API is available from version 1.1 (Bootstrapper C++ API).
- Source: https://learn.microsoft.com/en-us/windows/apps/windows-app-sdk/use-windows-app-sdk-run-time (docs commit f8dda71, page ms.date 11/18/2026; fetched 2026-12-10). The official page was retitled "Initialize the Windows App SDK Framework package dynamically" (previously "Use the Windows App SDK runtime for apps packaged with external location or unpackaged").
- Source (signature check): `MddBootstrapInitialize2(UINT32 majorMinorVersion, PCWSTR versionTag, PACKAGE_VERSION minVersion, MddBootstrapInitializeOptions options)` as declared in `dev/WindowsAppRuntime_BootstrapDLL/MddBootstrap.h` at tag v2.7.2 (https://github.com/microsoft/WindowsAppSDK/blob/v2.7.2/dev/WindowsAppRuntime_BootstrapDLL/MddBootstrap.h).

## Related

- [Deployment Guide for Unpackaged Apps](./deploy-unpackaged-apps.md)
- [Tutorial: Bootstrapper API in an Unpackaged App](./tutorial-unpackaged-deployment.md)
- [Project Properties and Auto-Initializers](./project-properties.md)
