# Synchronization

Compose tests are synchronized with the UI by default: every `assert*` / `perform*` call on `ComposeTestRule` waits until the composition, its animations, and pending draw/layout passes are idle before proceeding. `MainTestClock` (`composeTestRule.mainClock`) is the virtual clock that drives this.

## Signature / Usage

```kotlin
interface MainTestClock {
    val currentTime: Long
    var autoAdvance: Boolean
    fun advanceTimeByFrame()
    fun advanceTimeBy(milliseconds: Long, ignoreFrameDuration: Boolean = false)
    fun advanceTimeUntil(timeoutMillis: Long = 1_000L, condition: () -> Boolean)
}

interface ComposeTestRule {
    fun <T> runWithoutImplicitWait(block: () -> T): T
    fun hasPendingWork(): Boolean
}

fun ComposeTestRule.waitForIdle()
fun ComposeTestRule.waitUntil(timeoutMillis: Long = 1_000, condition: () -> Boolean)
fun ComposeTestRule.waitUntil(conditionDescription: String, timeoutMillis: Long = 1_000, condition: () -> Boolean)
fun ComposeTestRule.waitUntilAtLeastOneExists(matcher: SemanticsMatcher, timeoutMillis: Long = 1_000L, useUnmergedTree: Boolean = false)
fun ComposeTestRule.waitUntilDoesNotExist(matcher: SemanticsMatcher, timeoutMillis: Long = 1_000L, useUnmergedTree: Boolean = false)
fun ComposeTestRule.waitUntilExactlyOneExists(matcher: SemanticsMatcher, timeoutMillis: Long = 1_000L, useUnmergedTree: Boolean = false)
fun ComposeTestRule.waitUntilNodeCount(matcher: SemanticsMatcher, count: Int, timeoutMillis: Long = 1_000L, useUnmergedTree: Boolean = false)
```

```kotlin
@Test
fun counterTest() {
    val myCounter = mutableStateOf(0)
    composeTestRule.setContent { Text(myCounter.value.toString()) }

    myCounter.value = 1 // No recomposition happens yet

    // Triggers recomposition and waits for idle before asserting
    composeTestRule.onNodeWithText("1").assertExists()
}

// Manual clock control, e.g. for animation screenshots
composeTestRule.mainClock.autoAdvance = false
composeTestRule.mainClock.advanceTimeBy(500)
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `autoAdvance` | `Boolean` | `true` | When `true`, the clock advances automatically so `waitForIdle` runs the composition to completion. Set `false` to step the clock manually. |
| `timeoutMillis` | `Long` | `1_000L` | Maximum time `waitUntil*` waits for `condition` before failing. |
| `condition` | `() -> Boolean` | — | Predicate `waitUntil` polls until it returns `true`. |
| `milliseconds` | `Long` | — | Duration `advanceTimeBy` moves the virtual clock forward. |
| `conditionDescription` | `String` | — | Description of the awaited condition, passed to the `waitUntil` overload. |
| `useUnmergedTree` | `Boolean` | `false` | Makes the `waitUntil*` helpers match against the unmerged semantics tree. |

## Notes

- `MainTestClock` drives recompositions, animations, and gestures, but not Android's own measure/draw passes outside Compose.
- `waitUntil` (and its `waitUntil*Exists`/`waitUntilNodeCount` helpers) is for conditions depending on external work (network/data loading) that Compose's own idling can't detect.
- Register `IdlingResource`s via `composeTestRule.registerIdlingResource(...)` / `unregisterIdlingResource(...)` for custom background work, mirroring Espresso's `IdlingResource`.
- Avoid external `CountDownLatch`-based waits — they don't advance the virtual clock and can deadlock.
- Package: `androidx.compose.ui.test`.
- This synchronization model assumes v1's default `UnconfinedTestDispatcher`, under which a launched coroutine (e.g. inside `LaunchedEffect`) runs eagerly up to its first suspension point before the next line of test code executes. The v2 APIs (`runComposeUiTest`/`createComposeRule` in the `.v2` packages) default to `StandardTestDispatcher` instead, so coroutines are only queued, not run — an assertion placed immediately after triggering one can see stale state unless it goes behind `waitForIdle()`/`runOnIdle()`, or the clock's underlying scheduler is advanced explicitly with `mainClock.scheduler.runCurrent()`. See compose-testing-v2.md.
- Adapted (not in the official docs): the official `runWithoutImplicitWaitSample` and `testBidirectionalInteropUIUpdates_new` snippets check with Kotlin `assert(...)`; the two examples below use JUnit `assertTrue` / `assertEquals` (`org.junit.Assert`) instead, because Kotlin `assert` checks only when runtime assertions are enabled on the JVM (`-ea`) (https://github.com/JetBrains/kotlin/blob/v2.2.0/libraries/stdlib/jvm/src/kotlin/util/AssertionsJVM.kt).
- Source: https://developer.android.com/develop/ui/compose/testing/synchronization (fetched 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/compose/ui/ui-test-junit4-android/1.13.1/ui-test-junit4-android-1.13.1-sources.jar (fetched 2026-12-23)

### Optimize animation tests

`runWithoutImplicitWait` (`ui-test` / `ui-test-junit4` 1.12.0-alpha03+) skips the implicit synchronization of node queries in frame-by-frame animation loops. Use it only while `mainClock.autoAdvance` is `false`, call it on the UI thread, and keep the block to read-only assertions. `hasPendingWork()` reports whether work is still pending.

```kotlin
@Test
fun runWithoutImplicitWaitSample() = runComposeUiTest {
    setContent { MainScreen() }
    mainClock.autoAdvance = false

    // Trigger an animation
    onNodeWithText("Start Animation").performClick()

    // Step through the animation frame-by-frame
    while (hasPendingWork()) {
        mainClock.advanceTimeByFrame()
        waitForIdle()
        runOnUiThread {
            // Suppress implicit synchronization inside this block to avoid redundant
            // waits on each node query, making the frame assertions execute much faster.
            runWithoutImplicitWait {
                val box1 = onNodeWithTag("Box1").fetchSemanticsNode()
                val box2 = onNodeWithTag("Box2").fetchSemanticsNode()
                val box3 = onNodeWithTag("Box3").fetchSemanticsNode()

                // Assert the exact intermediate state of all three properties for this frame
                assertTrue(box1.boundsInRoot.right <= box2.boundsInRoot.left)
                assertTrue(box2.boundsInRoot.right <= box3.boundsInRoot.left)
            }
        }
    }
}
```

### Main thread synchronization

Since `ui-test` / `ui-test-junit4` 1.13.0-alpha01, `waitForIdle`, and by extension Compose actions and assertions, can be called from the main thread (for example inside `onFragment`), where they previously threw `IllegalStateException`. Background-thread execution remains the default for Compose-only tests.

```kotlin
@Test
fun testBidirectionalInteropUIUpdates_new() {
    val scenario = launchFragmentInContainer<InteropFragment>()
    composeTestRule.waitForIdle()
    scenario.onFragment { fragment ->
        fragment.legacyButton.performClick()
        composeTestRule.waitForIdle()
        composeTestRule.onNodeWithText("Legacy Clicks: 1").assertIsDisplayed()
        composeTestRule.onNodeWithText("Increment Legacy TextView").performClick()
        composeTestRule.waitForIdle()
        assertEquals("Compose Clicks: 1", fragment.legacyTextView.text.toString())
    }
}
```

## Related

- [compose-test-rule](./compose-test-rule.md)
- [actions](./actions.md)
- [compose-testing-v2](./compose-testing-v2.md)
