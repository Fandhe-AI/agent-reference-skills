# Self-Contained Deployment

Guide for switching a Windows App SDK project from the default framework-dependent deployment to self-contained deployment, bundling the Framework package contents into the app's build output.

## Signature / Usage

```xml
<PropertyGroup>
  <WindowsAppSDKSelfContained>true</WindowsAppSDKSelfContained>
</PropertyGroup>
```

Set this in the app project's main `PropertyGroup` (and in the packaging project's file too, if using a Windows Application Packaging Project rather than single-project MSIX). Reload the project after editing.

## Options / Props

| Property | Description |
|---|---|
| `WindowsAppSDKSelfContained` | `true` to deploy self-contained (Framework package extracted to build output); absent = framework-dependent (default). |
| `WindowsAppSdkUndockedRegFreeWinRTInitialize` | Controls automatic UndockedRegFreeWinRT support, needed for unpackaged self-contained apps running downlevel of Windows 10 1903. Defaults `true` when `WindowsAppSDKSelfContained=true`, `WindowsPackageType=None`, and `OutputType` is `Exe`/`WinExe`. |
| `UseCrtSDKReferenceStaticWarning` | Set `false` in packaged app projects using the hybrid CRT, to suppress the static-CRT-link build warning. |

## Notes

- .NET apps must also be [published as self-contained](https://learn.microsoft.com/en-us/dotnet/core/deploying/) (via publish profile) to be fully self-contained; `dotnet publish` cannot produce a single-file EXE for WinUI 3 — native runtime dependencies stay as separate files.
- C++ apps need the hybrid CRT (import `HybridCRT.props`) to be fully self-contained.
- Packaged self-contained apps: dependencies included as content inside the MSIX; still requires registering the package normally.
- Packaged-with-external-location/unpackaged self-contained apps: dependencies copied next to the `.exe`; xcopy-deployable.
- For packaged, packaged-with-external-location, and unpackaged apps, the app-local Framework binaries don't require a Framework MSIX dependency or Bootstrapper initialization; other initialization (such as registration-free WinRT activation) and API-specific requirements still apply.
- A few features depend on additional MSIX packages or OS functionality, separate from the Framework dependency: push notification scenarios that use the Singleton package need it deployed separately (check `PushNotificationManager.IsSupported`; an unpackaged self-contained app isn't supported by that API, and installing Singleton alone doesn't remove that restriction). App notifications (`AppNotificationManager`) don't require Singleton and work with self-contained deployment, subject to the API's requirements (check `AppNotificationManager.IsSupported`). App Lifecycle supports self-contained deployment, but individual APIs keep packaging/OS restrictions (e.g. packaged apps declare activation registrations in the package manifest rather than calling `ActivationRegistrationManager` registration methods).
- For features that need additional packages: make the functionality optional (call `IsSupported` where available; availability depends on packaging and OS support as well as installed packages), deploy the required MSIX packages as part of app install only for supported configurations (a package doesn't override API-specific restrictions), or avoid the API.
- Library projects should never set `WindowsAppSDKSelfContained` — only app (and packaging) projects. Windows App SDK 2.0 stable also improved error handling for scenarios where `WindowsAppSDKSelfContained` is enabled for class libraries.
- Windows App SDK 2.5.1 adds support for the `windows.diagnosticServiceModule` package-manifest extension. Self-contained .NET MSIX apps can use it to declare diagnostic modules, allowing Windows Error Reporting to load them and collect actionable crash dumps.
- Windows App SDK 2.6.4 fixed self-contained apps failing to load `Microsoft.WindowsAppRuntime.Insights.Resource.dll` when using the `VersionInfo` APIs or registering an `AppNotification` callback (RuntimeCompatibilityChange: `VersionInfo_MissingInsightsResourceDll`).
- Source (app-local Framework binaries, additional package dependencies): https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/self-contained-deploy/deploy-self-contained-apps (docs commit f8dda71, page ms.date 11/18/2026; fetched 2026-12-10)
- Source (2.0 class-library error handling, 2.5.1 diagnosticServiceModule, 2.6.4 Insights.Resource.dll fix): https://learn.microsoft.com/en-us/windows/apps/windows-app-sdk/release-notes/windows-app-sdk-2-0 (fetched 2026-11-14)

## Related

- [Deployment Overview](./deploy-overview.md)
- [Project Properties and Auto-Initializers](./project-properties.md)
