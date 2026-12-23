# DownloadOperation

Represents and performs an asynchronous background download operation created via `BackgroundDownloader.CreateDownload`.

## Signature / Usage

Progress reporting, cancellation, and error handling. `FileTransfers.DownloadFileAsync` is the helper shown in [BackgroundDownloader](./background-downloader.md).

```csharp
using System;
using System.Diagnostics;
using System.Threading;
using System.Threading.Tasks;
using Windows.Networking.BackgroundTransfer;
using Windows.Storage;
using Windows.Web;

public static async Task DownloadExampleAsync(
    Uri source, StorageFile destination, CancellationToken cancellationToken)
{
    var progress = new Progress<DownloadOperation>(download =>
    {
        var current = download.Progress;
        Debug.WriteLine(
            $"{current.BytesReceived} / {current.TotalBytesToReceive} bytes; " +
            current.Status);
    });

    try
    {
        await FileTransfers.DownloadFileAsync(
            source, destination, cancellationToken, progress);
        Debug.WriteLine($"Downloaded to {destination.Path}");
    }
    catch (OperationCanceledException)
    {
        Debug.WriteLine("Download canceled.");
    }
    catch (Exception ex)
    {
        WebErrorStatus status = BackgroundTransferError.GetStatus(ex.HResult);
        Debug.WriteLine($"Download failed: {status}; {ex.Message}");
        throw;
    }
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `Guid` | `String` | Unique identifier for the operation, stable for its lifetime. |
| `Progress` | `BackgroundDownloadProgress` | Current transfer progress (bytes received/total, status). |
| `ResultFile` | `IStorageFile` | The destination file supplied when the download was created. |
| `RequestedUri` | `Uri` | Source URI of the download. |
| `CostPolicy` | `BackgroundTransferCostPolicy` | Cost policy for the download. |
| `CurrentWebErrorStatus` | `WebErrorStatus` | Current error status, if any, observable during the download's lifetime. |
| `StartAsync()` | method | Starts the download. |
| `AttachAsync()` | method | Reattaches to monitor progress/completion of an enumerated download. |
| `Pause()` / `Resume()` | method | Pauses/resumes the download; check `Progress.Status` before changing state. Resuming requires the server to accept range requests. |
| `GetDownloadedRanges()` | method | Returns the file ranges downloaded so far. |
| `SetRequestHeader(String, String)` / `RemoveRequestHeader(String)` | method | Sets/removes an HTTP request header on the operation. |
| `RangesDownloaded` | event | Provides incremental download progress. |

## Notes

- Namespace: `Windows.Networking.BackgroundTransfer` (WinRT). Same prerequisites as `BackgroundDownloader` (AppContainer app with package identity and network capabilities).
- `TotalBytesToReceive` can be zero when the server hasn't supplied the content length; don't calculate a percentage unless the total is known.
- On reattach, use `StartAsync` for an operation in the `Idle` state that hasn't started, and `AttachAsync` for other states. Attaching doesn't resume an operation you explicitly paused.
- Canceling the `CancellationToken` passed to `AsTask` cancels the underlying transfer, not only the wait. Don't use a token that is canceled automatically when the window closes if the operation should survive to a later session.
- To run code when transfers finish while the app isn't running, use a `BackgroundTransferCompletionGroup` with a registered background task; foreground handlers and the task can both run, in an unspecified order.
- New connections time out after 5 minutes if not established; requests without a response within 2 minutes are aborted, with up to 3 automatic retries when internet connectivity is available.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/networking/background-transfers (ms.date 2026-12-15; fetched 2026-12-23).

## Related

- [BackgroundDownloader](./background-downloader.md)
- [BackgroundUploader](./background-uploader.md)
