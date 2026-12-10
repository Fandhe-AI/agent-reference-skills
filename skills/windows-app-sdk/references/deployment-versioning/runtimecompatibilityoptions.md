# RuntimeCompatibilityOptions and DeploymentInitializeOptions

`RuntimeCompatibilityOptions` lets an app pin the Windows App SDK runtime to a specific servicing patch level, or temporarily disable specific behavior changes shipped in a servicing release, without switching away from framework-dependent deployment. `DeploymentInitializeOptions` configures the separate `DeploymentManager.Initialize` call.

## Signature / Usage

```csharp
using Microsoft.Windows.ApplicationModel.WindowsAppRuntime;

void ApplyRuntimeCompatibilityOptions()
{
    var compatibilityOptions = new RuntimeCompatibilityOptions();
    compatibilityOptions.PatchLevel1 = new WindowsAppRuntimeVersion(1, 7, 3);
    compatibilityOptions.PatchLevel2 = new WindowsAppRuntimeVersion(1, 8, 2);
    compatibilityOptions.DisabledChanges.Add(RuntimeCompatibilityChange.SampleApiCrashFix);
    compatibilityOptions.Apply();
}
```

```xml
<!-- Equivalent, set in the project file instead of calling the API directly -->
<PropertyGroup>
  <WindowsAppSDKRuntimePatchLevel1>1.7.3</WindowsAppSDKRuntimePatchLevel1>
  <WindowsAppSDKRuntimePatchLevel2>1.8.2</WindowsAppSDKRuntimePatchLevel2>
  <WindowsAppSDKDisabledChanges>SampleApiCrashFix, OtherSampleApiCrashFix</WindowsAppSDKDisabledChanges>
</PropertyGroup>
```

## Options / Props

| Member | Type | Description |
|---|---|---|
| `RuntimeCompatibilityOptions()` | constructor | Creates a new, default `RuntimeCompatibilityOptions` object. |
| `PatchLevel1` / `PatchLevel2` | `WindowsAppRuntimeVersion` | Optional patch level(s) to use when the runtime's major.minor version matches. `PatchLevel2` is a convenience for apps mid-transition between two Windows App SDK versions; setting both to the same major.minor version errors on `Apply()`. |
| `DisabledChanges` | `IList<RuntimeCompatibilityChange>` | Optional list of specific servicing changes to disable; see Notes. |
| `Apply()` | method | Applies the compatibility options to the runtime. Must be called early in the process, before any other Windows App SDK API, or right after runtime initialization. |
| `WindowsAppSDKRuntimePatchLevel1` / `2` | MSBuild property | Project-file equivalent of `PatchLevel1`/`PatchLevel2`, applied automatically at the correct time. |
| `WindowsAppSDKDisabledChanges` | MSBuild property | Comma-separated list of `RuntimeCompatibilityChange` names, project-file equivalent of `DisabledChanges`. |
| `DeploymentInitializeOptions()` | constructor | Creates a new instance, passed to `DeploymentManager.Initialize(DeploymentInitializeOptions)`. |
| `DeploymentInitializeOptions.ForceDeployment` | `bool` | Whether the Windows App SDK *Main*/*Singleton* package processes are shut down forcibly if in use, when registering packages. |
| `DeploymentInitializeOptions.OnErrorShowUI` | `bool` | Whether UI is displayed if an error occurs during initialization. |

## Notes

- Namespace: `Microsoft.Windows.ApplicationModel.WindowsAppRuntime`. `RuntimeCompatibilityOptions` (and the `RuntimeCompatibilityChange` enum) is available starting Windows App SDK 1.7 and continuing in the 2.x line (docs moniker range `windows-app-sdk-1.7` .. `windows-app-sdk-2.0`; the `2.0` moniker is the docs' default and covers the 2.x releases, latest stable 2.7.2). `DeploymentInitializeOptions` is available starting Windows App SDK 1.1 through the 2.x line (moniker range `windows-app-sdk-1.1` .. `windows-app-sdk-2.0`) — an independently versioned, unrelated type that happens to share this page's topic.
- By default all servicing changes are enabled and the runtime uses the latest patch level; `RuntimeCompatibilityOptions` is set-only (it configures behavior, it cannot be queried back).
- If no `PatchLevel1`/`PatchLevel2` is specified, or neither matches the runtime's major.minor version, the runtime uses the latest patch level (i.e. behaves as if the API weren't used).
- `RuntimeCompatibilityChange` is a large enum (well over 100 named constants, growing with each release, one per fix/behavior change, e.g. `FixRandomUIFreezeInDispatcher`, `DeploymentManager_PackageDowngradeFix`) — `None` (value `0`) is documented "don't use this value". The [Windows App SDK stable channel release notes](https://learn.microsoft.com/windows/apps/windows-app-sdk/stable-channel) name each disableable change per release; look up the specific constant there rather than in this page.
- 2.x additions to `RuntimeCompatibilityChange` (each documented in the stable release notes with its compatibility ID): `TitleBar_ContentDragRegions` (2.1.3, `TitleBar` drag-region behavior), `ApplicationData_GetForUnpackaged_LocalSettings` (2.3.1, `ApplicationData.GetForUnpackaged().LocalSettings()` registry path fix), `XamlSettings_OptionalChangesApi` (2.3.1, `XamlOptionalChanges` API), `StoragePickers_RestoreFocusAfterDialogCloses` (2.4.0, `FileOpenPicker` / `FileSavePicker` / `FolderPicker` restore the app window's keyboard focus after the dialog closes). 2.6.4 added further disableable fixes (2.6.4 release notes): `AppLifecycle_GetInstancesProcessHandleFix` (`AppInstance.GetInstances` failing with `E_INVALIDARG`), `AppNotification_AppInstance_FixStackOverflowCrash` (crash in some `AppNotificationManager` / `AppInstance` calls), `VersionInfo_MissingInsightsResourceDll` (self-contained apps failing to load `Microsoft.WindowsAppRuntime.Insights.Resource.dll`), `LanguageModel_RemoveLimitedAccessFeatureRequirement` (Language Model APIs no longer require the Limited Access Feature unlock). The 2.6.5 release notes list its fixes as `RuntimeCompatibilityChange: N/A`. 2.7.0 added further disableable changes (2.7.0 release notes): `LanguageModel_LowRankAdapterCompatibility` (LoRA adapter compatibility status, Language Model name/version properties), `LanguageModel_ResourceContentionErrors` (`LanguageModelResponseStatus.InsufficientVideoRam` / `BlockedByGameMode`), `LanguageModelGpuSupport` (LanguageModel on devices with a compatible GPU), `InputPointerSource_SystemEngineDPIOffset` (input offset in DPI-aware apps with `CompositionEngineType.System`), `WinUI_TextCursorIndicatorForEmptyTextControl` (Text Cursor Indicator for an empty `TextBox` / `RichEditBox`), `Xaml_OptimizeApplyStylesApplyTemplate` (`ContentDialog` entrance animations and `MenuFlyout` tooltips with `XamlChangeId.OptimizeApplyStyles`), `Window_DispatcherQueueAfterXamlShutdown` (crash reading `Window.DispatcherQueue` from a background thread after XAML shutdown), `LanguageModel_StreamingAndHostExitRecovery` (`LanguageModel` streaming crash on session host exit). Its other fixes (ARM64EC `TransformPoint` start-up failure, `ScrollBar` template first-chance exceptions) are listed as `N/A`; 2.7.2 only updates the Windows ML dependency and has no compatibility ID. The enum page also lists many other 2.x-era constants (e.g. `AppContentSearchNewAPI_LafCheck`, `WindowsAppRuntime_BaseDirectoryIsolation`).
- Source (2.6.4 / 2.6.5 compatibility IDs): https://learn.microsoft.com/en-us/windows/apps/windows-app-sdk/release-notes/windows-app-sdk-2-0 (fetched 2026-11-14)
- Source (2.7.0 / 2.7.2 compatibility IDs): https://learn.microsoft.com/en-us/windows/apps/windows-app-sdk/release-notes/windows-app-sdk-2-0 (fetched 2026-12-10; docs commit 4948516)
- `DeploymentInitializeOptions` is the type referenced by `DeploymentManager.Initialize(DeploymentInitializeOptions options)`.

## Related

- [RuntimeInfo, ReleaseInfo, and WindowsAppRuntimeVersion](./runtimeinfo.md)
- [DeploymentManager](./deploymentmanager.md)
