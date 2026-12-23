# Chart

Experimental WinUI 3 control (`Microsoft.UI.Xaml.Controls.Charts.Chart`) that presents Cartesian data as line, area, and bar series. Chart supports configurable axes, legends, data labels, and data markers.

## Signature / Usage

Chart requires theme resources that aren't included in `XamlControlsResources`. In *App.xaml*, merge `XamlChartsResources` into your app resources after `XamlControlsResources`. You can override individual resource keys after the merged dictionaries:

```xaml
<Application.Resources>
    <ResourceDictionary>
        <ResourceDictionary.MergedDictionaries>
            <XamlControlsResources xmlns="using:Microsoft.UI.Xaml.Controls" />
            <XamlChartsResources
                xmlns="using:Microsoft.UI.Xaml.Controls.Charts" />
        </ResourceDictionary.MergedDictionaries>

        <ResourceDictionary.ThemeDictionaries>
            <ResourceDictionary x:Key="Default">
                <SolidColorBrush
                    x:Key="ChartsGridLineMajorBrush"
                    Color="SlateGray" />
                <SolidColorBrush
                    x:Key="ChartsTickLabelBrush"
                    Color="Gainsboro" />
            </ResourceDictionary>
            <ResourceDictionary x:Key="Light">
                <SolidColorBrush
                    x:Key="ChartsGridLineMajorBrush"
                    Color="SlateGray" />
                <SolidColorBrush
                    x:Key="ChartsTickLabelBrush"
                    Color="Black" />
            </ResourceDictionary>
            <ResourceDictionary x:Key="HighContrast">
                <SolidColorBrush
                    x:Key="ChartsGridLineMajorBrush"
                    Color="{ThemeResource SystemColorWindowTextColor}" />
                <SolidColorBrush
                    x:Key="ChartsTickLabelBrush"
                    Color="{ThemeResource SystemColorWindowTextColor}" />
            </ResourceDictionary>
        </ResourceDictionary.ThemeDictionaries>
    </ResourceDictionary>
</Application.Resources>
```

If you don't merge these resources, your app throws a XAML parse exception when it first displays a Chart. The exception message includes `Cannot find a Resource with the Name/Key ChartsControlBackgroundBrush`.

Add the Charts namespace to your page:

```xaml
xmlns:charts="using:Microsoft.UI.Xaml.Controls.Charts"
```

A line chart without explicit axes (the chart creates the required axes):

```xaml
<charts:Chart
    AutomationProperties.Name="Monthly profit chart"
    AutomationProperties.HelpText="Profit rises from 18 in January to 52 in June.">
    <charts:Chart.Data>
        <charts:Samples
            x:Name="Month"
            ItemsSource="{x:Bind Months, Mode=OneTime}" />
        <charts:Samples
            x:Name="Profit"
            ItemsSource="{x:Bind Profits, Mode=OneTime}" />
    </charts:Chart.Data>

    <charts:LineSeries
        Title="Profit"
        XValues="{x:Bind Month, Mode=OneTime}"
        YValues="{x:Bind Profit, Mode=OneTime}" />
</charts:Chart>
```

The collections in your page or view model:

```csharp
public ObservableCollection<string> Months { get; } =
[
    "January",
    "February",
    "March",
    "April",
    "May",
    "June"
];

public ObservableCollection<double> Profits { get; } =
[
    18,
    24,
    29,
    35,
    43,
    52
];
```

## Options / Props

All types below are in the `Microsoft.UI.Xaml.Controls.Charts` namespace.

### Chart

| Name | Type | Description |
|------|------|-------------|
| `Data` | `IObservableVector<Samples>` | `Samples` objects that reference your data collections. |
| `Axes` | `IObservableVector<Axis>` | Explicitly configured axes; optional. |
| `Series` | `IObservableVector<CartesianSeries>` | Line, area, or bar series. Content property. |
| `ShowLegend` | `bool` | Shows the legend. |
| `LegendTitle` | `string` | Title of the legend. |

`Data` and `Axes` use property-element syntax in XAML. A series references `Samples` and axis objects by object identity, not by a string key: use `{x:Bind}` with the object's `x:Name` in XAML, or assign the object in code.

### Data (Samples)

`Samples.ItemsSource` (`object`) points to a collection of numeric, date-time, or string values; `Samples` doesn't store the values. `double[]`, `List<double>`, `ObservableCollection<double>`, `string[]`, and `List<DateTimeOffset>` work without an adapter.

| Data type | X dimension | Y dimension |
|---|---|---|
| Numeric | Supported as numeric category values. | Supported. |
| Date-time | Supported. Use a `DateTimeAxis` to display dates. | Accepted as numeric values, but not typically useful. |
| String | Supported as named categories. | Not supported. |

Use an observable collection when the chart must react to changes. The control observes `IObservableVector<T>` and its non-generic equivalent. Other supported collection interfaces provide the initial data but don't notify the chart of changes, and a source that provides only `IIterable<T>` is read once into a snapshot when it is bound.

```csharp
var readings = new ObservableCollection<double>();
var profit = new Samples { ItemsSource = readings };
series.YValues = profit;

// Appending to the source redraws the chart.
readings.Add(42.0);
```

### Axes

Omit axes to use automatic configuration. Add them to set a numeric range or interval, sort categories, format date-time labels, show ticks or grid lines, apply axis colors, or share one scale across series.

| Slot | Purpose | Supported axis types |
|---|---|---|
| `XAxis` | Categories | `CategoryAxis`, `DateTimeAxis` |
| `YAxis` | Values | `LinearAxis` |

| Member | Owner | Type | Description |
|------|------|------|-------------|
| `SortKey` | `CategoryAxis` | `CategorySortKey` | Category sort key. |
| `SortOrder` | `CategoryAxis` | `SortOrder` | Category sort order. |
| `IntervalType` | `DateTimeAxis` | `DateTimeIntervalType` | Interval of the axis. |
| `LabelFormat` | `DateTimeAxis` | `string` | Format of date-time labels. |
| `Minimum` / `Maximum` | `DateTimeAxis` | `DateTimeOffset?` | Not described in the guide. |
| `Minimum` / `Maximum` | `LinearAxis` | `double?` | Numeric range bounds. |
| `Spacing` | `LinearAxis` | `double?` | Not described in the guide. |
| `Label`, `IsVisible` | all axes | `string`, `bool` | Not described in the guide. |
| `GridLines` | all axes | `GridLines` | Grid lines to show. |
| `ShowTickLabels`, `ShowTickMarks` | all axes | `bool` | Tick labels and tick marks. |
| `TickLabelBrush`, `TickBrush`, `AxisLineBrush`, `GridLineMajorBrush`, `GridLineMinorBrush` | all axes | `Brush` | Axis colors. |

A category axis and a bounded numeric axis with major grid lines:

```xaml
<charts:Chart ShowLegend="True" LegendTitle="Revenue">
    <charts:Chart.Data>
        <charts:Samples
            x:Name="Month"
            ItemsSource="{x:Bind Months, Mode=OneTime}" />
        <charts:Samples
            x:Name="Profit"
            ItemsSource="{x:Bind Profits, Mode=OneTime}" />
    </charts:Chart.Data>

    <charts:Chart.Axes>
        <charts:CategoryAxis
            x:Name="MonthAxis"
            Label="Month" />
        <charts:LinearAxis
            x:Name="ProfitAxis"
            Label="Profit"
            Minimum="0"
            Maximum="100"
            Spacing="25"
            GridLines="Major" />
    </charts:Chart.Axes>

    <charts:LineSeries
        Title="2026"
        XAxis="{x:Bind MonthAxis, Mode=OneTime}"
        YAxis="{x:Bind ProfitAxis, Mode=OneTime}"
        XValues="{x:Bind Month, Mode=OneTime}"
        YValues="{x:Bind Profit, Mode=OneTime}" />
</charts:Chart>
```

A date-time axis created in code:

```csharp
var dates = new Samples { ItemsSource = dailyDates };
var readings = new Samples { ItemsSource = dailyReadings };

var dateAxis = new DateTimeAxis
{
    Label = "Date",
    IntervalType = DateTimeIntervalType.Week,
    LabelFormat = "month day"
};

chart.Data.Add(dates);
chart.Data.Add(readings);
chart.Axes.Add(dateAxis);
chart.Series.Add(new AreaSeries
{
    XAxis = dateAxis,
    XValues = dates,
    YValues = readings
});
```

### Series

`LineSeries`, `AreaSeries`, and `BarSeries` share these members; `Fill` and `Orientation` apply only to the series types named in their rows.

| Member | Type | Description |
|------|------|-------------|
| `Title` | `string` | Series title. |
| `XValues` / `YValues` | `Samples` | Data for the x and y dimensions. |
| `XAxis` / `YAxis` | `CartesianAxis` | Explicit axes; see the slot table above. |
| `Stroke` / `StrokeThickness` | `Brush` / `double` | Stroke color and width. |
| `StrokeDashStyle` | `StrokeDashStyle` | Dash pattern of the stroke. |
| `ShowDataLabels` / `DataLabelBrush` | `bool` / `Brush` | Data labels. |
| `ShowDataMarkers` / `MarkerShape` / `DataMarkerBrush` | `bool` / `MarkerShape` / `Brush` | Data markers. |
| `IsVisible` | `bool` | Series visibility. |
| `Fill` | `Brush` | `AreaSeries` and `BarSeries` only. |
| `Orientation` | `BarOrientation` | `BarSeries` only; horizontal or vertical. |
| `DataLabelOverrides` | `IObservableMap<uint,DataLabelOverride>` | Per-point label overrides, keyed by zero-based index; code-only. |
| `DataMarkerOverrides` | `IObservableMap<uint,DataMarkerOverride>` | Per-point marker overrides, keyed by zero-based index; code-only. |

```xaml
<charts:LineSeries
    Title="Target"
    XValues="{x:Bind Month, Mode=OneTime}"
    YValues="{x:Bind Target, Mode=OneTime}"
    Stroke="Firebrick"
    StrokeThickness="2"
    StrokeDashStyle="Dash"
    ShowDataMarkers="True"
    MarkerShape="Plus"
    DataMarkerBrush="Goldenrod" />
```

Override an individual point:

```csharp
var labelBrush = new SolidColorBrush(Colors.DarkSlateBlue);
var markerBrush = new SolidColorBrush(Colors.Firebrick);

series.DataLabelOverrides[7] =
    new DataLabelOverride("Peak", labelBrush);
series.DataMarkerOverrides[7] =
    new DataMarkerOverride(MarkerShape.Diamond, markerBrush);
```

### Enum values

| Enum | Values |
|------|--------|
| `CategorySortKey` | `Index`, `Value` |
| `SortOrder` | `Ascending`, `Descending` |
| `DateTimeIntervalType` | `Auto`, `Day`, `Week`, `Month`, `Year` |
| `GridLines` | `None`, `Major`, `Minor` |
| `BarOrientation` | `Horizontal`, `Vertical` |
| `StrokeDashStyle` | `Solid`, `Dash`, `Dot`, `DashDot`, `DashDotDot` |
| `MarkerShape` | `None`, `Square`, `Diamond`, `Triangle`, `X`, `Asterisk`, `ShortDash`, `LongDash`, `Circle`, `Plus` |

## Notes

- **Experimental only.** Available starting in Windows App SDK 2.5.4-experimental; the APIs are marked experimental and might change or be removed in a future release. Don't use them in production apps.
- The official guide says to try the control with the Windows App SDK 2.6.6-experimental package and matching runtime. Starting in 2.6.6-experimental, if `XamlChartsResources` isn't merged when a Chart is created, Chart writes a message that starts with `Chart setup:` to the Visual Studio **Output** window showing the entry to add to *App.xaml*; to see it, debug with native or mixed-mode debugging (in a C# project, select **Enable native code debugging** in the debug launch profile).
- Use x and y collections of equal length. Unavailable numeric entries are treated as missing values: line and bar series don't plot those points, and an area series plots a missing y value as zero. If the chart can't use an assigned collection, the assignment doesn't throw; the dimension remains unbound and a diagnostic goes to the debug output.
- An axis belongs to one chart at a time. A shared axis must serve the same data dimension and physical layout for each series that uses it. Assigning an incompatible axis, or removing an axis that a series still references, is rejected.
- A stroke, fill, or marker brush left unset uses a color from the chart palette; data labels inherit `Chart.Foreground`. The renderer reads a single color from each brush, so use `SolidColorBrush` (gradients, images, and opacity masks aren't rendered in the plot).
- `Chart.Foreground` colors legend text, legend titles, axis titles, and data labels. Tick labels use the axis `TickLabelBrush` or the `ChartsTickLabelBrush` theme resource.
- Point indices in the override maps aren't renumbered when data is inserted or removed; update the maps when collection changes shift the data.
- Axis brush colors don't refresh automatically when `ActualTheme` changes or when you change an existing `SolidColorBrush.Color` in place. For runtime theme changes, use explicit axes and assign new `SolidColorBrush` instances to their tick-label and grid-line brush properties, including high contrast.
- Accessibility: set `AutomationProperties.Name` and `AutomationProperties.HelpText` with a concise summary, provide exact values in an accessible table, list, or text near the chart, and don't rely on color alone to distinguish series. The control has no chart-specific keyboard interaction.
- The official sources disagree on UI Automation. The guide (ms.date 12/16/2026) says the control doesn't expose plotted series, axes, legends, or data points as separate automation elements; the 2.6.6-experimental release notes say Chart adds UI Automation support through `ChartAutomationPeer` and chart parts. Check the behavior with the package you target.
- For C++/WinRT, use an observable WinRT vector (`single_threaded_observable_vector`) to receive live updates.
- WinUI 3 Gallery Chart sample: https://github.com/microsoft/WinUI-Gallery/tree/main/WinUIGallery/Samples/Chart
- Distinct from the `TableView` and `ItemsView` collection controls in this skill and from charting libraries for other frameworks; this is `Microsoft.UI.Xaml.Controls.Charts` only.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/ui/controls/chart (page ms.date 12/16/2026; fetched 2026-12-23).
- Source (member types and enum values): https://learn.microsoft.com/en-us/windows/windows-app-sdk/api/winrt/microsoft.ui.xaml.controls.charts?view=windows-app-sdk-2.0-experimental (fetched 2026-12-23).
- Source (release notes): https://learn.microsoft.com/en-us/windows/apps/windows-app-sdk/release-notes/windows-app-sdk-2-0?pivots=experimental#version-26-experimental-266-experimental (fetched 2026-12-23).

## Related

- `TableView` (collections category, `table-view.md`)
- [inkcanvas-inktoolbar.md](./inkcanvas-inktoolbar.md)
