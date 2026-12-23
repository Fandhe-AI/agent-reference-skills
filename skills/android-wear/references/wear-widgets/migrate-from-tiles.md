# Migrating from Tiles to Widgets

Wear Widgets are positioned as the next step in the evolution of full-screen tiles: same carousel surface, but partial-height (2x1/2x2) and built on Remote Compose instead of ProtoLayout. Apps with an existing tile are recommended to ship both a tile service and a widget service; a single widget service that is adapted into a tile is the alternative.

## Signature / Usage

Google recommends a **dual service** (tile + widget) for every app that already has a tile: keep the `TileService` and add a `GlanceWearWidgetService`, linked with the `group` attribute in the widget configuration. A single widget service is for new widgets, and an alternative for existing tiles.

Alternative, single-service strategy — one service class declares both intent-filter actions, and the widget is adapted into a tile on lower Wear OS versions:

```xml
<service
    android:name=".snippets.widget.HelloWidgetService"
    android:exported="true"
    android:permission="com.google.android.wearable.permission.BIND_TILE_PROVIDER">

    <intent-filter>
        <action android:name="androidx.glance.wear.action.BIND_WIDGET_PROVIDER" />
        <!-- If you already have a Tile, omit the following line and the
             Tile compatibility metadata. -->
        <action android:name="androidx.wear.tiles.action.BIND_TILE_PROVIDER" />
    </intent-filter>
</service>
```

Declare the minimum tile schema version inside the `<service>`:

```xml
<meta-data
    android:name="tiles_schema_major_version"
    android:value="1" />
<meta-data
    android:name="tiles_schema_minor_version"
    android:value="600" />
```

Keep the existing tile's service class name unchanged when adding the widget intent-filter, so the system upgrades the user's existing carousel slot in place rather than requiring a manual re-add.

## Options / Props

API mapping, ProtoLayout tiles → Remote Compose widgets:

| Tiles (ProtoLayout) | Widgets (Remote Compose) |
|---|---|
| `LayoutElementBuilders` (imperative builders) | Declarative `@RemoteComposable` functions |
| `Box` builder | `RemoteBox` |
| `Column` builder | `RemoteColumn` |
| `Text` builder | `RemoteText` |
| `Button` builder | `RemoteButton` |
| `TileService` | `GlanceWearWidgetService` |
| `onTileRequest()` callback | `GlanceWearWidget.provideWidgetData()` suspend function |
| `LoadAction` (full service round-trip) | `valueChangeAction(...)` (renderer-local) / `rememberPendingIntentAction { ... }` (hands off to app) |
| Full-screen layout (`mainSlot` + `bottomSlot`) | Partial-height container: `SMALL` (2x1) / `LARGE` (2x2), single `mainSlot`-equivalent content area, no dedicated action slot |
| `EdgeButton` fixed in `bottomSlot` | No equivalent — redesign as inline `RemoteButton`, whole-container `clickable()`, or content pivot |

### Dual service (recommended)

| OS / Device Capability | Resulting Experience |
|---|---|
| Wear OS 3 | Tile is used |
| Wear OS 4, 5, 6 | Tile is used |
| Wear OS 7 (no partial-height support, e.g. Pixel Watch) | Tile is used |
| Wear OS 7 (partial-height support, e.g. Galaxy Watch) | Widget is used |

### Single service (widget only)

| OS / Device Capability | Resulting Experience |
|---|---|
| Wear OS 3 | Not supported |
| Wear OS 4, 5, 6 | Widget is displayed as a full screen tile |
| Wear OS 7 (no partial-height support) | Widget is translated to a tile |
| Wear OS 7 (partial-height support) | Widget is used |

## Notes

- Adapt the full-screen tile's `mainSlot` content into the widget's partial-height container; drop dense secondary layout that doesn't fit a glanceable 2x1/2x2 card.
- The widget provider XML's `group` attribute (`androidx.glance.wear.core.WearWidgetProviderInfo.group`) links a new widget declaration to an existing `TileService` so the system treats them as one logical surface and migrates the user's carousel slot automatically on Wear OS 7+, when running tile and widget as two separate services instead of one dual-intent-filter service.
- The XML comment "If you already have a Tile, omit the following line ..." (from the get-started guide) applies to the dual-service setup, where a separate `TileService` is kept. When a single service replaces an existing tile, keep both intent-filter actions and the schema version metadata, as the migration guide requires.
- Single-service tile compatibility requires renderer 1.6+ and the schema version metadata above; devices with a lower renderer ignore the service. Test on each OS / device class in the tables.
- Versions of Wear OS lower than 7 identify the "same" component by service name: with a new service name, users on Wear OS 6 or lower must re-add the widget manually.
- Official migration sample: [Wear OS Samples — WearWidget](https://github.com/android/wear-os-samples/tree/main/WearWidget).
- Reason to migrate: Wear Widgets share the Glance/Remote Compose stack used for mobile home-screen widgets going forward, giving more expressive, Compose-consistent UI than ProtoLayout; ProtoLayout tiles remain supported but are the legacy surface.
- Source: https://developer.android.com/training/wearables/widgets/migration (retrieved 2026-12-23)
- Source: https://developer.android.com/training/wearables/widgets/get_started (retrieved 2026-12-23; basis for the abbreviated single-service `<service>` XML above)

## Related

- [glance-wear-widget-service](./glance-wear-widget-service.md)
- [remote-compose-layout](./remote-compose-layout.md)
- [remote-state-and-actions](./remote-state-and-actions.md)
