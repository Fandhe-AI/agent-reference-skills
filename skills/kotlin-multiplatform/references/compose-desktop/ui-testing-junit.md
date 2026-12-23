---
source: https://kotlinlang.org/docs/multiplatform/compose-desktop-ui-testing.html
---

# Testing Compose Multiplatform UI with JUnit

Compose Multiplatform for desktop provides a testing API based on JUnit and the Jetpack Compose testing API.

## Signature / Usage

Create the desktop test directory `shared/src/jvmTest/kotlin` (already present if **Include tests** was selected in the wizard) and add the JUnit-based UI testing library to `gradle/libs.versions.toml`:

```toml
[libraries]
compose-uiTestJunit4 = { module = "org.jetbrains.compose.ui:ui-test-junit4", version.ref = "composeMultiplatform" }
```

Add it to the `jvmTest` source set in `shared/build.gradle.kts`:

```kotlin
kotlin { 
    //...
    sourceSets { 
        //...
        jvmTest.dependencies {
            implementation(libs.compose.uiTestJunit4)
        }
    }
}
```

Create `ExampleTest.kt` in `shared/src/jvmTest/kotlin`:

```kotlin
import androidx.compose.material3.Button
import androidx.compose.material3.Text
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.test.*
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.test.junit4.v2.createComposeRule
import org.junit.Rule
import org.junit.Test

class ExampleTest {
    @get:Rule
    val rule = createComposeRule()

    @Test
    fun myTest(){
        // Declares a mock UI to demonstrate API calls
        //
        // Replace with your own declarations to test the code in your project
        rule.setContent {
            var text by remember { mutableStateOf("Hello") }

            Text(
                text = text,
                modifier = Modifier.testTag("text")
            )
            Button(
                onClick = { text = "Compose" },
                modifier = Modifier.testTag("button")
            ) {
                Text("Click me")
            }
        }

        // Tests the declared UI with assertions and actions of the JUnit-based testing API
        rule.onNodeWithTag("text").assertTextEquals("Hello")
        rule.onNodeWithTag("button").performClick()
        rule.onNodeWithTag("text").assertTextEquals("Compose")
    }
}
```

Run the test from the gutter icon or:

```shell
./gradlew :shared:jvmTest
```

## Notes

- `createComposeRule` is imported from `androidx.compose.ui.test.junit4.v2` in the source example.
- The source follows the wizard-generated project with a desktop target; for an existing project replace `shared` in paths and commands with the module you test.
- For UI tests that run on all platforms (`runComposeUiTest`) see compose-ui/testing.md.
- Distance line: the underlying Jetpack Compose test API (finders, assertions, actions) is covered by android-testing; this page covers the desktop JUnit4 artifact (`org.jetbrains.compose.ui:ui-test-junit4`).
- Source: https://github.com/JetBrains/kotlin-multiplatform-dev-docs/blob/d6459904bae9929642b87dedb9185a1455b8f5d3/topics/compose/compose-desktop-ui-testing.md (pinned, fetched 2026-12-23)

## Related

- [Testing Compose Multiplatform UI](../compose-ui/testing.md)
- [Test your multiplatform app - tutorial](../build-test-publish/run-tests.md)
