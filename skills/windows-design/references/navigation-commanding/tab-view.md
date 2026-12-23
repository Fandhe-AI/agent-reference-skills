# Tab View

Displays a set of tabs and their respective content, letting users rearrange, close, or open new tabs. Useful for either static settings-style tabs or dynamic document tabs (like a browser).

## Signature / Usage

```xaml
<TabView VerticalAlignment="Stretch"
         AddTabButtonClick="TabView_AddTabButtonClick"
         TabCloseRequested="TabView_TabCloseRequested">
    <TabViewItem Header="Home" IsClosable="False">
        <TabViewItem.IconSource>
            <SymbolIconSource Symbol="Home" />
        </TabViewItem.IconSource>
        <TabViewItem.Content>
            <TextBlock Text="TabView content" Padding="12"/>
        </TabViewItem.Content>
    </TabViewItem>
</TabView>
```

### Data-bound tabs

Bind a data collection to `TabItemsSource` and define each tab with `TabItemTemplate`, instead of declaring each `TabViewItem` in XAML.

Define the data model:

```csharp
public class MyTabItem
{
    public string Title { get; set; }
    public string IconGlyph { get; set; }
    public string Content { get; set; }
}
```

Bind the collection in XAML:

```xaml
<Page
    x:Class="TabViewExample.MainPage"
    xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
    xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"
    xmlns:local="using:TabViewExample">

<TabView TabItemsSource="{x:Bind TabItems}"
         AddTabButtonClick="TabView_AddTabButtonClick"
         TabCloseRequested="TabView_TabCloseRequested"
         CanReorderTabs="False">
        <TabView.TabItemTemplate>
            <DataTemplate x:DataType="local:MyTabItem">
                <TabViewItem Header="{x:Bind Title}" IsClosable="True">
                    <TabViewItem.IconSource>
                        <FontIconSource Glyph="{x:Bind IconGlyph}"/>
                    </TabViewItem.IconSource>
                    <TabViewItem.Content>
                        <StackPanel Padding="12">
                            <TextBlock Text="{x:Bind Content}"
                                       TextWrapping="WrapWholeWords"/>
                        </StackPanel>
                    </TabViewItem.Content>
                </TabViewItem>
            </DataTemplate>
        </TabView.TabItemTemplate>
    </TabView>

</Page>
```

Initialize the collection in your page's code-behind:

```csharp
using System.Collections.ObjectModel;
using Microsoft.UI.Xaml.Controls;

public sealed partial class MainPage : Page
{
    public ObservableCollection<MyTabItem> TabItems { get; } = new()
    {
        new MyTabItem
        {
            Title = "Home",
            IconGlyph = "\uE80F",
            Content = "Welcome to the home tab."
        },
        new MyTabItem
        {
            Title = "Documents",
            IconGlyph = "\uE8A5",
            Content = "Your recent documents appear here."
        },
        new MyTabItem
        {
            Title = "Settings",
            IconGlyph = "\uE713",
            Content = "Configure your preferences."
        }
    };

    public MainPage()
    {
        this.InitializeComponent();
    }
}
```

Close tabs by removing the item from the bound collection:

```csharp
// In your XAML, set: TabCloseRequested="TabView_TabCloseRequested"

private void TabView_TabCloseRequested(TabView sender,
    TabViewTabCloseRequestedEventArgs args)
{
    // args.Item is the data object (MyTabItem) for the tab that was closed.
    TabItems.Remove((MyTabItem)args.Item);
}
```

Add tabs by adding a new item to the bound collection:

```csharp
// In your XAML, set: AddTabButtonClick="TabView_AddTabButtonClick"

private void TabView_AddTabButtonClick(TabView sender, object args)
{
    TabItems.Add(new MyTabItem
    {
        Title = "New Tab",
        IconGlyph = "\uE8A5",
        Content = "This is a new tab."
    });
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| TabItems | collection | The `TabViewItem` objects hosted by the control |
| TabItemsSource | object | Data collection to build tabs from (Windows App SDK 1.0+) |
| TabItemTemplate | DataTemplate | Defines the entire `TabViewItem` (header and body) for data-bound tabs (Windows App SDK 1.0+) |
| TabViewItem.HeaderTemplate | DataTemplate | Defines how the tab header is rendered; use to customize only the header |
| IsAddTabButtonVisible | bool | Set `false` for static tabs to hide the add-tab (+) button |
| CanReorderTabs | bool | Set `false` for static tabs to prevent drag reordering |
| TabWidthMode | TabViewWidthMode | `Equal` (default), `SizeToContent`, or `Compact` |
| CloseButtonOverlayMode | enum | Controls whether unselected tabs show a close button always or only on pointer-over |
| CanTearOutTabs | bool | Enables drag-to-new-window tab tear-out (Windows App SDK 1.6+) |
| TabViewItem.IsClosable | bool | Set `false` to hide the close button and prevent closing |

### Static vs. document tabs

- **Static tabs**: fixed set of pages in a fixed order (e.g. settings). Set `IsAddTabButtonVisible="False"`, `CanReorderTabs="False"`, and `IsClosable="False"` on each item. If there are more than a few static items, consider `NavigationView` instead.
- **Document tabs** (default configuration): users can dynamically open, close, rearrange, and drag tabs between windows, similar to a browser.

### Keyboard shortcuts (recommended)

| Action | Shortcut |
|------|-------------|
| Move focus to next/previous tab | Left/Right arrow keys (trapped inside the tab strip) |
| Select focused tab | Space or Enter |
| Select next/previous tab | Ctrl+Tab / Ctrl+Shift+Tab |
| Close selected tab | Ctrl+F4 (built-in), or Ctrl+W (custom) |
| Open new tab | Ctrl+T (custom) |
| Select tab N (1-8) / last tab | Ctrl+1...Ctrl+8 / Ctrl+9 (custom) |

## Notes

- Package: `Microsoft.UI.Xaml.Controls.TabView` (WinUI 3). Distinct from Ark UI / Chakra UI `Tabs`, Jetpack Compose `TabRow`, and Apple SwiftUI `TabView`.
- With `TabItemTemplate`, the `DataTemplate` must return a `TabViewItem` as its root element; set the header, icon, and content on it.
- With `TabItemsSource`, handle `TabCloseRequested` by removing `args.Item` from the bound collection instead of modifying `TabItems` directly; add tabs by adding items to that collection.
- Use an observable collection such as `ObservableCollection<T>` for the bound data so the `TabView` updates when tabs are added or removed; in the data-bound example, `TabItems` is the page's own collection property, not `TabView.TabItems`.
- `{x:Bind}` defaults to `Mode=OneTime`; if the UI must update when data object properties change at runtime, set `Mode=OneWay` and implement `INotifyPropertyChanged` on the data model class.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/ui/controls/tab-view (retrieved 2026-12-23, windows-dev-docs main 9faccce8e)

## Related

- [Navigation basics](./navigation-basics.md)
- [NavigationView](./navigationview.md)
