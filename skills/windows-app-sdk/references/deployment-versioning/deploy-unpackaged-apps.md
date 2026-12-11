# Deployment Guide for Unpackaged Apps

Guidance for deploying framework-dependent unpackaged apps: deploying the Windows App SDK runtime via installer or direct MSIX packages, and runtime dependencies and initialization (Bootstrapper, Dynamic Dependencies). Packaged apps, including apps packaged with external location, are covered by the packaged-apps guide; self-contained apps by the self-contained guide.

## Signature / Usage

Two options to deploy the Windows App SDK runtime:

- **Option 1 — Installer**: run the standalone `WindowsAppRuntimeInstall.exe` (separate per architecture: x86/x64/Arm64).

```console
WindowsAppRuntimeInstall.exe --quiet
WindowsAppRuntimeInstall.exe --force
```

- **Option 2 — Direct MSIX install**: your own setup/MSI installs the MSIX packages directly, checking prior installation via `PackageManager.FindPackagesForUserWithPackageTypes`.

## Options / Props

| Item | Description |
|---|---|
| `--quiet` | Suppresses all installer text output/UI. |
| `--force` | Force-updates MSIX packages, shutting down running Windows App SDK processes (introduced 1.1). |
| `--h` | Lists all installer command-line options. |

### Installer return codes

| Return code | Description |
|---|---|
| 0x0 | Success. |
| 0x80073d06 | One or more packages failed to install. |
| 0x80070005 | Not elevated / user lacks admin privileges for system-wide install. |

### Architecture composition (packages required per system)

| System | Framework | Main/Singleton | DDLM |
|---|---|---|---|
| x86 | x86 | x86 | x86 |
| x64 | x86, x64 | x64 | x86, x64 |
| arm64 | x86, x64, arm64 | arm64 | x86, x64, arm64 |

## Notes

- Experimental/preview versions require sideloading enabled (**Settings > Privacy & security > For developers > Developer mode**).
- Additional prerequisites: Visual C++ Redistributable; .NET 6+ for C# apps.
- Runtime requirement: a framework-dependent unpackaged app must establish the Framework package dependency dynamically (Bootstrapper API, via the auto-initializer or explicit calls) before using Windows App SDK APIs such as WinUI 3, App lifecycle, MRT Core, or DWriteCore. Installing the runtime packages doesn't by itself add the Framework package to the process package graph. Setting `<WindowsPackageType>None</WindowsPackageType>` on a framework-dependent executable enables the auto-initializer by default; for custom error handling or a specific Framework version, disable it and call the Bootstrapper API directly. See the bootstrapper API guide.
- Packaged apps, including apps packaged with external location (sparse packages), declare the Framework dependency statically in `AppxManifest.xml` and don't need the Bootstrapper for it. Self-contained apps don't need the Bootstrapper for their app-local Framework binaries.
- The Bootstrapper initializes the DDLM where the OS requires it; supported Windows 11 versions can use OS-native dynamic dependency lifetime management instead. One DDLM exists per Framework version and architecture (an `x64` machine can hold both `x86` and `x64` DDLMs).
- Additional feature dependencies are separate from the Framework dependency: push notifications can require the Singleton package, and for framework-dependent unpackaged apps `AppNotificationManager` registration also requires Singleton even after Framework initialization succeeds (self-contained apps don't need Singleton for app notifications; API-specific requirements still apply).
- The runtime-detection code covers the basic scenario for the current user; detecting a runtime provisioned for all users needs additional logic.
- The Dynamic Dependencies API lets unpackaged apps reference other framework packages (e.g. DirectX) beyond the Windows App SDK.
- Deploying `.winmd` metadata files alongside the app is recommended unless size is a strong concern.
- Source: https://learn.microsoft.com/en-us/windows/apps/windows-app-sdk/deploy-unpackaged-apps (docs commit f8dda71, page ms.date 11/18/2026; fetched 2026-12-10). The official page was retitled "Windows App SDK deployment guide for framework-dependent unpackaged apps" (previously "... packaged with external location or unpackaged").

## Related

- [Use the Windows App SDK Runtime (Bootstrapper API)](./use-windows-app-sdk-run-time.md)
- [Tutorial: Bootstrapper API in an Unpackaged App](./tutorial-unpackaged-deployment.md)
- [Deployment Architecture](./deployment-architecture.md)
- [Downloads](./downloads.md)
