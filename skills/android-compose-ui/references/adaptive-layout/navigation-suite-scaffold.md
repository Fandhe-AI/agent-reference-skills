# NavigationSuiteScaffold

Scaffold that automatically swaps between a navigation bar and a navigation rail based on the current window size class and posture, wrapping the app's main content. A navigation drawer is shown only when `NavigationSuiteType.NavigationDrawer` is passed explicitly.

## Signature / Usage

```kotlin
@Composable
public fun NavigationSuiteScaffold(
    navigationItems: @Composable () -> Unit,
    modifier: Modifier = Modifier,
    navigationSuiteType: NavigationSuiteType =
        NavigationSuiteScaffoldDefaults.navigationSuiteType(WindowAdaptiveInfoDefault),
    navigationSuiteColors: NavigationSuiteColors = NavigationSuiteDefaults.colors(),
    containerColor: Color = NavigationSuiteScaffoldDefaults.containerColor,
    contentColor: Color = NavigationSuiteScaffoldDefaults.contentColor,
    state: NavigationSuiteScaffoldState = rememberNavigationSuiteScaffoldState(),
    navigationItemVerticalArrangement: Arrangement.Vertical = NavigationSuiteDefaults.verticalArrangement,
    primaryActionContent: @Composable (() -> Unit) = {},
    primaryActionContentHorizontalAlignment: Alignment.Horizontal =
        NavigationSuiteScaffoldDefaults.primaryActionContentAlignment,
    content: @Composable () -> Unit,
)

// Item composable used inside navigationItems
@Composable
public fun NavigationSuiteItem(
    selected: Boolean,
    onClick: () -> Unit,
    icon: @Composable () -> Unit,
    label: @Composable (() -> Unit)?,
    modifier: Modifier = Modifier,
    navigationSuiteType: NavigationSuiteType =
        NavigationSuiteScaffoldDefaults.navigationSuiteType(WindowAdaptiveInfoDefault),
    enabled: Boolean = true,
    badge: @Composable (() -> Unit)? = null,
    colors: NavigationItemColors? = null,
    interactionSource: MutableInteractionSource? = null,
)

@Composable
public fun NavigationSuiteScaffold(
    navigationSuiteItems: NavigationSuiteScope.() -> Unit,
    modifier: Modifier = Modifier,
    layoutType: NavigationSuiteType =
        NavigationSuiteScaffoldDefaults.calculateFromAdaptiveInfo(WindowAdaptiveInfoDefault),
    navigationSuiteColors: NavigationSuiteColors = NavigationSuiteDefaults.colors(),
    containerColor: Color = NavigationSuiteScaffoldDefaults.containerColor,
    contentColor: Color = NavigationSuiteScaffoldDefaults.contentColor,
    state: NavigationSuiteScaffoldState = rememberNavigationSuiteScaffoldState(),
    content: @Composable () -> Unit = {},
)

// Item DSL used inside navigationSuiteItems
public sealed interface NavigationSuiteScope {
    public fun item(
        selected: Boolean,
        onClick: () -> Unit,
        icon: @Composable () -> Unit,
        modifier: Modifier = Modifier,
        enabled: Boolean = true,
        label: @Composable (() -> Unit)? = null,
        alwaysShowLabel: Boolean = true,
        badge: (@Composable () -> Unit)? = null,
        colors: NavigationSuiteItemColors? = null,
        interactionSource: MutableInteractionSource? = null,
    )
}
```

```kotlin
var currentDestination by rememberSaveable { mutableStateOf(AppDestinations.HOME) }

NavigationSuiteScaffold(
    navigationSuiteItems = {
        AppDestinations.entries.forEach {
            item(
                icon = {
                    Icon(
                        it.icon,
                        contentDescription = stringResource(it.contentDescription)
                    )
                },
                label = { Text(stringResource(it.label)) },
                selected = it == currentDestination,
                onClick = { currentDestination = it }
            )
        }
    }
) {
    // TODO: Destination content.
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `navigationItems` | `@Composable () -> Unit` | — | `NavigationSuiteItem(...)` calls describing each destination. |
| `navigationSuiteItems` | `NavigationSuiteScope.() -> Unit` | — | `item(...)` calls describing each destination (`navigationSuiteItems` overload). |
| `layoutType` | `NavigationSuiteType` | `NavigationSuiteScaffoldDefaults.calculateFromAdaptiveInfo(...)` | Navigation component to render (`navigationSuiteItems` overload). |
| `modifier` | `Modifier` | `Modifier` | Applied to the scaffold. |
| `navigationSuiteType` | `NavigationSuiteType` | `NavigationSuiteScaffoldDefaults.navigationSuiteType(...)` | Navigation component to render (`navigationItems` overload). |
| `navigationSuiteColors` | `NavigationSuiteColors` | `NavigationSuiteDefaults.colors()` | Colors for the navigation component. |
| `containerColor` | `Color` | `NavigationSuiteScaffoldDefaults.containerColor` | Background color of the scaffold. |
| `contentColor` | `Color` | `NavigationSuiteScaffoldDefaults.contentColor` | Preferred content color for `content`. |
| `state` | `NavigationSuiteScaffoldState` | `rememberNavigationSuiteScaffoldState()` | Controls show/hide animation of the navigation component. |
| `navigationItemVerticalArrangement` | `Arrangement.Vertical` | `NavigationSuiteDefaults.verticalArrangement` | Vertical arrangement of items in rail/drawer layouts (`navigationItems` overload). |
| `primaryActionContent` | `@Composable (() -> Unit)` | `{}` | Optional primary action (e.g. FAB) shown alongside navigation items (`navigationItems` overload). |
| `primaryActionContentHorizontalAlignment` | `Alignment.Horizontal` | `NavigationSuiteScaffoldDefaults.primaryActionContentAlignment` | Alignment of `primaryActionContent` (`navigationItems` overload). |
| `content` | `@Composable () -> Unit` | — (`{}` in the `navigationSuiteItems` overload) | Main app content. |

## Notes

- Module: `androidx.compose.material3:material3-adaptive-navigation-suite`.
- In 1.5.0, `NavigationSuiteType` has the values `ShortNavigationBarCompact`, `ShortNavigationBarMedium`, `WideNavigationRailCollapsed`, `WideNavigationRailExpanded`, `NavigationBar`, `NavigationRail`, `NavigationDrawer`, and `None`. `PermanentNavigationDrawer` is not a `NavigationSuiteType` value.
- `NavigationSuiteScaffoldDefaults.navigationSuiteType(adaptiveInfo)` (default of the `navigationItems` overload) returns `ShortNavigationBarCompact` for compact width, `ShortNavigationBarMedium` for tabletop posture or compact height, and `WideNavigationRailCollapsed` otherwise.
- `NavigationSuiteScaffoldDefaults.calculateFromAdaptiveInfo(adaptiveInfo)` (default of the `navigationSuiteItems` overload) returns `NavigationBar` for tabletop posture or compact height / width, and `NavigationRail` otherwise. Neither function returns a drawer type.
- `NavigationSuiteScope.item` is only available inside `navigationSuiteItems`; with `navigationItems`, use `NavigationSuiteItem`.
- The usage example is from the official guide and uses the `navigationSuiteItems` overload.
- Package: `androidx.compose.material3.adaptive.navigationsuite`.
- Source: https://developer.android.com/develop/ui/compose/layouts/adaptive/build-adaptive-navigation ; https://dl.google.com/android/maven2/androidx/compose/material3/material3-adaptive-navigation-suite-android/1.5.0/material3-adaptive-navigation-suite-android-1.5.0-sources.jar (retrieved 2026-12-24)

## Related

- [WindowAdaptiveInfo](./window-adaptive-info.md)
