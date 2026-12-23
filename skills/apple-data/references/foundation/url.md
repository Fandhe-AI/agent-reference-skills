# URL

A value type (struct) that identifies the location of a resource — remote or local. The preferred way to refer to file-system paths on Apple platforms.

## Signature / Usage

```swift
// Remote URL
let url = URL(string: "https://example.com/api/users")!

// File URL
let fileURL = URL(filePath: "/Users/me/Documents/file.txt")

// Common directories (Swift 5.9+)
let docs = URL.documentsDirectory

// Path manipulation
let child = url.appending(path: "detail").appending(queryItems: [URLQueryItem(name: "id", value: "42")])
```

## Options / Props

| Initializer / Property | Type | Description |
|------------------------|------|-------------|
| `init?(string:)` | `URL?` | Parse from a string |
| `init(filePath:directoryHint:)` | `URL` | Create a file URL |
| `init(fileURLWithPath:)` | `URL` | Create a file URL (legacy) |
| `scheme` | `String?` | URL scheme (e.g., `"https"`) |
| `host(percentEncoded:)` | `String?` | Host component |
| `port` | `Int?` | Port number |
| `path(percentEncoded:)` | `String?` | Path component |
| `query(percentEncoded:)` | `String?` | Query string |
| `fragment(percentEncoded:)` | `String?` | Fragment |
| `lastPathComponent` | `String` | Last path segment |
| `pathExtension` | `String` | File extension |
| `isFileURL` | `Bool` | Whether this is a file URL |
| `absoluteString` | `String` | Full URL string |
| `standardized` | `URL` | Resolved `.` and `..` components |
| `appending(path:)` | `URL` | New URL with path appended |
| `appending(component:)` | `URL` | Append a single path component |
| `appending(queryItems:)` | `URL` | New URL with query items appended |
| `deletingLastPathComponent()` | `URL` | Parent URL |
| `deletingPathExtension()` | `URL` | URL without extension |
| `appendingPathExtension(_:)` | `URL` | URL with extension added |
| `checkResourceIsReachable()` | `Bool` | Whether resource is accessible (throws) |
| `resourceValues(forKeys:)` | `URLResourceValues` | File system metadata |
| `startAccessingSecurityScopedResource()` | `Bool` | Begin access to security-scoped URL |
| `resourceBytes` | `URL.AsyncBytes` | Async byte sequence |
| `lines` | `AsyncLineSequence` | Async line sequence |

**Common directory statics (iOS 16+, macOS 13+):**
`URL.documentsDirectory`, `.cachesDirectory`, `.temporaryDirectory`, `.applicationSupportDirectory`, `.libraryDirectory`, `.homeDirectory`

## Notes

- Available iOS 8.0+, macOS 10.10+.
- Conforms to `Codable`, `Hashable`, `Transferable`, `Sendable`.
- Bridges to `NSURL`.
- Prefer URL-based APIs over string paths for file-system access.

### Listed as deprecated in 27.3 (DocC)

DocC gives `deprecatedAt` 27.3 for these members. Replacements as given by the official pages and the SDK declarations:

| Listed as deprecated | Use instead |
|------------|-------------|
| `init(fileURLWithPath:)`, `init(fileURLWithPath:isDirectory:)`, `init(fileURLWithPath:relativeTo:)`, `init(fileURLWithPath:isDirectory:relativeTo:)` | `init(filePath:directoryHint:relativeTo:)` |
| `host`, `path`, `user`, `password`, `query`, `fragment` (properties) | `host(percentEncoded:)`, `path(percentEncoded:)`, `user(percentEncoded:)`, `password(percentEncoded:)`, `query(percentEncoded:)`, `fragment(percentEncoded:)` |
| `appendPathComponent(_:)`, `appendPathComponent(_:isDirectory:)` | `append(path:directoryHint:)` |
| `appendingPathComponent(_:)`, `appendingPathComponent(_:isDirectory:)` | `appending(path:directoryHint:)` |

Adapted (not in the official docs): the snippet below is composed from the replacement signatures in the table, not copied from an official example.

```swift
let fileURL = URL(filePath: "/Users/me/Documents/file.txt")
let child = fileURL.appending(path: "notes.txt", directoryHint: .notDirectory)
```

- Also listed as deprecated in 27.3 by DocC: `URLComponents.percentEncodedHost` (use `encodedHost`), `URLSession.streamTask(with:)` (use `nw_connection_t` in Network framework instead), `URLResourceValues.typeIdentifier` (use `contentType`, which needs `import UniformTypeIdentifiers`), and `URLSessionConfiguration.tlsMinimumSupportedProtocol` / `tlsMaximumSupportedProtocol` (use `tlsMinimumSupportedProtocolVersion` / `tlsMaximumSupportedProtocolVersion`)
- The 27.3 SDK declares the Swift members above with `deprecated: 100000.0`, and `streamTask(with:)` and the TLS protocol properties with `API_TO_BE_DEPRECATED` in the C header. This announces a future deprecation; the version that deprecates them is not fixed. Use the replacements in new code
- Source: https://developer.apple.com/documentation/foundation/url/init(fileurlwithpath:) , https://developer.apple.com/documentation/foundation/url/appendingpathcomponent(_:) , https://developer.apple.com/documentation/foundation/url/path , https://developer.apple.com/documentation/foundation/urlcomponents/percentencodedhost , https://developer.apple.com/documentation/foundation/urlsession/streamtask(with:) , https://developer.apple.com/documentation/foundation/urlresourcevalues/typeidentifier , https://developer.apple.com/documentation/foundation/urlsessionconfiguration/tlsminimumsupportedprotocol , https://developer.apple.com/documentation/foundation/urlsessionconfiguration/tlsmaximumsupportedprotocol , https://developer.apple.com/documentation/foundation/url/user , https://developer.apple.com/documentation/foundation/url/password , https://developer.apple.com/documentation/foundation/url/query , https://developer.apple.com/documentation/foundation/url/fragment , https://developer.apple.com/documentation/foundation/url/host , https://developer.apple.com/documentation/foundation/url/appendpathcomponent(_:) , https://developer.apple.com/documentation/foundation/url/appendpathcomponent(_:isdirectory:) , https://developer.apple.com/documentation/foundation/url/appendingpathcomponent(_:isdirectory:) , https://developer.apple.com/documentation/foundation/url/init(fileurlwithpath:isdirectory:) , https://developer.apple.com/documentation/foundation/url/init(fileurlwithpath:relativeto:) , https://developer.apple.com/documentation/foundation/url/init(fileurlwithpath:isdirectory:relativeto:) (fetched 2026-12-23, DocC JSON, iOS 27.3 SDK)

## Related

- [URLComponents](./urlcomponents.md)
- [URLRequest](./urlrequest.md)
- [URLSession](./urlsession.md)
- [FileManager](./filemanager.md)
