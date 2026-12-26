# PHAssetResourceUploadJob

An object that represents a request to upload an asset resource.

## Signature / Usage

```swift
class PHAssetResourceUploadJob
class func fetchJobs(action: PHAssetResourceUploadJob.Action, options: PHFetchOptions?) -> PHFetchResult<PHAssetResourceUploadJob>
class var jobLimit: Int { get }

class PHAssetResourceUploadJobChangeRequest
convenience init?(for job: PHAssetResourceUploadJob)
class func creationRequestForJob(destination: URLRequest, resource: PHAssetResource) -> Self
class func creationRequestForDownloadJob(resource: PHAssetResource) -> Self
func acknowledge()
func retry(destination: URLRequest?)
func cancel()
```

```swift
private func createNewUploadJobs() async throws {
    let library = PHPhotoLibrary.shared()

    // Get unprocessed asset resources. Your implementation should query
    // for assets and filter against the uploaded set.
    let resources = getUnprocessedResources(from: library)

    // Return early if there are no resources to process.
    guard !resources.isEmpty else { return }

    for resource in resources {
        try await library.performChanges {
            // Create a URL request for your server.
            let url = URL(string: "https://api.example.com/upload")!
            var request = URLRequest(url: url)
            request.httpMethod = "POST"

            // Add authentication.
            request.setValue("YOUR_AUTH_TOKEN", forHTTPHeaderField: "Authorization")

            // Add resource metadata.
            request.setValue(resource.originalFilename, forHTTPHeaderField: "X-Filename")

            // Create the upload job.
            let jobRequest = PHAssetResourceUploadJobChangeRequest.creationRequestForJob(
                destination: request,
                resource: resource
            )

            // Use the placeholder to obtain the local identifier for tracking.
            if let jobID = jobRequest.placeholderForCreatedAssetResourceUploadJob?.localIdentifier {
                trackUploadJob(resource.assetLocalIdentifier, jobID: jobID)
            }
        }
    }
}
```

Retry or acknowledge failed jobs:

```swift
private func retryFailedJobs() async throws {
    let library = PHPhotoLibrary.shared()
    let retryableJobs = PHAssetResourceUploadJob.fetchJobs(action: .retry, options: nil)

    for i in 0..<retryableJobs.count {
        let job = retryableJobs.object(at: i)

        // Inspect the error to determine whether to retry or acknowledge the upload job.
        if let error = job.error as? URLError,
            error.code == .badServerResponse ||
            error.code == .userAuthenticationRequired {
            // Permanent error; acknowledge instead of retrying.
            try await library.performChanges {
                guard let request = PHAssetResourceUploadJobChangeRequest(for: job) else {
                    return
                }
                request.acknowledge()
            }
            continue
        }

        try await library.performChanges {
            guard let request = PHAssetResourceUploadJobChangeRequest(for: job) else {
                return
            }

            // Option 1: Retry with the original destination.
            request.retry(destination: nil)

            // Option 2: Provide a new destination; for example, with refreshed authorization.
            // let newDestination = buildDestination(forUploadJob: job)
            // request.retry(destination: newDestination)
        }
    }
}
```

## Options / Props

| Member | Minimum OS (iOS / iPadOS; Mac Catalyst / macOS) | Description |
| --- | --- | --- |
| `PHAssetResourceUploadJob`, `fetchJobs(action:options:)`, `jobLimit` | 26.1; 27.0 | Jobs and the limit on unacknowledged jobs. |
| `Action` (`acknowledge`, `retry`, `process`) | enum 26.1; 27.0 (`process` case: iOS / Mac Catalyst 26.5) | Selects jobs: finished, retryable (failed, not yet retried), or `registered` / `pending`. |
| `State` (`registered`, `pending`, `succeeded`, `failed`, `cancelled`) | enum 26.1; 27.0 (`cancelled`: iOS / Mac Catalyst 26.4) | Life cycle. |
| `type` / `Type` (`upload`, `downloadOnly`) | `type` 26.1; 27.0, `Type` 26.4; 27.0 | Upload or download-only. |
| `destination` | 26.1; 27.0 | `URLRequest` the resource is sent to. |
| `error`, `responseHeaderFields` | 26.4; Mac Catalyst 26.4, macOS 27.0 | Sanitized failure error; response headers with lowercased names. |
| `resource` | iOS / iPadOS / Mac Catalyst 26.1, deprecated 27.3 | Use `PHAssetResource.assetResource(forUploadJob:)`. |
| `PHAssetResource.assetResource(forUploadJob:)` | 27.0 | `class func assetResource(forUploadJob job: PHAssetResourceUploadJob) -> PHAssetResource?` |
| `acknowledge()`, `retry(destination:)`, `init(for:)`, `placeholderForCreatedAssetResourceUploadJob` | 26.1; 27.0 | Change request operations. |
| `creationRequestForJob(destination:resource:)`, `creationRequestForDownloadJob(resource:)`, `cancel()` | 26.4; Mac Catalyst 26.4, macOS 27.0 | Create upload or download-only jobs; cancel `registered` or `pending` jobs. |
| `createJob(destination:resource:)` | iOS / iPadOS / Mac Catalyst 26.1, deprecated 26.4 | Listed under "Deprecated" on the change request page. |

## Notes

- Create and change jobs only inside a `performChanges` / `performChangesAndWait` block.
- Acknowledge finished jobs to free the in-flight limit; exceeding it throws `limitExceeded`. Record the result before acknowledging, because the job record is then gone.
- Passing `nil` to `retry(destination:)` reuses the original destination; a retry counts toward the limit. Cancelled jobs are acknowledged automatically.
- Apple's article says `resource` is deprecated in iOS 27, while the symbol page shows 27.3.
- Sample code from Apple's article uses placeholder values (the URL and the `Authorization` value); supply your own credentials at run time and don't embed them in the app.
- The upload supports the draft IETF Resumable Uploads for HTTP protocol: the server answers an `OPTIONS` preflight with `200` and `Upload-Limit` (or `501` if unsupported) and sends `104 (Upload Resumption Supported)` with a `Location` header.

- Source: https://developer.apple.com/documentation/photos/phassetresourceuploadjob (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/photos/phassetresourceuploadjobchangerequest (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/photos/phassetresource/assetresource(foruploadjob:) (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/photokit/uploading-asset-resources-in-the-background (fetched 2026-12-26)

## Related

- [Background resource upload extension](./background-resource-upload.md)
- [PHAsset](./phasset.md)
