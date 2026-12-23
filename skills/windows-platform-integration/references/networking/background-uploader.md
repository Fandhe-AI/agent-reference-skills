# BackgroundUploader

Configures a background upload before creating the `UploadOperation` via `CreateUpload`. Windows manages the transfer separately from the app process. Requires an AppContainer app with package identity (such as a UWP app).

## Signature / Usage

`UploadFileAsync` (sends the file as the body of a POST request) and its response check, excerpted from the `FileTransfers` helper class on the official page.

```csharp
public static async Task UploadFileAsync(
    Uri destination,
    StorageFile file,
    CancellationToken cancellationToken,
    IProgress<UploadOperation> progress)
{
    cancellationToken.ThrowIfCancellationRequested();
    var uploader = new BackgroundUploader
    {
        CostPolicy = BackgroundTransferCostPolicy.Default
    };

    UploadOperation upload = uploader.CreateUpload(destination, file);
    await upload.StartAsync().AsTask(cancellationToken, progress);
    EnsureSuccessfulResponse(upload.GetResponseInformation());
}
```

```csharp
private static void EnsureSuccessfulResponse(ResponseInformation response)
{
    if (response.StatusCode < 200 || response.StatusCode >= 300)
    {
        throw new InvalidOperationException(
            $"The server returned status code {response.StatusCode}.");
    }
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `CostPolicy` | `BackgroundTransferCostPolicy` | Set before creating an operation. |
| `ServerCredential` / `ProxyCredential` | `PasswordCredential` | Authentication credentials; configure before creating the operation. |
| `Method` | `String` | HTTP method for the upload; defaults to POST. Use PUT only if the endpoint supports it. |
| `TransferGroup` | `BackgroundTransferGroup` | Group the operation belongs to. |
| `CreateUpload(Uri, IStorageFile)` | method | Creates an `UploadOperation` for the given destination URI and source file. |
| `CreateUploadAsync(Uri, IIterable<BackgroundTransferContentPart>, ...)` | method | Creates a multipart upload from one or more content parts. |
| `CreateUploadFromStreamAsync(Uri, IInputStream)` | method | Creates an upload sourced from an input stream. |
| `GetCurrentUploadsAsync()` / `GetCurrentUploadsForTransferGroupAsync(BackgroundTransferGroup)` | method | Enumerates persisted uploads; call at app startup to reattach. |
| `SetRequestHeader(String, String)` | method | Sets an HTTP request header for the upload. |

## Notes

- Namespace: `Windows.Networking.BackgroundTransfer` (WinRT). Package identity alone isn't sufficient: a normal full-trust WinUI 3 desktop app can't use these APIs, even when packaged as MSIX. Use BITS in full-trust desktop apps.
- Declare the required network capabilities in the package manifest, such as `internetClient` for public internet access.
- POST uploads (the default) are terminated when the app exits. PUT uploads can persist for a later app session. Enumerate persisted operations on the next launch.
- Don't create more than 200 combined download and upload operations at a time; exceeding this limit can leave the transfer queue unusable.
- An upload doesn't expose app-controlled pause and resume methods. Canceling the token passed to `AsTask` cancels the underlying transfer.
- FTP supports downloads only.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/networking/background-transfers (ms.date 2026-12-15; fetched 2026-12-23).

## Related

- [BackgroundDownloader](./background-downloader.md)
- [DownloadOperation](./download-operation.md)
