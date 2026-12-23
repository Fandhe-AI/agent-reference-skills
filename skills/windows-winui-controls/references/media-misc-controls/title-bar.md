# TitleBar

Provides a simplified way to create a custom app title bar that identifies the app, hosts system caption buttons, and lets the user drag the window.

## Signature / Usage

```xaml
<Window
    ...  >
    <Window.SystemBackdrop>
        <MicaBackdrop Kind="Base"/>
    </Window.SystemBackdrop>

    <Grid>
        <Grid.RowDefinitions>
            <RowDefinition Height="Auto" />
            <RowDefinition Height="*" />
        </Grid.RowDefinitions>

        <TitleBar x:Name="SimpleTitleBar"
                  Title="My App">
            <TitleBar.IconSource>
                <FontIconSource Glyph="&#xF4AA;"/>
            </TitleBar.IconSource>
        </TitleBar>

        <!-- App content -->
        <Frame x:Name="RootFrame" Grid.Row="1"/>
    </Grid>
</Window>
```

```csharp
public MainWindow()
{
    this.InitializeComponent();

    // Hides the default system title bar.
    ExtendsContentIntoTitleBar = true;
    // Replace system title bar with the WinUI TitleBar control.
    SetTitleBar(SimpleTitleBar);
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| Title / Subtitle | string | Primary and secondary text shown in the title bar. |
| IconSource | IconSource | App icon shown in the title bar. |
| LeftHeader / Content / RightHeader | object | Slots for custom content (e.g. `AutoSuggestBox`, `PersonPicture`). |
| IsBackButtonVisible / IsBackButtonEnabled / BackRequested | bool / bool / event | Built-in back button for navigation. The official `NavigationView` example binds `IsBackButtonVisible` to `Frame.CanGoBack`, so the button shows only when the frame can navigate back. |
| IsPaneToggleButtonVisible / PaneToggleRequested | bool / event | Pane-toggle button, intended for use with `NavigationView`. |
| TitleBar.IsDragRegion (attached) | bool? | Windows App SDK 2.1.3+. `null` (unset): the control decides (interactive controls clickable, others draggable). `True`: draggable even if interactive. `False`: clickable. Set on a panel, it applies to the children. |
| AutoRefreshDragRegions | bool | Windows App SDK 2.1.3+. Default `False`. When `True`, drag regions are recomputed after every layout pass; can affect performance. |
| RecomputeDragRegions() | method | Windows App SDK 2.1.3+. Call after adding, removing, or resizing title bar content at run time. |
| SetIsDragRegion / GetIsDragRegion / IsDragRegionProperty | method / method / DependencyProperty | Code access to `IsDragRegion`; `GetIsDragRegion` returns `null` when unset. Reset with `ClearValue(TitleBar.IsDragRegionProperty)`. |

Override the drag behavior of an element (make a group clickable as a whole):

```xaml
<StackPanel Orientation="Horizontal" Spacing="8" TitleBar.IsDragRegion="False">
    <ComboBox PlaceholderText="Font" />
    <ComboBox PlaceholderText="Size" />
    <ToggleButton Content="Bold" />
</StackPanel>
```

### Integration with NavigationView

Fluent Design guidance recommends placing the back and pane-toggle buttons in the title bar when a custom title bar is used. Hide both buttons on `NavigationView` and use the ones on `TitleBar`:

```xaml
<Grid>
    <Grid.RowDefinitions>
        <RowDefinition Height="Auto" />
        <RowDefinition Height="*" />
    </Grid.RowDefinitions>

    <TitleBar Title="My App"
              IsBackButtonVisible="{x:Bind RootFrame.CanGoBack, Mode=OneWay}"
              BackRequested="TitleBar_BackRequested"
              IsPaneToggleButtonVisible="True"
              PaneToggleRequested="TitleBar_PaneToggleRequested">
    </TitleBar>

    <NavigationView x:Name="RootNavigationView" Grid.Row="1"
                    IsBackButtonVisible="Collapsed"
                    IsPaneToggleButtonVisible="False">
        <Frame x:Name="RootFrame" />
    </NavigationView>
</Grid>
```

```csharp
private void TitleBar_BackRequested(TitleBar sender, object args)
{
    if (RootFrame.CanGoBack)
    {
        RootFrame.GoBack();
    }
}

private void TitleBar_PaneToggleRequested(TitleBar sender, object args)
{
    RootNavigationView.IsPaneOpen = !RootNavigationView.IsPaneOpen;
}
```

## Notes

- Windows App SDK 2.1.3 (released 2026-05-21): the control walks the content tree and excludes only interactive controls (buttons, text boxes, combo boxes) from the drag region. Empty space and non-interactive elements such as `TextBlock` are draggable by default; earlier versions let empty space in the content area block window dragging. This is the runtime compatibility change `TitleBar_ContentDragRegions`, which can be turned off with `RuntimeCompatibilityOptions.DisabledChanges`. Sources: [Title bar - Customize drag regions](https://learn.microsoft.com/en-us/windows/apps/develop/ui/controls/title-bar#customize-drag-regions), [Windows App SDK 2.0 release notes - 2.1.3](https://learn.microsoft.com/en-us/windows/apps/windows-app-sdk/release-notes/windows-app-sdk-2-0#version-213), [TitleBar API](https://learn.microsoft.com/en-us/windows/windows-app-sdk/api/winrt/microsoft.ui.xaml.controls.titlebar?view=windows-app-sdk-2.0).
- The control updates drag regions when content is set or replaced, loads, the title bar resizes, or `IsDragRegion` changes. Drag regions affect pointer input only, not keyboard focus or UI Automation.
- Set `IsDragRegion` on the smallest element that needs it.
- Package: `Microsoft.UI.Xaml.Controls.TitleBar` (WinUI 3). System caption buttons themselves are not part of this control — space is reserved for them but their behavior/customization comes from `Microsoft.UI.Windowing.AppWindowTitleBar`. Distinct from `System.Windows.Window` chrome (WPF) and Android/Apple window title bars.
- Requires `Window.ExtendsContentIntoTitleBar = true` and `Window.SetTitleBar(titleBarElement)` to replace the default system title bar.
- Can be styled with Mica theming and integrated with `NavigationView` (see Integration with NavigationView above).
- Layout mirrors when `FlowDirection` is `RightToLeft`.
- `AppWindowTitleBar` customization is covered by the `windows-app-sdk` skill.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/ui/controls/title-bar (page ms.date 12/18/2026; fetched 2026-12-23).

### Caption button theme

- The XAML `TitleBar` control and the system caption buttons have separate theming settings. Changing the XAML theme through `RequestedTheme` doesn't necessarily update the caption buttons.
- Choose the caption-button theme with `AppWindowTitleBar.PreferredTheme` (`TitleBarTheme`: `Legacy` (default), `UseDefaultAppMode`, `Light`, `Dark`). Match the resolved theme of the window's root element and keep it in sync when `ActualThemeChanged` occurs. Resolve `RequestedTheme="Default"` through the root element's `ActualTheme` rather than treating it as light or dark.
- Check both app themes without changing the Windows theme. Verify caption-button legibility in active, inactive, hover, pressed, and Contrast theme states.
- Source: https://learn.microsoft.com/en-us/windows/windows-app-sdk/api/winrt/microsoft.ui.windowing.appwindowtitlebar.preferredtheme (fetched 2026-12-23).

## Related

- [NavigationView](../navigation-controls/navigationview.md)
- [PersonPicture](./person-picture.md)
- [MediaPlayerElement](./media-player-element.md)
