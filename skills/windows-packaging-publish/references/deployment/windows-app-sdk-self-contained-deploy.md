# Windows App SDK: Self-Contained Deployment

Switches a Windows App SDK project from the default framework-dependent model to self-contained, bundling the Windows App SDK runtime with the app instead of requiring it on the target machine.

## Signature / Usage

```xml
<PropertyGroup>
  <WindowsAppSDKSelfContained>true</WindowsAppSDKSelfContained>
</PropertyGroup>
```

## Options / Props

| Setting | Applies to | Description |
| --- | --- | --- |
| `<WindowsAppSDKSelfContained>true</WindowsAppSDKSelfContained>` | App project (and Windows Application Packaging Project, if used) | Extracts the Windows App SDK Framework package contents into the build output and deploys them with the app. Should **not** be set in library projects. |
| .NET self-contained publish | C# apps | Must also [publish as self-contained](https://learn.microsoft.com/en-us/dotnet/core/deploying/#publish-self-contained) to be fully self-contained; `dotnet publish` alone bundles managed assemblies but cannot produce a single-file EXE for WinUI 3 apps (native runtime files stay separate); a single-file EXE is supported only for unpackaged, self-contained apps on Windows App SDK 1.5+ with the required MSBuild properties — see [Unpackage a WinUI App](./unpackage-winui-app.md). |
| Hybrid CRT | C++ apps | Must use the hybrid CRT (import `HybridCRT.props`) to be fully self-contained; packaged apps must also set `<UseCrtSDKReferenceStaticWarning>false</UseCrtSDKReferenceStaticWarning>`. |
| `WindowsAppSdkUndockedRegFreeWinRTInitialize` | Unpackaged self-contained apps | Controls automatic *UndockedRegFreeWinRT* support; defaults to `true` when self-contained, `WindowsPackageType=None`, and `OutputType` is `Exe`/`WinExe`. |

## Notes

- If the app is packaged (MSIX), the Windows App SDK dependencies are bundled inside the MSIX package; deployment still requires registering the package as usual.
- If packaged with external location or unpackaged, the dependencies are copied next to the `.exe` and can be xcopy-deployed or bundled into a custom installer.
- App-local Framework binaries need no Framework MSIX dependency or Bootstrapper initialization in packaged, external-location, or unpackaged apps; other initialization (such as registration-free WinRT activation) and API-specific requirements still apply.
- Push notification scenarios that use the Singleton package require it to be deployed separately; check `PushNotificationManager.IsSupported`. An unpackaged self-contained app is not supported by that API, and installing Singleton alone does not remove the restriction.
- App notifications (`AppNotificationManager`) do not require Singleton and can be used with self-contained deployment, subject to the API's requirements (`AppNotificationManager.IsSupported`).
- App Lifecycle supports self-contained deployment, but individual APIs keep packaging and OS restrictions: for example, packaged apps declare activation registrations in the package manifest instead of calling the `ActivationRegistrationManager` registration methods.
- For features that need additional packages: make the feature optional (`IsSupported`), deploy the MSIX packages with the app only for supported configurations, or do not use the API.
- Source: https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/self-contained-deploy/deploy-self-contained-apps (ms.date 2026-11-18, windows-dev-docs `9faccce`; fetched 2026-12-23).

## Related

- [Windows App SDK deployment architecture](./windows-app-sdk-deployment-architecture.md)
- [.NET deployment models](./dotnet-deployment-models.md)
- [Unpackage a WinUI App](./unpackage-winui-app.md)
