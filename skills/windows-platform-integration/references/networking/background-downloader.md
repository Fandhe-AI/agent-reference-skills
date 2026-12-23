# BackgroundDownloader

Configures a background download before creating the `DownloadOperation` via `CreateDownload`. Windows manages the transfer separately from the app process. Requires an AppContainer app with package identity (such as a UWP app).

## Signature / Usage

`DownloadFileAsync` and its response check, excerpted from the `FileTransfers` helper class on the official page.

```csharp
public static async Task DownloadFileAsync(
    Uri source,
    StorageFile destination,
    CancellationToken cancellationToken,
    IProgress<DownloadOperation> progress)
{
    cancellationToken.ThrowIfCancellationRequested();
    var downloader = new BackgroundDownloader
    {
        CostPolicy = BackgroundTransferCostPolicy.Default
    };

    DownloadOperation download = downloader.CreateDownload(source, destination);
    await download.StartAsync().AsTask(cancellationToken, progress);
    EnsureSuccessfulResponse(download.GetResponseInformation());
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
| `CostPolicy` | `BackgroundTransferCostPolicy` | Set before creating an operation; for example `UnrestrictedOnly` waits for an unrestricted network. |
| `ServerCredential` / `ProxyCredential` | `PasswordCredential` | Authentication credentials; configure before creating the operation. |
| `Method` | `String` | HTTP method for the download; defaults to GET. |
| `TransferGroup` | `BackgroundTransferGroup` | Group the operation belongs to, for grouped enumeration/prioritization. |
| `CreateDownload(Uri, IStorageFile)` / `CreateDownload(Uri, IStorageFile, IStorageFile)` | method | Creates a `DownloadOperation` for the given source URI and destination file. |
| `CreateDownloadAsync(Uri, IStorageFile, IInputStream)` | method | Creates a download that also uploads a request body from the given input stream. |
| `GetCurrentDownloadsAsync()` / `GetCurrentDownloadsForTransferGroupAsync(BackgroundTransferGroup)` | method | Enumerates persisted downloads; call at app startup to reattach. The parameterless method returns only transfers not associated with a group. |
| `SetRequestHeader(String, String)` | method | Sets an HTTP request header for the download. |

## Notes

- Namespace: `Windows.Networking.BackgroundTransfer` (WinRT). Package identity alone isn't sufficient: a normal full-trust WinUI 3 desktop app can't use these APIs, even when packaged as MSIX. Full-trust desktop apps use Background Intelligent Transfer Service (BITS), which has its own server and protocol requirements.
- Declare the required network capabilities in the package manifest, such as `internetClient` for public internet access.
- HTTP and HTTPS support uploads and downloads; FTP supports downloads only. Use HTTPS for sensitive data. For small requests likely to complete quickly, use `HttpClient`.
- Don't create more than 200 combined download and upload operations at a time; exceeding this limit can leave the transfer queue unusable.
- Concurrent downloads of the same URI aren't supported, even to different destination files (files can be truncated). Reject or serialize duplicate source URIs across new and reattached operations, including paused ones and across app instances.
- At startup, enumerate and attach to existing operations before creating replacements: use `StartAsync` only for an `Idle` operation that hasn't started, otherwise `AttachAsync`. Unobserved completed operations retain resources. Don't attach to the same operation repeatedly.
- A 2xx response is treated as success in the example; a completed network operation doesn't by itself mean the server accepted the request. Validate downloaded content before using it.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/networking/background-transfers (ms.date 2026-12-15; fetched 2026-12-23).

## Related

- [DownloadOperation](./download-operation.md)
- [BackgroundUploader](./background-uploader.md)
- [Windows.Web.Http vs System.Net.Http](./windows-vs-dotnet-http.md)
