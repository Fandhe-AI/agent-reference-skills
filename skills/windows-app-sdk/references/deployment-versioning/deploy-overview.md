# Deployment Overview

Decision-level overview of the two Windows App SDK deployment modes — framework-dependent and self-contained — with their trade-offs, initialization guidance, and multi-architecture (x64/ARM64) considerations.

## Signature / Usage

- **Framework-dependent** (default): app depends on the Windows App SDK runtime/Framework package present on the target machine.
- **Self-contained**: app carries the Windows App SDK dependencies with it; no separate runtime install needed.

## Options / Props

| | Framework-dependent | Self-contained |
|---|---|---|
| Advantages | Small deployment (runtime shared); serviceable (auto servicing updates via Framework package) | You control the Windows App SDK version deployed; isolated from other apps; xcopy deployment |
| Disadvantages | Additional install dependency; shared-dependency uninstall risk; compatibility risk from servicing updates | Larger deployment size and slower load/more memory for unpackaged apps; not serviceable (requires app rebuild) |

### Initialize the Windows App SDK

Framework-dependent apps need the Framework package in their process package graph. Packaged apps (including apps packaged with external location) declare it statically in the package manifest; unpackaged apps add it dynamically through Bootstrapper initialization. Self-contained apps carry the Framework binaries app-locally and need neither a Framework MSIX dependency nor Bootstrapper initialization for those binaries. Initialization for additional Main/Singleton functionality is separate.

| App type | Deployment | How to initialize |
|---|---|---|
| Packaged, including packaged with external location | Framework-dependent | Declare a Framework `<PackageDependency>` in `AppxManifest.xml`; Bootstrapper initialization isn't required for that dependency. If the app needs Main/Singleton functionality, call the Deployment API — see deploy-packaged-apps |
| Packaged, including packaged with external location | Self-contained | No Framework package dependency or Bootstrapper initialization necessary for the app-local Framework binaries; check API-specific requirements for other initialization or dependencies |
| Unpackaged | Framework-dependent | Use the Bootstrapper auto-initializer or explicit Bootstrapper calls to add the Framework dependency dynamically — see use-windows-app-sdk-run-time and tutorial-unpackaged-deployment |
| Unpackaged | Self-contained | No Framework package dependency or Bootstrapper initialization necessary; configure `WindowsAppSdkUndockedRegFreeWinRTInitialize` as needed for registration-free WinRT activation |

## Notes

- `PublishSingleFile` (single-file EXE) requires the app to be both unpackaged and self-contained; not supported for packaged or framework-dependent apps.
- Architecture: ship binaries for each target architecture (x64, ARM64). Native ARM64 is recommended over x64 emulation ("Prism") for performance/battery, especially for on-device AI workloads on Copilot+ PCs. Arm64EC allows incremental migration of large C/C++ codebases by mixing x64 and native ARM64 code in one process.
- `dotnet publish -r win-x64 --self-contained true` / `-r win-arm64 --self-contained true` publishes per-architecture self-contained builds.
- Framework-dependent apps packaged with external location or unpackaged can deploy the required runtime packages with an existing installer; that shared installation guidance doesn't mean both options need Bootstrapper initialization (packaged with external location can use a static manifest dependency).
- Source: https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/deploy-overview (docs commit f8dda71, page ms.date 11/18/2026; fetched 2026-12-10)

## Related

- [Deployment Architecture](./deployment-architecture.md)
- [Self-Contained Deployment](./deploy-self-contained-apps.md)
- [Deployment Guide for Packaged Apps](./deploy-packaged-apps.md)
- [Deployment Guide for Unpackaged Apps](./deploy-unpackaged-apps.md)
