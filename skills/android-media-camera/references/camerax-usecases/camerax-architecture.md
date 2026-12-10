# CameraX architecture

Overview of CameraX structure (use cases), the API model (CameraController vs CameraProvider), lifecycle binding, concurrent use cases, requirements, dependency declaration, and Camera2 interop. Source: https://developer.android.com/media/camera/camerax/architecture

## Signature / Usage

```kotlin
// CameraController: simplest way to use CameraX
val previewView: PreviewView = viewBinding.previewView
var cameraController = LifecycleCameraController(baseContext)
cameraController.bindToLifecycle(this)
cameraController.cameraSelector = CameraSelector.DEFAULT_BACK_CAMERA
previewView.controller = cameraController
```

```kotlin
// CameraProvider: more flexibility
val preview = Preview.Builder().build()
val viewFinder: PreviewView = findViewById(R.id.previewView)

// The use case is bound to an Android Lifecycle with the following code
val camera = cameraProvider.bindToLifecycle(lifecycleOwner, cameraSelector, preview)

// PreviewView creates a surface provider and is the recommended provider
preview.setSurfaceProvider(viewFinder.getSurfaceProvider())
```

```kotlin
// Bind multiple use cases in a single call, with one lifecycle owner
val camera = cameraProvider.bindToLifecycle(
        this as LifecycleOwner, cameraSelector, preview, imageCapture)
```

```kotlin
// Custom LifecycleOwner
class CustomLifecycle : LifecycleOwner {
    private val lifecycleRegistry: LifecycleRegistry

    init {
        lifecycleRegistry = LifecycleRegistry(this);
        lifecycleRegistry.markState(Lifecycle.State.CREATED)
    }
    ...
    fun doOnResume() {
        lifecycleRegistry.markState(State.RESUMED)
    }
    ...
    override val lifecycle: Lifecycle
        get() = lifecycleRegistry
}
```

```kotlin
// Camera2 interop: set the underlying Camera2 stream use case
Camera2Interop.Extender(previewBuilder).setStreamUseCase(videoCallStreamId)
```

```kotlin
// Dependencies (module build.gradle, Kotlin DSL)
dependencies {
    // CameraX core library using the camera2 implementation
    val camerax_version = "1.7.0"
    // The following line is optional, as the core library is included indirectly by camera-camera2
    implementation("androidx.camera:camera-core:${camerax_version}")
    implementation("androidx.camera:camera-camera2:${camerax_version}")
    // If you want to additionally use the CameraX Lifecycle library
    implementation("androidx.camera:camera-lifecycle:${camerax_version}")
    // If you want to additionally use the CameraX VideoCapture library
    implementation("androidx.camera:camera-video:${camerax_version}")
    // If you want to additionally use the CameraX View class
    implementation("androidx.camera:camera-view:${camerax_version}")
    // If you want to additionally add CameraX ML Kit Vision Integration
    implementation("androidx.camera:camera-mlkit-vision:${camerax_version}")
    // If you want to additionally use the CameraX Extensions library
    implementation("androidx.camera:camera-extensions:${camerax_version}")
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| Preview | use case | Accepts a surface for displaying a preview, such as a `PreviewView`. |
| ImageAnalysis | use case | Provides CPU-accessible buffers for analysis, such as machine learning. |
| ImageCapture | use case | Captures and saves a photo. |
| VideoCapture | use case | Captures video and audio. |
| CameraController | API model | Provides most core functionality in one class; handles initialization, use case management, target rotation, tap-to-focus, pinch-to-zoom. Concrete class: `LifecycleCameraController`. Default use cases: `Preview`, `ImageCapture`, `ImageAnalysis`; change with `setEnabledUseCases()`. Requires `PreviewView`. |
| CameraProvider | API model | Developer handles more setup (output image rotation, `ImageAnalysis` output format, custom `Surface`). Use cases configured with `set()` methods and finalized with `build()`. |
| Camera2CameraInfo | interop | Reads the underlying `CameraCharacteristics`. |
| Camera2CameraControl | interop | Sets properties on the underlying `CaptureRequest`, such as the auto-focus mode. |
| Camera2Interop.Extender | interop | Extends a CameraX `UseCase` to set `CaptureRequest` properties and extra controls such as the stream use case. |

## Notes

- Requirements: the source page (retrieved 2026-12-10) states that CameraX requires Android 7.0 (API level 24) and higher; the `camera-core` 1.7.0 `AndroidManifest.xml` declares `minSdkVersion="24"` (measured from the Google Maven AAR). Earlier CameraX pages and releases say API 21 (default minSdk moved from 21 to 23 in 1.5.0-rc01). For lifecycle-aware activities, use `FragmentActivity` or `AppCompatActivity`.
- Permissions: `CAMERA`. The source page states that saving images to files also requires `WRITE_EXTERNAL_STORAGE` except on Android 10 or later; this applies only when writing to shared external storage on Android 9 (API 28) and lower. Saving to app-specific directories (`filesDir`, `getExternalFilesDir()` on API 19+) or via MediaStore on Android 10+ needs no storage permission (see the android-data skill's app-specific storage page).
- Custom LifecycleOwner: the source page shows `override fun getLifecycle()` (pre-Lifecycle 2.6 form); since androidx.lifecycle 2.6.0 `LifecycleOwner` is a Kotlin interface exposing `val lifecycle`, so Kotlin implementations override the property instead. (Java implementations still implement `getLifecycle()`.)
- Dependencies: add the `google()` repository in `settings.gradle`; the source page also adds Java 1.8 `compileOptions` (and `kotlinOptions { jvmTarget = "1.8" }` for Kotlin projects) to the `android` block. The artifact version shown on the source page is `1.7.0` (stable, released 2026-11-18; retrieved 2026-12-10). CameraX 1.7.0 and higher is compiled to Java 11 bytecode (the default target of Android Gradle plugin 9.0 and higher), so if the app sets a Java or Kotlin JVM target (`targetCompatibility` in `compileOptions` or `jvmTarget` in `kotlin { compilerOptions { ... } }`), set it to 11 or higher; the Java 1.8 `compileOptions` mentioned for earlier versions no longer applies.
- Source: https://developer.android.com/media/camera/camerax/architecture (retrieved 2026-12-10); https://developer.android.com/jetpack/androidx/releases/camera
- Lifecycles: CameraX observes a lifecycle to decide when to open the camera, create a capture session, and stop/shut down. For use cases that cannot be combined, group compatible use cases into separate fragments and switch between them, or create a custom lifecycle component to control the camera manually.
- If view and camera use case lifecycle owners are decoupled (custom lifecycle or retained fragment), unbind all use cases with `ProcessCameraProvider.unbindAll()` or individually.
- Concurrent use cases: it is better to bind all use cases with a single `bindToLifecycle()` call. CameraX allows simultaneous use of one instance each of `Preview`, `VideoCapture`, `ImageAnalysis`, and `ImageCapture`. Every use case can work on its own (e.g. record video without preview).
- With extensions enabled, only the `ImageCapture` + `Preview` combination is guaranteed; adding `ImageAnalysis` may be impossible depending on OEM implementation, and extensions cannot be enabled for `VideoCapture`.
- Some cameras support a combination at lower resolutions but not at higher ones.
- On devices with camera hardware level `FULL` or lower, combining `Preview`, `VideoCapture`, and either `ImageCapture` or `ImageAnalysis` may force CameraX to duplicate the `PRIV` stream (stream sharing), at the cost of slightly higher latency and reduced battery life. The hardware level can be read via `Camera2CameraInfo` (`INFO_SUPPORTED_HARDWARE_LEVEL`).
- An incompatible combination throws a runtime error the first time `createCaptureSession()` is called; adding use cases to a running session may require reconfiguration and cause a visible glitch.
- Camera2 interop APIs are marked Experimental (`ExperimentalCamera2Interop`) on the source page; values set override any values CameraX sets. Use only when necessary and test additionally. Source inconsistency: since CameraX 1.7.0 `Camera2Interop.Extender`, `Camera2CameraControl`, `Camera2CameraInfo` and `CaptureRequestOptions` are `@Deprecated` in `camera-camera2` 1.7.0 (checked in camera-camera2-1.7.0-sources.jar) in favor of the V2 `camera2Interop { }` / `Camera2Interop.forUseCase()` API, which needs no opt-in; see camera2-interop.
- The Java samples in the source page contain typos (e.g. escaped generics); prefer the Kotlin snippets.

## Related

- [ProcessCameraProvider](./process-camera-provider.md)
- [CameraController / LifecycleCameraController](./camera-controller.md)
- [PreviewView](./preview-view.md)
- [Camera permissions](./camera-permissions.md)
- [Migrate Camera1 to CameraX](./camera1-to-camerax.md)
