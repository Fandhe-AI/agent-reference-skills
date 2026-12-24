# Events and routed events overview

Events wire XAML-defined UI elements to code-behind handlers, either declaratively (`Click="Handler"` in XAML) or imperatively (`+=` in code). A *routed event* is a subset of events on `UIElement` (mostly input events) that bubble from the source element up through its parent chain, so ancestors can handle events raised on descendants without attaching a handler to every element.

## Signature / Usage

```xaml
<Button x:Name="showUpdatesButton"
  Content="{Binding ShowUpdatesText}"
  Click="ShowUpdatesButton_Click"/>
```

```csharp
private void ShowUpdatesButton_Click (object sender, RoutedEventArgs e)
{
    Button b = sender as Button;
    //more logic to do here...
}
```

Add handlers in code, for example when the page is loaded:

```csharp
void LayoutRoot_Loaded(object sender, RoutedEventArgs e)
{
    textBlock1.PointerEntered += textBlock1_PointerEntered;
    textBlock1.PointerExited += textBlock1_PointerExited;
}
```

Remove a handler:

```csharp
textBlock1.PointerEntered -= textBlock1_PointerEntered;
```

Register a handler that is also invoked for events already marked as handled:

Snippet taken from https://learn.microsoft.com/en-us/windows/windows-app-sdk/api/winrt/microsoft.ui.xaml.uielement.addhandler?view=windows-app-sdk-2.0

```csharp
private void pageRoot_Tapped(object sender, TappedRoutedEventArgs e)
{
    //implementation
}
private void pageRoot_Loaded_1(object sender, RoutedEventArgs e)
{
    this.AddHandler(UIElement.TappedEvent, new TappedEventHandler(pageRoot_Tapped), true);
}
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `RoutedEventArgs.OriginalSource` | object | The element that originally raised the event, constant along the whole bubble route (unlike `sender`, which is the element the current handler is attached to). |
| `PointerRoutedEventArgs.Handled` / `KeyRoutedEventArgs.Handled` / `DragEventArgs.Handled` | `bool` | Setting `true` stops the event from reaching most subsequent handlers further up the route. Not all routed events have a `Handled` property (e.g. `GotFocus`/`LostFocus` always bubble to the root). |
| `UIElement.AddHandler(RoutedEvent, handler, handledEventsToo)` | method | Attaches a handler that is invoked even for events already marked `Handled` by an earlier handler. Requires the event's static `*Event` identifier (e.g. `UIElement.PointerPressedEvent`). |
| `IsHitTestVisible` | bool (read/write) | Settable in XAML (`<uiElement IsHitTestVisible="bool"/>`) or code; default `true`. Per the conceptual overview, returns `true` only if `Visibility == Visible`, `Background`/`Fill` is non-null, the control is enabled, and it has non-zero actual size; determines whether an element can be an input event source. |

## Notes

- Most routed events bubble only (child → parent). A small number of `Preview*` events (e.g. `PreviewKeyDown`, `PreviewKeyUp`) do use a genuine tunneling routing strategy (parent → child, ahead of the bubbling pass) — `PreviewKeyDown`'s corresponding bubbling event is `KeyDown` — but this tunnel/bubble pairing exists only for that small set, not for every event as in WPF.
- Custom routed events cannot be declared — routed events are limited to the fixed set defined on `UIElement` (`PointerPressed`, `KeyDown`, `Tapped`, `GotFocus`, `DragOver`, etc.). Define a plain CLR/WinRT event instead for custom control notifications.
- Events raised from a `Popup` or `ToolTip` do not route through the main visual tree — attach handlers to elements inside the `Popup`/`ToolTip` content, not to the `Popup`/`ToolTip` itself.
- Controls can internally mark input events handled (e.g. `Button` handles `PointerPressed` to raise `Click`); override the relevant `On*` method (e.g. `Control.OnKeyDown`) to change that behavior in a derived control.
- WinUI 3 / UWP: `Microsoft.UI.Xaml.RoutedEventArgs` / `Windows.UI.Xaml.RoutedEventArgs`. This is a different, much smaller routed-event model than WPF's `System.Windows.RoutedEvent` (which supports `RoutingStrategy.Bubble`/`Tunnel`/`Direct`, custom routed events via `EventManager.RegisterRoutedEvent`, and `EventSetter`/`EventTrigger`) — see `wpf-routed-events.md` in windows-interop-modernize for the WPF model. WinForms events (e.g. `Control.Click`) are plain CLR events with no routing.
- The code examples are kept as published. The page does not define `ShowUpdatesText`: provide it as a property on the button's `DataContext`, or replace the binding with literal text such as `Content="Click me"`; otherwise the button has no content. `textBlock1` stands for an element in your XAML that has that `x:Name`. `LayoutRoot_Loaded` and `pageRoot_Loaded_1` are `Loaded` event handlers: attach them in XAML, for example `Loaded="LayoutRoot_Loaded"` on the root panel and `Loaded="pageRoot_Loaded_1"` on the page.
- Visual Studio doesn't provide a XAML Designer for WinUI 3. Define the UI in XAML using Visual Studio or another text editor, attach event handlers by adding event attributes to UI elements, and use XAML Hot Reload and Live Visual Tree to inspect and adjust the running app (see [XAML runtime design tools](https://learn.microsoft.com/en-us/windows/apps/develop/ui/xaml-runtime-design-tools)).
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/platform/xaml/events-and-routed-events-overview (page updated 2026-11-13; fetched 2026-12-24)
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/ui/xaml-runtime-design-tools (fetched 2026-12-24)
- Source: https://learn.microsoft.com/en-us/windows/windows-app-sdk/api/winrt/microsoft.ui.xaml.uielement.addhandler?view=windows-app-sdk-2.0 (fetched 2026-12-24)

## Related

- [x:Bind markup extension](./x-bind-markup-extension.md)
- [Attached properties overview](./attached-properties-overview.md)
