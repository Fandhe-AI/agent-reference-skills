# Networking basics (app model, capabilities, background, TLS, authentication, exceptions)

Before adding networking to a Windows app, identify its app model (AppContainer or full trust), choose an API for the server's protocol, and plan for authentication and connection failures. Requirements for AppContainer apps, such as UWP apps, aren't the same as those for full-trust desktop apps.

## Signature / Usage

Connect to a server that expects TLS immediately. The caller supplies the host and service (port), awaits the method, and disposes the returned socket after completing the application protocol.

```csharp
using System;
using System.Threading;
using System.Threading.Tasks;
using Windows.Networking;
using Windows.Networking.Sockets;

public static async Task<StreamSocket> ConnectTlsAsync(
    string host, string service, CancellationToken cancellationToken)
{
    var socket = new StreamSocket();
    try
    {
        await socket.ConnectAsync(
            new HostName(host), service, SocketProtectionLevel.Tls12)
            .AsTask(cancellationToken);
        return socket;
    }
    catch
    {
        socket.Dispose();
        throw;
    }
}
```

## Options / Props

Capability declarations apply to AppContainer apps. Common network capabilities:

| Name | Type | Description |
|------|------|-------------|
| `internetClient` | capability | Allows outbound access to the internet and public networks. |
| `internetClientServer` | capability | Allows inbound and outbound access on the internet and public networks. |
| `privateNetworkClientServer` | capability | Allows inbound and outbound access on trusted private networks, such as home or work networks. |

Capabilities for specific scenarios:

| Name | Type | Description |
|------|------|-------------|
| `enterpriseAuthentication` | capability | Access to enterprise resources that require Windows domain credentials from an AppContainer app. |
| `proximity` | capability | Proximity communication with nearby devices. |
| `sharedUserCertificates` | capability | Access to shared user certificates, such as certificates on a smart card. |

Credential properties by API (Windows Runtime credential types; not interchangeable with .NET `HttpClient` handlers):

| API | Members |
|-----|---------|
| WebSockets | `MessageWebSocketControl.ServerCredential` / `ProxyCredential`, `StreamWebSocketControl.ServerCredential` / `ProxyCredential` |
| Background Transfer | `BackgroundDownloader.ServerCredential` / `ProxyCredential`, `BackgroundUploader.ServerCredential` / `ProxyCredential` |
| Syndication | `SyndicationClient.ServerCredential` / `ProxyCredential` |
| AtomPub | `AtomPubClient.ServerCredential` / `ProxyCredential` |

## Notes

### App model

- A WinUI 3 (Windows App SDK) desktop app normally runs at medium integrity (full trust), even when packaged as MSIX. Packaging alone doesn't place it in an AppContainer.
- Full-trust desktop apps don't require the AppContainer `internetClient` capability for ordinary network access. User permissions, Windows Firewall, and organization policy still apply.
- Some individual Windows APIs require package identity or additional declarations. Check those requirements separately from whether the process runs in an AppContainer.
- Declare only what your app needs. A capability doesn't override a denied permission, an unavailable network, or a firewall rule.

### Communicating when the app is not in the foreground

- Windows App SDK desktop apps continue running when the user switches to another app. You don't need a socket broker, `ControlChannelTrigger`, or a background task to keep an ordinary network operation running in a process that's still alive. This doesn't guarantee execution during sleep or after process exit.
- UWP apps that must receive socket traffic while suspended use the socket-broker and control-channel scenarios in [Network communications in the background](./background-network-communications.md). Choose a network trigger only if the scenario requires system activation.
- For Windows-managed file transfers outside your process, use Background Transfer in AppContainer apps, or Background Intelligent Transfer Service (BITS) in full-trust desktop apps.

### Secured connections

- Use HTTPS for web requests and `wss://` for WebSockets. Don't use obsolete SSL protocols or disable certificate validation to make a connection succeed. Use `ws://` only when an unencrypted connection is appropriate for the scenario.
- Use a higher-level HTTP or WebSocket client for those protocols. `StreamSocket` supports client-side TLS through `ConnectAsync` and `UpgradeToSslAsync`; `StreamSocketListener` doesn't provide TLS for accepted TCP connections.
- `SocketProtectionLevel.Tls12` is not a guarantee of a TLS 1.2 minimum: its documented negotiation set includes older TLS versions, and the result also depends on the server and Windows TLS policy. If a particular protocol minimum is required, enforce it with an API and deployment configuration that support it. Don't use the deprecated `SocketProtectionLevel.Ssl` value.
- Use `UpgradeToSslAsync` only when the application protocol explicitly defines an upgrade from plaintext to TLS (such as STARTTLS). Don't send arbitrary plaintext to an HTTPS endpoint and then attempt an upgrade. Dispose the socket if negotiation fails.
- A server may require a WebSocket subprotocol; configure it before connecting. A subprotocol identifies the application-level message protocol, not a TLS version.

### Authentication and errors

- Transport encryption doesn't replace authentication, and credentials don't replace TLS. Configure credentials before connecting or starting a request.
- For TLS client-certificate authentication, set `StreamSocket.Control.ClientCertificate` before starting the TLS handshake. Don't hard-code private keys or certificate passwords, and don't log bearer tokens.
- Handle cancellation separately from failures. Don't retry authentication failures or invalid input indefinitely; apply a bounded retry policy to transient failures and avoid repeating a non-idempotent request unless the service supports it.
- Windows Runtime networking APIs expose failures through the exception's `HResult`: use `SocketError.GetStatus`, `BackgroundTransferError.GetStatus`, or `SyndicationError.GetStatus`, and keep the original exception information for errors that don't map to a status.
- With HTTP clients, also inspect the response status: an HTTP error response isn't the same as a transport failure.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/networking/networking-basics (ms.date 2026-12-15; fetched 2026-12-23).

## Related

- [Network capability declarations](./network-capabilities.md)
- [Network communications in the background](./background-network-communications.md)
- [Which networking technology?](./which-networking-technology.md)
- [StreamSocket](./stream-socket.md)
- [StreamWebSocket](./stream-web-socket.md)
- [MessageWebSocket](./message-web-socket.md)
