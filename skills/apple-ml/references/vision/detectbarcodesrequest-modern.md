# DetectBarcodesRequest (modern)

Modern async/await replacement for `VNDetectBarcodesRequest`, introduced in iOS 18. Detects barcodes in an image and returns `BarcodeObservation` results.

## Signature / Usage

```swift
var request = DetectBarcodesRequest()
request.symbologies = [.qr, .ean13]

let handler = ImageRequestHandler(cgImage, orientation: nil)
let observations = try await handler.perform(request)

for barcode in observations {
    print(barcode.payloadString ?? "")
}
```

## Options / Props

| Property | Type | Description |
|----------|------|-------------|
| `symbologies` | `[BarcodeSymbology]` | The barcode symbologies that the request detects |
| `supportedSymbologies` | `[BarcodeSymbology]` | The collection of barcode symbologies the request can recognize |
| `coalescesCompositeSymbologies` | `Bool` | Whether the request coalesces multiple codes into one |
| `revision` | `DetectBarcodesRequest.Revision` | The algorithm or implementation the request uses |

## Notes

- iOS 18.0+ / macOS 15.0+ / tvOS 18.0+ / visionOS 2.0+ / watchOS 27.0+
- `struct` (value type), unlike class-based `VNDetectBarcodesRequest`.
- For Foundation Models integration, `BarcodeReaderTool` ("a tool that scans machine-readable codes in an image", iOS 27.0+) is a separate type; see [BarcodeReaderTool](./barcodereadertool.md).
- File name carries the `-modern` suffix to avoid collision with `vndetectbarcodesrequest.md` (legacy VN-prefixed API).
- Source: https://developer.apple.com/documentation/vision/detectbarcodesrequest (retrieved 2026-12-24)

## Related

- [VNDetectBarcodesRequest](./vndetectbarcodesrequest.md)
- [ImageRequestHandler](./imagerequesthandler.md)
