# ARCamera

Provides position, orientation, and imaging parameters of the device camera for a given `ARFrame`.

## Signature / Usage

```swift
func session(_ session: ARSession, didUpdate frame: ARFrame) {
    let camera = frame.camera
    guard camera.trackingState == .normal else { return }
    let transform = camera.transform
    let projection = camera.projectionMatrix
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `transform` | `simd_float4x4` | Camera position and orientation in world coordinate space |
| `eulerAngles` | `simd_float3` | Orientation as roll, pitch, and yaw |
| `trackingState` | `ARCamera.TrackingState` | Quality of position tracking (`.normal`, `.limited`, `.notAvailable`) |
| `trackingStateReason` | `ARCamera.TrackingStateReason` | Reason for limited tracking (initializing, excessiveMotion, etc.) |
| `imageResolution` | `CGSize` | Pixel dimensions of the captured camera image |
| `intrinsics` | `simd_float3x3` | Matrix converting between 2D camera plane and 3D world space |
| `projectionMatrix` | `simd_float4x4` | Projection matrix for rendering 3D content matching the captured image |
| `exposureDuration` | `TimeInterval` | Exposure duration for motion-blur rendering |
| `exposureOffset` | `Float` | Exposure offset for custom lighting in shaders |

## Notes

- iOS 11.0+, iPadOS 11.0+. The type page's platform metadata lists no Mac Catalyst version, but the declaration on the same page includes Mac Catalyst among its platforms.
- Not instantiated directly; always obtained from `ARFrame.camera`.
- For custom near/far clipping planes (iOS 27.0+, iPadOS 27.0+): `func projectionMatrix(viewRotationAngle: CGFloat, viewportSize: CGSize, zNear: CGFloat, zFar: CGFloat) -> simd_float4x4`
- For 3D to 2D conversion (iOS 27.0+, iPadOS 27.0+): `func projectPoint(_ point: simd_float3, viewRotationAngle: CGFloat, viewportSize: CGSize) -> CGPoint`
- For 2D to 3D conversion (iOS 27.0+, iPadOS 27.0+): `@nonobjc func unprojectPoint(_ point: CGPoint, ontoPlane planeTransform: simd_float4x4, viewRotationAngle: CGFloat, viewportSize: CGSize) -> simd_float3?`
- The symbol pages for these three likewise list no Mac Catalyst version in their platform metadata, but their declarations include Mac Catalyst.
- When targeting releases earlier than 27.0, the orientation-based `projectionMatrix(for:viewportSize:zNear:zFar:)`, `projectPoint(_:orientation:viewportSize:)`, and `unprojectPoint(_:ontoPlane:orientation:viewportSize:)` remain the APIs to use; they are deprecated in iOS 27.0 and iPadOS 27.0.
- Basis for the deprecation: the Swift page was checked for `unprojectPoint(_:ontoPlane:orientation:viewportSize:)`; for the orientation-based `projectionMatrix` and `projectPoint`, it was checked on the Objective-C pages (`projectionMatrixForOrientation:viewportSize:zNear:zFar:`, `projectPoint:orientation:viewportSize:`), because the corresponding Swift symbol URLs returned 404 on 2026-12-23.
- Source: https://developer.apple.com/documentation/arkit/arcamera (platform availability only, fetched 2026-12-23 from the DocC JSON).
- Source: https://developer.apple.com/documentation/arkit/arcamera/projectionmatrix(viewrotationangle:viewportsize:znear:zfar:) (symbol page only, fetched 2026-12-23 from the DocC JSON).
- Source: https://developer.apple.com/documentation/arkit/arcamera/projectpoint(_:viewrotationangle:viewportsize:) (symbol page only, fetched 2026-12-23 from the DocC JSON).
- Source: https://developer.apple.com/documentation/arkit/arcamera/unprojectpoint(_:ontoplane:viewrotationangle:viewportsize:) (symbol page only, fetched 2026-12-23 from the DocC JSON).
- Source: https://developer.apple.com/documentation/arkit/arcamera/unprojectpoint(_:ontoplane:orientation:viewportsize:) (symbol page only, fetched 2026-12-23 from the DocC JSON).
- Source: https://developer.apple.com/documentation/arkit/arcamera/projectpoint:orientation:viewportsize: (Objective-C symbol page, fetched 2026-12-23 from the DocC JSON).
- Source: https://developer.apple.com/documentation/arkit/arcamera/projectionmatrixfororientation:viewportsize:znear:zfar: (Objective-C symbol page, fetched 2026-12-23 from the DocC JSON).

## Related

- [ARFrame](./arframe.md)
- [ARSession](./arsession.md)
