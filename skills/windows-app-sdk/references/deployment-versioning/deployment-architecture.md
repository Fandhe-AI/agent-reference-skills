# Deployment Architecture

High-level architecture of Windows App SDK framework-dependent deployment: the Windows App SDK runtime packages, how apps reference the shared Framework package, and how the MSIX deployment pipeline stages/registers packages.

## Signature / Usage

Framework-dependent apps depend on the Windows App SDK runtime being present on the target machine. Three packaging options:

| App deployment method | Requirements |
|---|---|
| Packaged | Declare the Framework dependency statically in the package manifest. Use the Deployment API when needed to deploy additional Main and Singleton packages. |
| Packaged with external location (sparse package) | Declare the Framework dependency statically with `<PackageDependency>` in `AppxManifest.xml`. Ensure the required runtime packages are installed (runtime installer or direct MSIX install). Bootstrapper initialization isn't required for the static Framework dependency. |
| Unpackaged | Install the required runtime packages with the installer or directly as MSIX packages. Establish the Framework dependency dynamically with the Bootstrapper API (auto-initialization or explicit calls). |

Self-contained deployment is an alternative for all three packaging options: the Framework binaries are carried app-locally, so no Framework MSIX dependency or Bootstrapper initialization is needed for them. Additional feature dependencies are separate.

## Options / Props

| Term | Definition |
|---|---|
| Windows App SDK runtime | The MSIX packages required to use the Windows App SDK: Framework, Main, Singleton, and DDLM. |
| Framework package | Contains binaries used at runtime by framework-dependent apps (most Windows App SDK features). Apps reference it statically through their package manifest or dynamically through Bootstrapper initialization. The app-local Bootstrapper library is distributed separately from the Framework package. Follows Semantic Versioning 2.0.0 after 1.0 (the whole SDK version aligns with SemVer starting with 2.0; package family name tracks the major version). |
| Main package | Contains background tasks that track dynamic dependencies and enable automatic Framework package updates from the Microsoft Store. |
| Singleton package | Contains background tasks/services/app extensions not in the Framework package (e.g. Push Notifications). One long-running process brokered between apps. |
| Dynamic Dependency Lifetime Manager (DDLM) | Keeps the dynamically referenced Framework package in use while an unpackaged app runs, on systems where the Bootstrapper uses DDLM rather than OS-native dynamic dependency lifetime management (supported Windows 11 versions can provide this natively). One DDLM per version+architecture of the Framework package. Static manifest dependencies don't require DDLM initialization. |
| Bootstrapper | App-local library used to locate a compatible installed Framework package and add it dynamically to an unpackaged process's package graph; not needed for a static manifest dependency or app-local self-contained Framework binaries. Ships as `Microsoft.WindowsAppRuntime.Bootstrap.dll` (C++/C#) and `Microsoft.WindowsAppRuntime.Bootstrap.Net.dll` (C# wrapper). |
| Provisioning | Staging packages system-wide so any user can register/use them without repeating per-machine staging. |
| Installer | The `.exe` installer (`WindowsAppRuntimeInstall.exe`) that deploys Framework, Main, Singleton, and DDLM packages. |
| MSIX | Modern installer technology for safe per-user or system-wide app installation. |

### MSIX deployment pipeline

| Stage | Scope | What happens |
|---|---|---|
| Index | Per-machine | Parses the package manifest, records metadata and intended install path. |
| Stage | Per-machine | Creates the package directory, extracts payload, applies ACLs. |
| Register | Per-user | Associates the staged package with a specific user (Start menu entries, file associations, runtime data). |

Staging happens once per machine; registration is per-user, so a package can be enabled/removed for one user without affecting others. `PackageManager` submits Add/Stage/Register/Remove operations to the deployment queue — "install" is informal, not a formal MSIX concept.

## Notes

- Additional requirements: packaged apps need the VCLibs framework package; unpackaged apps need the Visual C++ Redistributable; C# apps need the .NET runtime.
- When a new Framework package version is serviced, all framework-dependent apps get it automatically on relaunch — no redistribution needed. Older versions stay until no longer in use.
- The Singleton package enables push notifications for unpackaged apps and packaged Win32 apps on Windows versions below 20H1.
- Additional feature dependencies are separate from the Framework dependency: for framework-dependent unpackaged apps, app-notification registration with `AppNotificationManager` also requires Singleton even after Framework initialization succeeds; app notifications in self-contained apps don't require Singleton (API-specific requirements still apply).
- Source: https://learn.microsoft.com/en-us/windows/apps/windows-app-sdk/deployment-architecture (docs commit f8dda71, page ms.date 11/18/2026; fetched 2026-12-10)

## Related

- [Deployment Guide for Packaged Apps](./deploy-packaged-apps.md)
- [Deployment Guide for Unpackaged Apps](./deploy-unpackaged-apps.md)
- [Deployment Overview](./deploy-overview.md)
