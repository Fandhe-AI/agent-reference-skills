# FlexBox / Grid

`FlexBox` and `Grid` are stable (since Compose Foundation 1.13), non-lazy layout composables in `androidx.compose.foundation.layout` inspired by CSS Flexbox and CSS Grid. They are distinct from the lazy `LazyVerticalGrid`/`LazyHorizontalGrid` and from `FlowRow`/`FlowColumn`, targeting small item counts that need flexible resizing, wrapping, or two-dimensional item placement rather than lazy composition of large datasets.

## Signature / Usage

Adapted (not in the official docs): the `@Experimental*Api` annotations and `@OptIn` lines of the 1.12.1 snippets are removed because both APIs are stable in 1.13.1; the signatures are from the 1.13.1 sources jar.

```kotlin
@Composable
public inline fun FlexBox(
    modifier: Modifier = Modifier,
    config: FlexBoxConfig = FlexBoxConfig,
    content: @Composable FlexBoxScope.() -> Unit,
)

@Composable
public inline fun Grid(
    noinline config: GridConfigurationScope.() -> Unit,
    modifier: Modifier = Modifier,
    content: @Composable GridScope.() -> Unit,
)
```

```kotlin
@Composable
fun FlexBoxSample() {
    FlexBox(
        config = {
            wrap(FlexWrap.Wrap)
            gap(8.dp)
        },
    ) {
        // All boxes have an intrinsic width of 100.dp.
        // Some grow to fill any remaining space on the row.
        RedRoundedBox()
        BlueRoundedBox()
        GreenRoundedBox(modifier = Modifier.flex { grow(1.0f) })
        OrangeRoundedBox(modifier = Modifier.flex { grow(1.0f) })
        PinkRoundedBox(modifier = Modifier.flex { grow(1.0f) })
    }
}
```

```kotlin
@Composable
fun GridSample() {
    Grid(
        config = {
            column(1.fr)
            column(2.fr)
            row(100.dp)
            gap(8.dp)
        },
    ) {
        RedBox(modifier = Modifier.gridItem(row = 1, column = 1))
        BlueBox(modifier = Modifier.gridItem(row = 1, column = 2))
    }
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `FlexBoxConfigScope.direction(value)` | `FlexDirection` (`Row`/`Column`/`RowReverse`/`ColumnReverse`) | `Row` | Main-axis layout direction, like CSS `flex-direction`. |
| `FlexBoxConfigScope.wrap(value)` | `FlexWrap` (`NoWrap`/`Wrap`/`WrapReverse`) | `NoWrap` | Wraps items onto new lines when the main axis runs out of space. |
| `FlexBoxConfigScope.justifyContent(value)` | `FlexJustifyContent` | `Start` | Distributes items along the main axis (like CSS `justify-content`). |
| `FlexBoxConfigScope.alignItems(value)` | `FlexAlignItems` | `Start` | Aligns items along the cross axis (like CSS `align-items`). |
| `FlexBoxConfigScope.alignContent(value)` | `FlexAlignContent` | `Start` | Distributes extra cross-axis space across multiple wrapped lines. |
| `FlexBoxConfigScope.gap(all)` / `rowGap(value)` / `columnGap(value)` | `Dp` | `0.dp` | Spacing between items and between wrapped lines. |
| `FlexBoxConfigScope.maxItemsInEachLine(value)` | `Int` | — (no limit) | Added in 1.13.0-alpha01. Must be `>= 1`; only takes effect with `FlexWrap.Wrap` / `WrapReverse`. Caps the number of items placed on a single line. |
| `FlexBoxScope.flex(flexConfig)` | `FlexConfig` or `FlexConfigScope.() -> Unit` | — | Per-item flex properties, set via a `FlexConfigScope` DSL: `grow(Float)`, `shrink(Float)`, `basis(FlexBasis` / `Dp` / `Float)`, `alignSelf(FlexAlignSelf)`, `order(Int)`. |
| `GridConfigurationScope.column(...)` / `row(...)` | `Dp` / `Fr` / `Float` / `GridTrackSize` | — | Defines a column/row track's fixed size, flexible `Fr` weight, percentage, or explicit `GridTrackSize` (`Fixed`/`Flex`/`Percentage`/`MinMax`/`MinContent`/`MaxContent`/`Auto`). |
| `GridConfigurationScope.area(areaId, row, column, rowSpan, columnSpan)` | mixed | `rowSpan`/`columnSpan = 1` | Declares a named grid area spanning the given cells, referenced later via `Modifier.gridItem(areaId)`. |
| `GridConfigurationScope.gap(all)` / `rowGap(value)` / `columnGap(value)` | `Dp` | `0.dp` | Spacing between grid tracks. |
| `GridScope.gridItem(row, column, rowSpan, columnSpan, alignment)` | mixed | `row`/`column = GridIndexUnspecified (0)`, `rowSpan`/`columnSpan = 1`, `alignment = Alignment.TopStart` | Places a child at explicit row/column indices (overloads also accept `IntRange`s or a named `areaId`). `row`/`column` are **1-based** (1 is the first row/column, negative values count from the end); the default `GridIndexUnspecified` (`0`) is a sentinel meaning "auto-place", not a real row/column 0. |

## Notes

- Both APIs are stable as of Compose Foundation 1.13 (no `@OptIn` needed; `ExperimentalFlexBoxApi` / `ExperimentalGridApi` do not exist in the 1.13.1 sources). On 1.12.x they require `@OptIn(ExperimentalFlexBoxApi::class)` / `@OptIn(ExperimentalGridApi::class)`.
- `FlexBoxConfig` and `FlexConfig` are `fun interface`s configured through a scope-receiver DSL lambda (`FlexBoxConfigScope` / `FlexConfigScope`), not data-class-style named-argument constructors — there is no `FlexBoxConfig(wrap = ..., justifyContent = ...)` constructor, and the enum is `FlexJustifyContent`, not `JustifyContent`.
- `FlexBox` and `Grid` both compose their `content` eagerly in a single measure/layout pass (no `SubcomposeLayout` or visible-item tracking); neither is a lazy replacement for `LazyVerticalGrid`/`LazyHorizontalGrid` — for large item counts, use `FlowRow`/`FlowColumn` or the lazy grids/lists instead.
- Compose Foundation 1.12.0-beta01 added Grid named areas (`GridConfigurationScope.area()` + `Modifier.gridItem(area)`) and `then` operators plus combination factories for `FlexBoxConfig` / `FlexConfig` (sources: `infix fun then(other: FlexBoxConfig)`, `FlexBoxConfig(first, second)`, `FlexBoxConfig(vararg configs)`, and the same for `FlexConfig`) for merging and overriding layout configurations.
- Migration (1.12 → 1.13): `FlexBox` and its configuration APIs were promoted to stable in 1.13.0-alpha01 (together with `maxItemsInEachLine`); 1.13.0-alpha02 removed the `ExperimentalFlexBoxApi` annotation, renamed the pixel-based `FlexConfigScope` properties with a `Px` suffix, and promoted the Grid APIs (`Grid`, `GridScope`, `GridConfigurationScope`, `GridFlow`, `Fr`, `GridTrackSize`, `GridTrackSpec`, `Modifier.gridItem`) to stable. Verified by diffing the 1.12.1 and 1.13.1 foundation-layout sources jars: `flexBoxMainAxisMax` / `flexBoxMainAxisMin` / `flexBoxCrossAxisMax` / `flexBoxCrossAxisMin` (1.12.1) became `flexBoxMainAxisMaxPx` / `flexBoxMainAxisMinPx` / `flexBoxCrossAxisMaxPx` / `flexBoxCrossAxisMinPx` (1.13.1).
- Source: https://developer.android.com/jetpack/androidx/releases/compose-foundation (retrieved 2026-12-10); https://dl.google.com/android/maven2/androidx/compose/foundation/foundation-layout-android/1.13.1/foundation-layout-android-1.13.1-sources.jar
- Package: `androidx.compose.foundation.layout`.

## Related

- [FlowRow / FlowColumn](./flow-layout.md)
- [LazyVerticalGrid](./lazyverticalgrid.md)
- [LazyVerticalStaggeredGrid](./lazyverticalstaggeredgrid.md)
