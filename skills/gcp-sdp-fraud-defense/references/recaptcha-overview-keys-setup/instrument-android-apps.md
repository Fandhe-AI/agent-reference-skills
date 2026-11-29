---
source: https://docs.cloud.google.com/recaptcha/docs/instrument-android-apps
---

# Integrate Fraud Defense in an Android app

Install a reCAPTCHA key for the Android platform in a native Android app (Kotlin or Java) with the reCAPTCHA SDK. The SDK uses reflection and dynamic code to allow modification and refinement of the detection system in already deployed apps; the available classes are restricted to a controlled list.

## Signature / Usage

### Prepare the environment (native Android)

- Use the latest version of Android Studio and an app with the minimum Android SDK value set to **API 23: Android 6.0 (Marshmallow)**. For a new test app: **Empty Activity** (or **Empty Compose Activity** for Jetpack Compose), language **kotlin**, minimum SDK **API 23: Android 6.0 (Marshmallow)**.
- To use `AndroidX` libraries in a new project, compile the SDK to Android 9.0 or higher and add `android.useAndroidX=true` and `android.enableJetifier=true` to `gradle.properties`.
- Flutter: https://pub.dev/packages/recaptcha_enterprise_flutter. React Native: https://github.com/GoogleCloudPlatform/recaptcha-enterprise-react-native.

### Add the dependency

Google's Maven repository `google()` must be in the project-level `build.gradle`; add the dependency to the app-level `build.gradle`:

```java
implementation 'com.google.android.recaptcha:recaptcha:18.9.4'
```

Add the internet permission in `AndroidManifest.xml`:

```text
<manifest ...>

    <uses-permission android:name="android.permission.INTERNET" />

    <application ...>
    ...
  </application>
</manifest>
```

### Instantiate the client (Kotlin, `fetchClient`)

`fetchClient` returns a client immediately and initializes the SDK in the background, retrying on network failures. Use the client only once during the app's lifetime.

```kotlin
class CustomApplication : Application() {

    private lateinit var recaptchaClient: RecaptchaClient
    // we recommend initializing in a ViewModel
    private val recaptchaScope = CoroutineScope(Dispatchers.IO)

    override fun onCreate() {
      super.onCreate()
      initializeRecaptchaClient()
    }

    private fun initializeRecaptchaClient() {
      recaptchaScope.launch {
        try {
          recaptchaClient = Recaptcha.fetchClient(this@CustomApplication, "KEY_ID")
        } catch(e: RecaptchaException) {
          // Handle errors ...
          // See "Handle errors" section
        }
      }
    }
}
```

### Execute an action (Kotlin)

```kotlin
private fun executeLoginAction() {
  recaptchaScope.launch {
    recaptchaClient
      .execute(RecaptchaAction.LOGIN)
      .onSuccess { token ->
        // Handle success ...
        // See "What's next" section for instructions
        // about handling tokens.
      }
      .onFailure { exception ->
        // Handle errors ...
      }
  }
}
```

You can also pass a timeout to `execute`: the source's Kotlin example `.execute(RecaptchaAction.LOGIN, timeout = 10000L)` sets the timeout of `execute` to 10 seconds.

### Migrate from `getClient` to `fetchClient` (Kotlin)

```kotlin
// Migrate from getClient
private fun initializeWithGetClient() {
  recaptchaScope.launch {
    Recaptcha.getClient(application, "KEY_ID")
      .onSuccess { client ->
        recaptchaClient = client
      }
      .onFailure { exception ->
        // Handle errors ...
      }
  }
}

 // Migrate to fetchClient
private fun initializeWithFetchClient() {
  recaptchaScope.launch {
    try {
      recaptchaClient = Recaptcha.fetchClient(application, "KEY_ID")
    } catch(e: RecaptchaException){
      // Handle errors ...
    }
  }
}
```

## Notes

- Take note of the deprecation and shutdown policy for the mobile SDK (https://docs.cloud.google.com/recaptcha/docs/deprecation-policy-mobile) and plan to upgrade the SDK on a regular basis.
- Warning from the source: do not migrate to Android SDK 18.2.0 because it might make your app non-functional due to internal errors; migrate directly to 18.2.1 or later (https://github.com/GoogleCloudPlatform/recaptcha-enterprise-mobile-sdk/issues/52).
- SDK initialization can take several seconds; initialize as early as possible (for example in `onCreate()` of a custom `Application`) and do not make UI elements block on the SDK. Handle every status code of `ApiException` from `onFailure()`; see `RecaptchaErrorCode` in the Android API reference.
- `fetchClient` retries initialization over network failures; if you call `execute(timeout)` before the client is ready, it first tries to initialize before returning a token or a `RecaptchaErrorCode`.
- Tokens are assessed and annotated from your backend server, not from the mobile device; create assessments as in https://docs.cloud.google.com/recaptcha/docs/create-assessment-mobile.
- Google Play requires the data safety form; see https://docs.cloud.google.com/recaptcha/docs/disclosure-requirements-android.
- The source also shows Java variants (`Recaptcha.fetchTaskClient`, `RecaptchaTasksClient` with `.executeTask(RecaptchaAction.LOGIN)`, migration from `getTasksClient`, and timeouts) and the Kotlin timeout example; they are omitted. Create the Android key as in create-key-mobile.md.
- Source: https://docs.cloud.google.com/recaptcha/docs/instrument-android-apps (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-key-mobile.md](./create-key-mobile.md)
- [keys.md](./keys.md)
