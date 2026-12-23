# printToLog

Debug helper that dumps a node's (or a collection's) semantics subtree to logcat, useful for inspecting what finders can see, especially when a test unexpectedly fails to match a node.

## Signature / Usage

```kotlin
fun SemanticsNodeInteraction.printToLog(tag: String, maxDepth: Int = Int.MAX_VALUE)
fun SemanticsNodeInteractionCollection.printToLog(tag: String, maxDepth: Int = 0)
```

```kotlin
// Print the merged semantics tree from the root
composeTestRule.onRoot().printToLog("TAG")

// Print the unmerged semantics tree (before parent-child merging)
composeTestRule.onRoot(useUnmergedTree = true).printToLog("TAG")
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `tag` | `String` | — | Logcat tag used for the printed output. |
| `maxDepth` (single node) | `Int` | `Int.MAX_VALUE` | Maximum subtree depth to print. |
| `maxDepth` (collection) | `Int` | `0` | Maximum subtree depth to print for each matched node. |

## Notes

- Combine with `onRoot(useUnmergedTree = true)` to see nodes before semantics merging hides child text/labels used by `useUnmergedTree = true` finders.
- Output includes each node's semantics properties (text, role, actions, etc.), which helps pick the right matcher.
- Package: `androidx.compose.ui.test`.
- Source: https://dl.google.com/android/maven2/androidx/compose/ui/ui-test-android/1.13.1/ui-test-android-1.13.1-sources.jar (fetched 2026-12-23)

## Related

- [finders](./finders.md)
- [test-tag-usage](./test-tag-usage.md)
