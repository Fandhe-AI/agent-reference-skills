# Implement a widget provider

Guide for implementing a Windows widget provider as a packaged Win32 app, in either C# or C++/WinRT, and testing/debugging it once deployed.

## Signature / Usage

```csharp
// WidgetProvider.cs

public void CreateWidget(WidgetContext widgetContext)
{
    var widgetId = widgetContext.Id; // To save RPC calls
    var widgetName = widgetContext.DefinitionId;
    CompactWidgetInfo runningWidgetInfo = new CompactWidgetInfo() { widgetId = widgetId, widgetName = widgetName };
    RunningWidgets[widgetId] = runningWidgetInfo;


    // Update the widget
    UpdateWidget(runningWidgetInfo);
}
```

```csharp
// WidgetProvider.cs

void UpdateWidget(CompactWidgetInfo localWidgetInfo)
{
    WidgetUpdateRequestOptions updateOptions = new WidgetUpdateRequestOptions(localWidgetInfo.widgetId);

    string? templateJson = null;
    if (localWidgetInfo.widgetName == "Weather_Widget")
    {
        templateJson = weatherWidgetTemplate.ToString();
    }
    else if (localWidgetInfo.widgetName == "Counting_Widget")
    {
        templateJson = countWidgetTemplate.ToString();
    }

    string? dataJson = null;
    if (localWidgetInfo.widgetName == "Weather_Widget")
    {
        dataJson = "{}";
    }
    else if (localWidgetInfo.widgetName == "Counting_Widget")
    {
        dataJson = "{ \"count\": " + localWidgetInfo.customState.ToString() + " }";
    }

    updateOptions.Template = templateJson;
    updateOptions.Data = dataJson;
    updateOptions.IsPlaceholderContent = localWidgetInfo.widgetName == "Weather_Widget";
    // You can store some custom state in the widget service that you will be able to query at any time.
    updateOptions.CustomState= localWidgetInfo.customState.ToString();
    WidgetManager.GetDefault().UpdateWidget(updateOptions);
}
```

```csharp
// WidgetProvider.cs

public WidgetProvider()
{
    var runningWidgets = WidgetManager.GetDefault().GetWidgetInfos();

    foreach (var widgetInfo in runningWidgets)
    {
        var widgetContext = widgetInfo.WidgetContext;
        var widgetId = widgetContext.Id;
        var widgetName = widgetContext.DefinitionId;
        var customState = widgetInfo.CustomState;
        if (!RunningWidgets.ContainsKey(widgetId))
        {
            CompactWidgetInfo runningWidgetInfo = new CompactWidgetInfo() { widgetId = widgetId, widgetName = widgetName };
            if (!string.IsNullOrEmpty(customState))
            {
                if (int.TryParse(customState, out int count))
                {
                    runningWidgetInfo.customState = count;
                }
                else
                {
                    Console.Error.WriteLine($"Invalid saved count for widget {widgetId}; resetting to 0.");
                }
            }
            RunningWidgets[widgetId] = runningWidgetInfo;
        }
    }
}
```

## Options / Props

| Step | Description |
|------|-------------|
| Implement `IWidgetProvider` | Handle `CreateWidget`, `DeleteWidget`, `OnActionInvoked`, `OnWidgetContextChanged`, `Activate`, `Deactivate`. |
| Register a COM class factory | C#: implement `IClassFactory` manually and call `CoRegisterClassObject`. C++/WinRT: implement the factory with `winrt::implements<..., IClassFactory, winrt::no_module_lock>` and call `CoRegisterClassObject`. Widget providers must run as an out-of-process COM server. |
| Generate a CLSID | Create a GUID (Visual Studio **Tools > Create GUID**) used both for COM registration and the manifest `CreateInstance ClassId`. |
| Package the app | Add an MSIX packaging project, reference the Windows App SDK NuGet package, and add `com:Extension` (ComServer) plus `uap3:Extension` (widget provider) declarations to `Package.appxmanifest`. See widget-provider-manifest. |
| Deploy and test | Build, deploy the packaging project, open the **Widgets Board**, select **Add widgets**, and pin the widget to test it. |
| Debug | Attach: **Debug > Attach to process**, filter for the provider exe. Auto-attach: **Debug > Other Debug Targets > Debug Installed App Package**, select the package, check **Do not launch, but debug my code when it starts**, click **Attach**. |
| Widget customization (SDK 1.4+) | Implement `IWidgetProvider2.OnCustomizationRequested`, set `IsCustomizable="true"` in the manifest `Definition`, and send a customization JSON template from `UpdateWidget` while a per-widget "in customization" flag is set. |

## Notes

- Only packaged apps can currently register as widget providers; unpackaged/plain Win32 exes are not supported.
- The widget host activates the provider on demand via `CoCreateInstance` (recommended `CreateInstance` activation) or via command-line `ActivateApplication`; provider process lifetime is independent of individual widgets' lifetimes.
- On provider startup, call `WidgetManager.GetDefault().GetWidgetInfos()` to recover state for widgets that were already pinned before the process (re)started.
- C++/WinRT implementation follows the same `IWidgetProvider` callback structure as C#; the primary differences are the class-factory implementation (`winrt::implements`) and language syntax. See "Implement a widget provider in a win32 app (C++/WinRT)" on Microsoft Learn for the full C++ listing.
- The walkthrough uses Microsoft.WindowsAppSDK 2.5.1; this is the version it was written with, not the minimum version that introduced widget APIs.
- `IsPlaceholderContent` (Windows App SDK 1.6.6+): set `true` for content that isn't yet personalized or actionable, and `false` when you supply personalized content. The host may prioritize widgets with customized content.
- Waiting for the last widget to be deleted before exiting is a simplified lifetime policy of the example, not a requirement of `IWidgetProvider`. The host can activate and release a provider while widgets remain pinned: manage the COM server's lifetime independently, restore saved widget state on startup, and synchronize access to shared state if callbacks run concurrently.
- Test in the Widgets Board (the Designer can't): every size declared in the manifest, each `Action.Execute` with an authenticated user context (with a fallback otherwise), restore from custom state after restarting the provider process, and `DeleteWidget` on unpin.
- A C# console provider can open a terminal window on each COM activation; set `OutputType` to `WinExe` before validating the final user experience or publishing.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/widgets/implement-widget-provider-cs (docs commit 9faccce, page ms.date 12/03/2026; fetched 2026-12-23)
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/widgets/implement-widget-provider-win32 (docs commit 9faccce, page ms.date 10/23/2026; fetched 2026-12-23)

## Related

- [IWidgetProvider](./iwidgetprovider.md)
- [IWidgetProvider2](./iwidgetprovider2.md)
- [widget-provider-manifest](./widget-provider-manifest.md)
- [widgets-create-a-template](./widgets-create-a-template.md)
