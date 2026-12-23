# Accessibility testing (Compose)

Automated accessibility checks for Compose UI, built on the Accessibility Test Framework (the same engine behind Accessibility Scanner and Espresso's accessibility checks). Enabling checks on a `ComposeTestRule` makes subsequent actions/assertions also validate accessibility properties.

## Signature / Usage

```kotlin
@RequiresApi(34)
fun ComposeTestRule.enableAccessibilityChecks(
    accessibilityValidator: AccessibilityValidator =
        AccessibilityValidator().setRunChecksFromRootView(true)
)
fun SemanticsNodeInteraction.tryPerformAccessibilityChecks(): SemanticsNodeInteraction
```

```kotlin
@Rule
@JvmField
val composeTestRule = createAndroidComposeRule<ComponentActivity>()

@Test
fun noAccessibilityLabel() {
    composeTestRule.setContent {
        Box(
            modifier = Modifier
                .size(50.dp, 50.dp)
                .background(color = Color.Gray)
                .clickable { }
                .semantics {
                    contentDescription = ""
                }
        )
    }

    composeTestRule.enableAccessibilityChecks()

    // Any action (such as performClick) will perform accessibility checks too:
    composeTestRule.onRoot().tryPerformAccessibilityChecks()
}
```

Set the `AccessibilityValidator` manually:

```kotlin
@Test
fun lowContrastScreen() {
    composeTestRule.setContent {
        Box(
            modifier = Modifier
                .fillMaxSize()
                .background(color = Color(0xFFFAFBFC)),
            contentAlignment = Alignment.Center
        ) {
            Text(text = "Hello", color = Color(0xFFB0B1B2))
        }
    }

    // Optionally, set AccessibilityValidator manually
    val accessibilityValidator = AccessibilityValidator()
        .setThrowExceptionFor(
            AccessibilityCheckResult.AccessibilityCheckResultType.WARNING
        )

    composeTestRule.enableAccessibilityChecks(accessibilityValidator)

    composeTestRule.onRoot().tryPerformAccessibilityChecks()
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `accessibilityValidator` | `AccessibilityValidator` | `AccessibilityValidator().setRunChecksFromRootView(true)` | Configures the checks, for mixed View/Compose setups. |

## Notes

- `enableAccessibilityChecks` requires API 34+ and does not work on Robolectric.
- Requires Compose 1.8.0+ and the `androidx.compose.ui:ui-test-junit4-accessibility` dependency.
- Checks cover missing accessibility labels, low color contrast, small touch targets, and traversal order problems.
- Complements manual testing with TalkBack / Switch Access; automated checks catch a subset of issues only.
- This is Jetpack Compose UI testing (Kotlin, `androidx.compose.ui.test`) — distinct from the same-named Playwright / Vitest / Storybook API.
- Source: https://developer.android.com/develop/ui/compose/accessibility/testing (fetched 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/compose/ui/ui-test-junit4-accessibility-android/1.13.1/ui-test-junit4-accessibility-android-1.13.1-sources.jar (fetched 2026-12-23)

## Related

- [compose-test-rule](./compose-test-rule.md)
- [assertions](./assertions.md)
