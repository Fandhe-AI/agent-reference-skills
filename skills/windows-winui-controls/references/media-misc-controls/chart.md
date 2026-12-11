# Chart

Experimental WinUI 3 control (`Microsoft.UI.Xaml.Controls.Charts.Chart`) that presents Cartesian data as line, area, and bar series. Chart supports configurable axes, legends, data labels, and data markers.

## Signature / Usage

Chart requires theme resources that aren't included in `XamlControlsResources`. In *App.xaml*, merge `XamlChartsResources` into your app resources after `XamlControlsResources`:

```xaml
<Application.Resources>
    <ResourceDictionary>
        <ResourceDictionary.MergedDictionaries>
            <XamlControlsResources xmlns="using:Microsoft.UI.Xaml.Controls" />
            <XamlChartsResources xmlns="using:Microsoft.UI.Xaml.Controls.Charts" />
        </ResourceDictionary.MergedDictionaries>
    </ResourceDictionary>
</Application.Resources>
```

If you don't merge these resources, your app throws a XAML parse exception when it first displays a Chart. The exception message includes `Cannot find a Resource with the Name/Key ChartsControlBackgroundBrush`.

## Options / Props

Important APIs listed by the official guide (namespace `Microsoft.UI.Xaml.Controls.Charts`):

| Name | Description |
|------|-------------|
| `Chart` | The chart control. |
| `LineSeries` | Line series. |
| `AreaSeries` | Area series. |
| `BarSeries` | Bar series. |
| `XamlChartsResources` | Theme resources that must be merged after `XamlControlsResources`. |

## Notes

- **Experimental only.** Available starting in Windows App SDK 2.5.4-experimental; the APIs are marked experimental and might change or be removed in a future release. The docs say not to use them in production apps.
- The official guide says to try the control with the Windows App SDK 2.6.6-experimental package and matching runtime. Starting in 2.6.6-experimental, if `XamlChartsResources` isn't merged when a Chart is created, Chart writes a message that starts with `Chart setup:` to the Visual Studio **Output** window showing the entry to add to *App.xaml*; to see it, debug with native or mixed-mode debugging (in a C# project, select **Enable native code debugging** in the debug launch profile).
- The 2.6.6-experimental release notes add UI Automation support through `ChartAutomationPeer` and chart parts.
- The official guide is an overview only: series, axis, legend, data label, and marker members are in the API reference for the `Microsoft.UI.Xaml.Controls.Charts` namespace and in the WinUI 3 Gallery Chart sample (https://github.com/microsoft/WinUI-Gallery/tree/main/WinUIGallery/Samples/Chart).
- Distinct from the `TableView` and `ItemsView` collection controls in this skill and from charting libraries for other frameworks; this is `Microsoft.UI.Xaml.Controls.Charts` only.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/ui/controls/chart (docs commit in MicrosoftDocs/windows-dev-docs `main`, page ms.date 11/16/2026; fetched 2026-12-10). Release notes: https://learn.microsoft.com/en-us/windows/apps/windows-app-sdk/release-notes/windows-app-sdk-2-0 (fetched 2026-12-10).

## Related

- `TableView` (collections category, `table-view.md`)
- [inkcanvas-inktoolbar.md](./inkcanvas-inktoolbar.md)
