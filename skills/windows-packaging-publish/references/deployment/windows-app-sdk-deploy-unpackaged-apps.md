# Windows App SDK: Deploy Framework-Dependent Unpackaged Apps

Deployment guidance for framework-dependent unpackaged desktop apps (WinUI 3, WPF, WinForms, or other) that use the Windows App SDK. Apps packaged with external location (sparse packages) are covered by the packaged apps guide.

## Signature / Usage

```console
:: Deploy the Windows App SDK runtime silently
WindowsAppRuntimeInstall.exe --quiet

:: Force-update and restart any running Windows App SDK processes (1.1+)
WindowsAppRuntimeInstall.exe --force
```

```csharp
// Check whether the runtime is registered for the current user
bool registered = WindowsAppSDKRuntime.IsPackageRegisteredForCurrentUser(
    packageFamilyName, minVersion, architecture, PackageTypes.Framework);
```

## Options / Props

| Option | Description |
| --- | --- |
| Option 1: Installer | Silent `.exe` installer (per-architecture: x64/x86/Arm64) deploys Framework, Main, Singleton, DDLM MSIX packages; can be chained into a custom app setup via `ShellExecute`. |
| Option 2: Install packages directly | Existing setup/MSI installs the MSIX packages itself; check registration via `PackageManager.FindPackagesForUserWithPackageTypes`. |
| System-wide install | Requires elevation + admin rights; calls `ProvisionPackageForAllUsersAsync`; falls back to per-current-user if not possible. |

Installer return codes:

| Return code | Description |
| --- | --- |
| `0x0` | Success |
| `0x80073d06` | One or more packages failed to install |
| `0x80070005` | Not running elevated / insufficient admin privileges |

## Notes

- Experimental/preview Windows App SDK versions require sideloading enabled to install the runtime (Developer mode on Windows 11 at **Settings > Privacy & security > For developers**, or **Sideload apps**/**Developer mode** on Windows 10 1909 and earlier).
- Apps must additionally use the **Bootstrapper API** (automatically or explicitly) to add the Framework package to the process package graph before using Windows App SDK APIs; installing the runtime packages does not by itself add it.
- Additional feature dependencies are separate from the Framework dependency: push notifications can require the Singleton package, and in framework-dependent unpackaged apps, app-notification registration with `AppNotificationManager` also requires Singleton, even after Framework initialization succeeds (app notifications in self-contained apps do not require it).
- Deploy `.winmd` metadata files alongside the app unless disk size is a critical concern; their absence can silently limit or break functionality (e.g. cross-apartment marshaling).
- An enterprise policy may block sideloading/Developer mode settings — in that case, an IT administrator must enable it.
- Source: https://learn.microsoft.com/en-us/windows/apps/windows-app-sdk/deploy-unpackaged-apps (ms.date 2026-11-18, windows-dev-docs `9faccce`; fetched 2026-12-23).

## Related

- [Windows App SDK deployment architecture](./windows-app-sdk-deployment-architecture.md)
- [Use the Windows App SDK bootstrapper API](./windows-app-sdk-bootstrapper-api.md)
- [Windows App SDK deployment guide for framework-dependent packaged apps](./windows-app-sdk-deploy-packaged-apps.md)
- [Sideloading prerequisites](./sideloading-prerequisites.md)
- [Windows App SDK deployment guide for self-contained apps](./windows-app-sdk-self-contained-deploy.md)
