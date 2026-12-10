---
source: https://kotlinlang.org/docs/multiplatform/compose-ios-text-input.html
---

# iOS-specific text input options

Experimental iOS text input configuration through `PlatformImeOptions`: keyboard and input traits, fully native text input, and saving / autofilling login credentials.

## Signature / Usage

In shared (`commonMain`) code use `KeyboardOptions`; in `iosMain` code add `PlatformImeOptions` to `KeyboardOptions` (requires `@OptIn(ExperimentalComposeUiApi::class)`). Keep the Return key disabled until the user enters text:

```kotlin
val text = rememberTextFieldState()

BasicTextField(
    state = text,
    keyboardOptions = KeyboardOptions(
        platformImeOptions = PlatformImeOptions {
            enablesReturnKeyAutomatically(true)
        }
    )
)
```

Opt in to fully native text input handling (`UITextInput` / `UIKeyInput`) with `usingNativeTextInput`:

```kotlin
@OptIn(ExperimentalComposeUiApi::class)
@Composable
fun NativeTextInputField() {
    val text = rememberTextFieldState()

    BasicTextField(
        state = text,
        keyboardOptions = KeyboardOptions(
            platformImeOptions = PlatformImeOptions {
                usingNativeTextInput(true)
            }
        )
    )
}
```

Save and autofill login credentials with `TextField()` and `SecureTextField()`:

```kotlin
val email = rememberTextFieldState()
val password = rememberTextFieldState()

Column {
    TextField(state = email)
    SecureTextField(state = password)
}
```

For `BasicTextField()`, set `keyboardType` to `KeyboardType.Password` or `KeyboardType.NumberPassword`:

```kotlin
val email = rememberTextFieldState()
val password = rememberTextFieldState()

Column {
    BasicTextField(
        state = email,
        keyboardOptions = KeyboardOptions(
            keyboardType = KeyboardType.Email
        )
    )

    BasicTextField(
        state = password,
        outputTransformation = remember {
            OutputTransformation { replace(0, length, "*".repeat(length)) }
        },
        keyboardOptions = KeyboardOptions(
            keyboardType = KeyboardType.Password
        )
    )
}
```

## Notes

- Experimental: the page is labelled Experimental. If both `KeyboardOptions` and `PlatformImeOptions` configure the same trait, the `PlatformImeOptions` value takes precedence on iOS.
- `PlatformImeOptions` configures native iOS traits: keyboard type, autocapitalization, autocorrection, and Return key behavior. `inputView()` replaces the default system keyboard with a custom input view; `inputAccessoryView()` attaches a custom accessory view to the system keyboard or a custom input view.
- The default text input provides consistent cross-platform behavior with native-like caret interaction (single tap positions the caret, long press and drag moves it). Native text input uses an iOS `UIView` and supports native caret movement, gestures, selection handling, and system context menus; it is compatible with the context menu API enabled with the `isNewContextMenuEnabled` flag.
- Password saving and autofill: due to a known issue the feature is only partially available in Compose Multiplatform 1.13.0, with full support announced for 1.13.1. Keep both the username and password fields on screen so iOS recognizes a login form.
- Distinct from apple-uikit / apple-swiftui: this page covers the Compose Multiplatform side (`PlatformImeOptions`), not UIKit text input APIs themselves.
- Source: https://github.com/JetBrains/kotlin-multiplatform-dev-docs/blob/0786b7cdaa9ce828bc12f6b630a1191ae05dd354/topics/compose/ios/compose-ios-text-input.md (pinned, fetched 2026-12-10)

## Related

- [UIKit integration](./uikit-integration.md)
- [Handling touch events with interop on iOS](./touch-with-native-ui.md)
- [What's new in Compose Multiplatform 1.13.0](../compatibility/whats-new-compose-1-13.md)
