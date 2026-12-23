# Espresso / UiAutomator interoperability

Hybrid apps mixing Compose and Views need no special setup: match Views with Espresso's `onView()` and Compose elements with `ComposeTestRule` in the same test. `onRootWithViewInteraction` scopes a Compose search to a specific Android `View` when identical Compose content is duplicated across multiple Views (e.g. `RecyclerView` rows).

## Signature / Usage

```kotlin
fun ComposeTestRule.onRootWithViewInteraction(
    interaction: ViewInteraction
): SemanticsNodeInteractionsProvider

fun ComposeUiTest.onRootWithViewInteraction(
    interaction: ViewInteraction
): SemanticsNodeInteractionsProvider
```

```kotlin
@Test
fun androidViewInteropTest() {
    // Check the initial state of a TextView that depends on a Compose state.
    Espresso.onView(withText("Hello Views")).check(matches(isDisplayed()))
    // Click on the Compose button that changes the state.
    composeTestRule.onNodeWithText("Click here").performClick()
    // Check the new value.
    Espresso.onView(withText("Hello Compose")).check(matches(isDisplayed()))
}
```

Scope a Compose search to one `RecyclerView` row:

```kotlin
@Test
fun testComposeButtonInsideRecyclerViewItem() = runComposeUiTest {
    // Scroll to the desired position using Espresso
    Espresso.onView(withId(recyclerViewId))
        .perform(RecyclerViewActions.scrollToPosition<MyViewHolder>(3))

    // Define an Espresso ViewInteraction that uniquely identifies the row
    val rowView = Espresso.onView(
        allOf(
            withId(rootViewId),
            hasDescendant(withText("Item #3"))
        )
    )

    // Scope the Compose search strictly to that specific row View
    onRootWithViewInteraction(rowView)
        .onNode(hasText("Like"))
        .performClick()
}
```

UiAutomator: expose `Modifier.testTag` as a resource id.

```kotlin
Scaffold(
    // Enables for all composables in the hierarchy.
    modifier = Modifier.semantics {
        testTagsAsResourceId = true
    }
) {
    // Modifier.testTag is accessible from UiAutomator for composables nested here.
    LazyColumn(
        modifier = Modifier.testTag("myLazyColumn")
    ) {
        // Content
    }
}
```

```kotlin
val device = UiDevice.getInstance(getInstrumentation())

val lazyColumn: UiObject2 = device.findObject(By.res("myLazyColumn"))
// Some interaction with the lazyColumn.
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `interaction` | `ViewInteraction` | — | Espresso `ViewInteraction` uniquely identifying the Android `View` to scope the Compose search to. |
| `testTagsAsResourceId` | `Boolean` (semantics property) | `false` | When `true` on an ancestor, exposes descendant `Modifier.testTag` values as UiAutomator resource ids. |

## Notes

- `AndroidView` embeds Views inside Compose; `ComposeView` / `createAndroidComposeRule<YourActivity>()` embeds Compose inside an Activity's View hierarchy — both directions require no extra test wiring beyond mixing `onView()` and `ComposeTestRule` finders in the same test.
- `onRootWithViewInteraction` is available from `androidx.compose.ui:ui-test-junit4:1.12.0-alpha01+` / `androidx.compose.ui:ui-test:1.12.0-alpha01+`. The `ComposeTestRule` extension supports only `AndroidComposeTestRule` and fails for other implementations.
- Use `By.res(resourceName)` (not `By.res(resourcePackage, resourceId)`) with the same string passed to `Modifier.testTag`.
- Espresso's `onView` matcher/action/assertion API itself is documented in the `espresso` category of this skill.
- Source: https://developer.android.com/develop/ui/compose/testing/interoperability (fetched 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/compose/ui/ui-test-android/1.13.1/ui-test-android-1.13.1-sources.jar (fetched 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/compose/ui/ui-test-junit4-android/1.13.1/ui-test-junit4-android-1.13.1-sources.jar (fetched 2026-12-23)

## Related

- [compose-test-rule](./compose-test-rule.md)
- [test-tag-usage](./test-tag-usage.md)
- [../espresso/onview.md](../espresso/onview.md)
