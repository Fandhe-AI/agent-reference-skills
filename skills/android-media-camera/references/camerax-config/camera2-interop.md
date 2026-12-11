# Camera2 Interop (Camera2Interop, Camera2CameraControl, Camera2CameraInfo)

Utilities for interoperating with the underlying `android.hardware.camera2` APIs from CameraX: writing custom `CaptureRequest` options via `Camera2Interop.Extender` (build-time) or `Camera2CameraControl` (runtime), and reading `CameraCharacteristics` via `Camera2CameraInfo`.

## Signature / Usage

```kotlin
// Build-time: attach Camera2 options to a use case builder
val previewBuilder = Preview.Builder()
Camera2Interop.Extender(previewBuilder)
    .setCaptureRequestOption(CaptureRequest.CONTROL_AWB_MODE, CameraMetadata.CONTROL_AWB_MODE_CLOUDY_DAYLIGHT)

// Runtime: apply Camera2 options after binding, with priority over CameraX
val camera2Control = Camera2CameraControl.from(camera.cameraControl)
camera2Control.addCaptureRequestOptions(
    CaptureRequestOptions.Builder()
        .setCaptureRequestOption(CaptureRequest.CONTROL_AF_MODE, CameraMetadata.CONTROL_AF_MODE_OFF)
        .build()
)

// Read Camera2 characteristics
val hardwareLevel = Camera2CameraInfo.from(camera.cameraInfo)
    .getCameraCharacteristic(CameraCharacteristics.INFO_SUPPORTED_HARDWARE_LEVEL)
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `Camera2Interop.Extender(builder).setCaptureRequestOption(key, value)` | `Extender<T>` | — | Sets a `CaptureRequest.Key`/value pair on the use case builder, potentially overriding CameraX's internal settings. |
| `Extender.setCaptureRequestTemplate(templateType)` | `Extender<T>` | — | Sets the `CameraDevice` template type (mainly for `ImageCapture`). |
| `Extender.setStreamUseCase(streamUseCase)` | `Extender<T>` | — | Sets the stream use case flag for the surface. Requires API 33+. |
| `Extender.setDeviceStateCallback(stateCallback)` / `setSessionStateCallback(...)` / `setSessionCaptureCallback(...)` | `Extender<T>` | — | Registers raw Camera2 callbacks. |
| `Extender.setPhysicalCameraId(cameraId)` | `Extender<T>` | — | Targets output at a specific physical camera. Requires API 28+. |
| `Camera2CameraControl.from(cameraControl)` | static | — | Retrieves the Camera2-specific control; throws `IllegalArgumentException` if CameraX was not initialized with `Camera2Config`. |
| `addCaptureRequestOptions(bundle: CaptureRequestOptions)` | `ListenableFuture<Void?>` | — | Merges new options into the currently applied set (overwrites conflicts). |
| `clearCaptureRequestOptions()` | `ListenableFuture<Void?>` | — | Clears all options applied via `Camera2CameraControl`. |
| `getCaptureRequestOptions()` | `CaptureRequestOptions` | — | Returns currently applied options (excludes device/template/CameraX defaults). |
| `Camera2CameraInfo.from(cameraInfo)` | static | — | Retrieves Camera2-specific info; throws `IllegalArgumentException` if unavailable. |
| `getCameraCharacteristic(key)` | `T?` | — | Reads a `CameraCharacteristics.Key`, consistent with `CameraManager.getCameraCharacteristics()`. |
| `getCameraId()` | `String` | — | The underlying Camera2 camera ID; throws `IllegalStateException` if unavailable. |
| `CaptureRequestOptions.Builder.setCaptureRequestOption(key, value)` / `clearCaptureRequestOption(key)` | `Builder` | — | Builds a bundle of `CaptureRequest` key/value pairs. |

## Notes

- This is Android CameraX (Kotlin, `androidx.camera`) — distinct from the same-named AVFoundation / Three.js / Blender API.
- `Camera2CameraControl` options take priority over CameraX's own 3A control (e.g. `CameraControl.startFocusAndMetering`).
- The V1 APIs documented above (`Camera2Interop.Extender`, `Camera2CameraControl`, `Camera2CameraInfo`, `CaptureRequestOptions`) are gated behind the `@ExperimentalCamera2Interop` opt-in annotation and, since CameraX 1.7.0, are `@Deprecated`.
- Only usable when CameraX is initialized with the Camera2 implementation (`Camera2Config`), not `CameraPipeConfig`.
- Artifact: `androidx.camera:camera-camera2`.

### CameraX 1.7.0 (stable, 2026-11-18)

- Camera2 Interop V2 is stable and needs no `@ExperimentalCamera2Interop` opt-in. Java factories on `Camera2Interop`: `forUseCase()`, `forImageCapture()`, `forSessionConfig()`, `forCameraControl()`, passed to `setInterop()` on `Preview.Builder` / `ImageCapture.Builder` / `ImageAnalysis.Builder` / `VideoCapture.Builder` / `SessionConfig.Builder`, or to `CameraControl.applyInteropAsync()`. Kotlin: `camera2Interop { ... }` extension blocks, `CameraControl.applyCamera2Interop { ... }` (suspend) and `applyCamera2InteropAsync { ... }`.
- Scope classes `UseCaseCamera2Interop`, `ImageCaptureCamera2Interop`, `SessionConfigCamera2Interop` and `CameraControlCamera2Interop` expose `OutputConfiguration` / `SessionConfiguration` settings (stream use case, mirror mode, dynamic range profile, physical camera ID, surface group ID, timestamp base, session parameters, state callbacks).
- Replacements for V1: `Camera2Interop.getCameraId(cameraInfo)` / `cameraInfo.cameraId` and `Camera2Interop.getCameraCharacteristics(cameraInfo)` / `cameraInfo.cameraCharacteristics` replace `Camera2CameraInfo.from(...)`; `Camera2Interop.getCameraSelectorFromCameraId(id)` / `String.toCameraSelector()` and `getCameraFilterFromCameraId(id)` are new.
- The `*Camera2Interop` scope types are `abstract class`es in 1.7.0 (converted from interfaces in 1.7.0-rc01; checked in camera-camera2-1.7.0-sources.jar).
- Source: https://developer.android.com/jetpack/androidx/releases/camera (CameraX 1.7.0 release notes, 2026-11-18; retrieved 2026-12-10)

## Related

- [CameraControl](./camera-control.md)
- [CameraInfo](./camera-info.md)
- [CameraXConfig](./camerax-config.md)
