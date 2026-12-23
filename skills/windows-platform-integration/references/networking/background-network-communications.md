# Network communications in the background (desktop apps, SocketActivityTrigger / ControlChannelTrigger)

How to keep a network operation running depends on the app model, not on whether its window is visible. Windows App SDK desktop apps aren't automatically suspended when they leave the foreground; UWP apps have a suspension lifecycle and can use system-brokered mechanisms for supported scenarios.

## Signature / Usage

### Desktop apps

In a running desktop app, use asynchronous HTTP, socket, or WebSocket operations directly. You don't need a `ControlChannelTrigger` or socket broker solely because the user switches to another app. This helper receives WebSocket data while the process remains alive; it uses .NET APIs and doesn't depend on a XAML framework or package identity.

```csharp
using System;
using System.Net.WebSockets;
using System.Threading;
using System.Threading.Tasks;

public static async Task<(WebSocketCloseStatus? Status, string Description)> ReceiveWebSocketAsync(
    Uri server,
    Func<ReadOnlyMemory<byte>, WebSocketMessageType, bool, Task> onChunk,
    CancellationToken cancellationToken)
{
    if (server.Scheme != "wss")
    {
        throw new ArgumentException("Use a secure wss:// endpoint.", nameof(server));
    }

    using var socket = new ClientWebSocket();
    await socket.ConnectAsync(server, cancellationToken);
    byte[] buffer = new byte[8192];

    while (socket.State == WebSocketState.Open)
    {
        ValueWebSocketReceiveResult result = await socket.ReceiveAsync(
            buffer.AsMemory(), cancellationToken);
        if (result.MessageType == WebSocketMessageType.Close)
        {
            var close = (socket.CloseStatus, socket.CloseStatusDescription);
            await socket.CloseOutputAsync(
                WebSocketCloseStatus.NormalClosure, "", cancellationToken);
            return close;
        }

        await onChunk(
            buffer.AsMemory(0, result.Count),
            result.MessageType,
            result.EndOfMessage);
    }

    return (socket.CloseStatus, socket.CloseStatusDescription);
}
```

### UWP apps

The snippets below are separate excerpts from the UWP socket-broker scenario, not one continuous flow. Register a background task for a `SocketActivityTrigger`:

```csharp
var socketTaskBuilder = new BackgroundTaskBuilder();
socketTaskBuilder.Name = _backgroundTaskName;
socketTaskBuilder.TaskEntryPoint = _backgroundTaskEntryPoint;
var trigger = new SocketActivityTrigger();
socketTaskBuilder.SetTrigger(trigger);
_task = socketTaskBuilder.Register();
```

Call `EnableTransferOwnership` before binding the socket:

```csharp
_tcpListener = new StreamSocketListener();

// Note that EnableTransferOwnership() should be called before bind,
// so that tcpip keeps required state for the socket to enable connected
// standby action. Background task Id is taken as a parameter to tie wake pattern
// to a specific background task.
_tcpListener.EnableTransferOwnership(_task.TaskId, SocketActivityConnectedStandbyAction.Wake);
_tcpListener.ConnectionReceived += OnConnectionReceived;
await _tcpListener.BindServiceNameAsync("my-service-name");
```

Transfer the socket to the broker when the app suspends:

```csharp
// declare int _transferOwnershipCount as a field.

private async System.Threading.Tasks.Task TransferOwnershipAsync(
    StreamSocketListener tcpListener)
{
    await tcpListener.CancelIOAsync();

    var dataWriter = new DataWriter();
    ++_transferOwnershipCount;
    dataWriter.WriteInt32(_transferOwnershipCount);
    var context = new SocketActivityContext(dataWriter.DetachBuffer());
    tcpListener.TransferOwnership(_socketId, context);
}

private async void OnSuspending(object sender, SuspendingEventArgs e)
{
    var deferral = e.SuspendingOperation.GetDeferral();
    try
    {
        await TransferOwnershipAsync(_tcpListener);
    }
    catch (Exception ex)
    {
        System.Diagnostics.Debug.WriteLine(
            $"Socket ownership transfer failed: {ex.Message}");
    }
    finally
    {
        deferral.Complete();
    }
}
```

In the background task, take a deferral, read the trigger details, handle the activation reason, and complete the deferral.

Adapted (not in the official docs): the separate official excerpts were joined into one block, with braces and indentation added. Only the `SocketActivity` case is shown; the table below describes the other reasons.

```csharp
var deferral = taskInstance.GetDeferral();
var details = taskInstance.TriggerDetails as SocketActivityTriggerDetails;
var socketInformation = details.SocketInformation;
switch (details.Reason)
{
    case SocketActivityTriggerReason.SocketActivity:
        var socket = socketInformation.StreamSocket;
        DataReader reader = new DataReader(socket.InputStream);
        reader.InputStreamOptions = InputStreamOptions.Partial;
        await reader.LoadAsync(250);
        var dataString = reader.ReadString(reader.UnconsumedBufferLength);
        ShowToast(dataString);
        socket.TransferOwnership(socketInformation.Id); /* Important! */
        break;
}
deferral.Complete();
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `SocketActivityTrigger` | trigger | UWP. Activates the background task when a packet arrives; for short-lived tasks. The task should terminate after the work to save power. |
| `ControlChannelTrigger` | trigger | UWP. Activates the background task when a packet arrives; for long-lived tasks. |
| `InternetAvailable` | condition | Added via `BackgroundTaskBuilder.AddCondition`; delays the task until the network stack is running. Saves power; not real-time activation. |
| `BackgroundTaskBuilder.IsNetworkRequested` | property | UWP background tasks that require networking. Requests network availability while the task runs, including supported connected-standby scenarios; doesn't override network or power policy. |
| `SocketActivityTriggerReason.SocketActivity` | reason | Traffic arrived; read the data, then transfer ownership back. |
| `SocketActivityTriggerReason.KeepAliveTimerExpired` | reason | Send data to keep the socket alive and restart the timer, then transfer ownership back. |
| `SocketActivityTriggerReason.SocketClosed` | reason | Re-establish the socket (call `EnableTransferOwnership`, connect), then transfer ownership of the new socket to the broker. |
| `TransferOwnership` | method | Defined separately on `DatagramSocket`, `StreamSocket`, and `StreamSocketListener`; call the one matching the socket type. |

## Notes

### Desktop apps

- The `ReceiveWebSocketAsync` callback receives chunks, not necessarily complete messages. Accumulate until `EndOfMessage` is true if the protocol needs a complete message, enforce a message-size limit, and copy retained data before the next receive reuses the buffer. Don't decode each chunk independently as UTF-8. Marshal UI updates through the window's `DispatcherQueue`.
- Inspect the returned close `Status` and `Description`; a completed close handshake doesn't necessarily mean normal completion. Treat the description as untrusted server text. Handle `WebSocketException` and `OperationCanceledException` at the call site. The example doesn't reconnect; design a bounded reconnection policy.
- This doesn't keep the process alive after exit or guarantee networking during sleep. For system-managed desktop file transfers use BITS (Background Transfer requires an AppContainer app). For activation without a running process, choose a supported notification or background-task model.

### UWP socket broker and control channel triggers

- Everything below applies to UWP apps. Declare the network and background-task capabilities and extensions the scenario needs. For `ControlChannelTrigger`, call `BackgroundExecutionManager.RequestAccessAsync` before creating the trigger.
- Use `SocketActivityTrigger` for `DatagramSocket`, `StreamSocket`, `StreamSocketListener`. CCT can be used for `StreamSocket` but uses more resources and might not work in Connected Standby.
- For the UWP brokered-background scenarios, WebSockets and supported HTTP transports use `ControlChannelTrigger`, not the socket broker. This isn't required for ordinary HTTP or WebSocket operations while a desktop process is running.
- Setup is one-time at startup: create a trigger, register the task, enable the socket for the broker. Transfer ownership when the app moves to an inactive state (for example in `OnSuspending`), and always return ownership to the broker after processing.
- ControlChannelTrigger with WebSockets (Windows SDK 10.0.15063.0 and later): keep a receive posted at all times; register `Windows.Networking.Sockets.WebSocketKeepAlive` as the `TaskEntryPoint` for the `KeepAliveTrigger`, both in source and in the package manifest.
- With `StreamWebSocket` and CCT, use the raw async pattern for reads (not `await` / Tasks) and post another read before returning from the completion callback. `DataReader.LoadAsync` isn't supported directly on the transport; pass the `IBuffer` from `InputStream.ReadAsync` to `DataReader.FromBuffer`. `MessageWebSocket` receive requests are unaffected.
- ControlChannelTrigger with HttpClient is the UWP-specific `System.Net.Http.RtcRequestFactory` integration (`System.Net.Http.Rtc.dll`), not the HttpClient programming model for .NET desktop apps; don't copy it into a WinUI 3 app. SSL isn't currently supported there. The `HttpClient` can't be passed to `UsingTransport`; pass an `HttpRequestMessage` created with `RtcRequestFactory.Create`.
- With CCT, `ControlChannelTrigger` creation fails if the app is not on the lock screen. Request a slot with `ControlChannelTriggerResourceType.RequestHardwareSlot` and call `WaitForPushEnabled()`; expect `HardwareSlotAllocated` or `SoftwareSlotAllocated`.
- ControlChannelTrigger with `IXMLHTTPRequest2`: the object lives for one request/response; create the CCT once and call `UsingTransport` repeatedly with a new `IXMLHTTPRequest2`, deleting the previous one. An initial test request may be needed to settle certificates, proxy/server authentication, and redirects.
- If the transferred socket was a `StreamSocketListener`, the task should check `SocketActivityInformation.SocketKind` (`SocketActivityKind`: `None`, `StreamSocketListener`, `DatagramSocket`, `StreamSocket`) and use `SocketActivityInformation.StreamSocketListener` to handle incoming connections. `SocketActivityInformation.StreamSocket` applies only when a connected `StreamSocket` was transferred.
- Official sample for the socket broker: SocketActivityStreamSocket in the Windows-universal-samples repository.
- Adapted from the official docs: the background task excerpts were joined into one block; the statements are unchanged.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/networking/network-communications-in-the-background (covers both the desktop and UWP snippets; ms.date 2026-12-15; fetched 2026-12-23).

## Related

- [Networking basics](./networking-basics.md)
- [StreamSocketListener](./stream-socket-listener.md)
- [StreamSocket](./stream-socket.md)
- [DatagramSocket](./datagram-socket.md)
- [StreamWebSocket](./stream-web-socket.md)
- [MessageWebSocket](./message-web-socket.md)
