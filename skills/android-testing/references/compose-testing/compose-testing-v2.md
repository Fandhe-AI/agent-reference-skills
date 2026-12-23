# Compose Testing v2 APIs

The current, recommended replacement for the v1 JUnit4 rule/`runComposeUiTest` APIs documented elsewhere in this category — the v1 factories are now `@Deprecated` and official guidance is to migrate. The defining behavioral change: v2 drives composition with `StandardTestDispatcher` by default instead of v1's `UnconfinedTestDispatcher`, so launched coroutines are queued on a scheduler rather than run eagerly — closer to plain `kotlinx.coroutines.test.runTest` semantics, at the cost of needing an explicit `waitForIdle()` / clock advance before asserting on their result.

## Signature / Usage

```kotlin
// androidx.compose.ui.test.v2
fun runComposeUiTest(block: suspend ComposeUiTest.() -> Unit): TestResult
fun runComposeUiTest(config: ComposeUiTestConfig, block: suspend ComposeUiTest.() -> Unit): TestResult
inline fun <reified A : ComponentActivity> runAndroidComposeUiTest(
    noinline block: suspend AndroidComposeUiTest<A>.() -> Unit,
): TestResult
inline fun <reified A : ComponentActivity> runAndroidComposeUiTest(
    config: ComposeUiTestConfig,
    noinline block: suspend AndroidComposeUiTest<A>.() -> Unit,
): TestResult
fun <A : ComponentActivity> runAndroidComposeUiTest(
    activityClass: Class<A>,
    block: suspend AndroidComposeUiTest<A>.() -> Unit,
): TestResult
fun <A : ComponentActivity> runAndroidComposeUiTest(
    activityClass: Class<A>,
    config: ComposeUiTestConfig,
    block: suspend AndroidComposeUiTest<A>.() -> Unit,
): TestResult
fun runEmptyComposeUiTest(block: ComposeUiTest.() -> Unit): TestResult

// androidx.compose.ui.test.junit4.v2
fun createComposeRule(): ComposeContentTestRule
fun createComposeRule(config: ComposeUiTestConfig): ComposeContentTestRule
inline fun <reified A : ComponentActivity> createAndroidComposeRule():
    AndroidComposeTestRule<ActivityScenarioRule<A>, A>
inline fun <reified A : ComponentActivity> createAndroidComposeRule(
    config: ComposeUiTestConfig,
): AndroidComposeTestRule<ActivityScenarioRule<A>, A>
fun <A : ComponentActivity> createAndroidComposeRule(
    activityClass: Class<A>,
): AndroidComposeTestRule<ActivityScenarioRule<A>, A>
fun <A : ComponentActivity> createAndroidComposeRule(
    activityClass: Class<A>,
    config: ComposeUiTestConfig,
): AndroidComposeTestRule<ActivityScenarioRule<A>, A>
fun createEmptyComposeRule(): ComposeTestRule
fun createEmptyComposeRule(config: ComposeUiTestConfig): ComposeTestRule
```

```kotlin
@get:Rule
val composeTestRule = createComposeRule()

@Test
fun testWithCoroutines() {
    composeTestRule.setContent {
        var status by remember { mutableStateOf("Loading...") }
        LaunchedEffect(Unit) {
            delay(1000)
            status = "Done!"
        }
        Text(text = status)
    }

    // NOT RECOMMENDED
    // Fails: runTest creates a new, separate scheduler.
    // Advancing time here does NOT advance the compose clock.
    // To fix this without migrating, you would need to share the scheduler
    // by passing 'composeTestRule.mainClock.scheduler' to runTest.
    runTest {
        composeTestRule.onNodeWithText("Loading...").assertIsDisplayed()
        advanceTimeBy(1000)
        composeTestRule.onNodeWithText("Done!").assertIsDisplayed()
    }
}
```

### Migrate to ComposeUiTestConfig

```kotlin
val testConfig = ComposeUiTestConfig(
    effectContext = EmptyCoroutineContext,
    runTestContext = EmptyCoroutineContext,
    testTimeout = 30.seconds
)

@get:Rule
val rule = createComposeRule(config = testConfig)

// OR

    runComposeUiTest(config = testConfig) {}
```

### Set the input mode

```kotlin
@get:Rule
val rule = createComposeRule(
    config = ComposeUiTestConfig(inputMode = InputMode.Keyboard)
)
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `runComposeUiTest` | `(block) -> TestResult` / `(config, block) -> TestResult` | block-only overload uses `ComposeUiTestConfig()` | Top-level, rule-free entry point (`androidx.compose.ui.test.v2`); launches a default host itself. |
| `runAndroidComposeUiTest` | `<reified A>(...)` / `(activityClass: Class<A>, ...)` | — | Android variant of `runComposeUiTest` that launches a specific `ComponentActivity` subclass, given as a type argument or a `Class<A>`. |
| `runEmptyComposeUiTest` | `(block: ComposeUiTest.() -> Unit) -> TestResult` | — | Rule-free variant with no automatic content host, for tests where content is set by something else. |
| `createComposeRule` / `createAndroidComposeRule` (v2) | `ComposeContentTestRule` / `AndroidComposeTestRule<ActivityScenarioRule<A>, A>` | `config` optional; without it `testTimeout` is `Duration.INFINITE` | JUnit4 `@get:Rule` equivalents under `androidx.compose.ui.test.junit4.v2`, replacing the deprecated v1 factories. |
| `createEmptyComposeRule` (v2) | `ComposeTestRule` | `config` optional; without it `testTimeout` is `Duration.INFINITE` | Rule variant with no automatic content host. |
| `ComposeUiTestConfig.effectContext` / `runTestContext` | `CoroutineContext` | `EmptyCoroutineContext` | Contexts for composition and for `runTest`. |
| `ComposeUiTestConfig.testTimeout` | `Duration` | `60.seconds` | Test timeout. |
| `ComposeUiTestConfig.inputMode` | `InputMode` | `InputMode.Touch` | Input mode set at the start of each test. |
| `ComposeUiTestConfig.failurePolicy` | `TestFailurePolicy` | `TestFailurePolicy()` | Failure artifacts and handlers; see [common-patterns](./common-patterns.md). |
| `ComposeUiTestConfig.boundsAssertionTolerance` | `Dp` | `Dp.Unspecified` | Default tolerance for size and position assertions; see [assertions](./assertions.md). |

## Notes

- Import path matters: v1 `createComposeRule`/`createAndroidComposeRule`/`createEmptyComposeRule` live in `androidx.compose.ui.test.junit4`; their v2 counterparts live in the sibling `androidx.compose.ui.test.junit4.v2` package, and `runComposeUiTest`/`runAndroidComposeUiTest` (v2) live in `androidx.compose.ui.test.v2` — importing the wrong one silently keeps v1 (`UnconfinedTestDispatcher`) semantics.
- Common migration pitfall: launching work and asserting immediately after (e.g. `viewModel.loadData(); assertEquals(Success, ...)`) fails under v2 because the coroutine hasn't run yet. Fix with `composeTestRule.waitForIdle()`, `composeTestRule.runOnIdle { ... }`, or — to inspect an intermediate state without advancing the virtual clock — `composeTestRule.mainClock.scheduler.runCurrent()`.
- Avoid wrapping v1 assertions in an outer `runTest { ... }` block as a workaround: it creates a second, unrelated `TestCoroutineScheduler` whose `advanceTimeBy` does not advance the Compose test clock.
- Status: v1 rule factories (`createComposeRule`/`createAndroidComposeRule`/`createEmptyComposeRule` in `androidx.compose.ui.test.junit4`) and `runComposeUiTest`/`runAndroidComposeUiTest`/`runEmptyComposeUiTest` (non-`.v2`, in `androidx.compose.ui.test`) — the APIs the rest of this category documents — are now `@Deprecated`. Google's official migration guide states migration to v2 is "strongly recommended" to align with standard coroutine behavior and avoid future compatibility issues; the only preserved v1 behavior is that deprecated overloads keep using `UnconfinedTestDispatcher` so existing tests don't silently break.
- Versions: the v2 testing API changes are in `androidx.compose.ui:ui-test-junit4` / `androidx.compose.ui:ui-test` 1.11.0-alpha03+. `ComposeUiTestConfig` is included starting in 1.13 (`ui-test-junit4:1.13.0-alpha01+` and `ui-test:1.13.0-alpha01+`).
- Migrate to `ComposeUiTestConfig`: setup-function overloads that accept individual `effectContext`, `runTestContext`, or `testTimeout` parameters are deprecated; pass a single config object instead (see "Migrate to ComposeUiTestConfig" under Signature / Usage).
- Default input mode: v2 setup functions enforce `InputMode.Touch` at the start of each test for determinism and to prevent state leakage, overriding ambient device state and pre-test instrumentation setup. Tests that rely on non-touch input (e.g. keyboard focus) can fail during migration; specify the mode in `ComposeUiTestConfig` — per class via the rule, or per test via `runComposeUiTest(ComposeUiTestConfig(inputMode = InputMode.Keyboard)) { ... }` (see "Set the input mode" under Signature / Usage).
- The overloads without `config` exist in 1.13.1: `createComposeRule()`, `createAndroidComposeRule()` and `createEmptyComposeRule()` apply `ComposeUiTestConfig(testTimeout = Duration.INFINITE)`, while `runComposeUiTest { }` uses the 60-second default.
- `AndroidComposeUiTestFlags.isInputModeSetForDeviceTests = false` (`@ExperimentalTestApi`, `androidx.compose.ui.test`) temporarily restores the previous behavior of the overloads without `config`, which includes not setting the initial input mode. It defaults to `true` and is documented in the sources as temporary.
- Source: https://developer.android.com/develop/ui/compose/testing/migrate-v2 (fetched 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/compose/ui/ui-test-android/1.13.1/ui-test-android-1.13.1-sources.jar (fetched 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/compose/ui/ui-test-junit4-android/1.13.1/ui-test-junit4-android-1.13.1-sources.jar (fetched 2026-12-23)

## Related

- [compose-test-rule](./compose-test-rule.md)
- [synchronization](./synchronization.md)
