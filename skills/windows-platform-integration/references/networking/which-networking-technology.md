# Which networking technology?

Choose an API based on your protocol, app model, and whether work must continue outside your process. Windows App SDK desktop apps aren't suspended when they leave the foreground; UWP background-execution requirements don't automatically apply to them.

## Signature / Usage

The overview page has no code. Snippet taken from https://learn.microsoft.com/en-us/windows/apps/develop/networking/networking-basics (a Windows Runtime TLS client socket).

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

| Name | Type | Description |
|------|------|-------------|
| Sockets (`System.Net.Sockets`, `Windows.Networking.Sockets`, Winsock) | technology | Own protocol over TCP or UDP when no higher-level client library provides it. C# apps can use `System.Net.Sockets` (also for cross-platform .NET code); Windows Runtime and native Windows alternatives exist. |
| WebSockets (`System.Net.WebSockets.ClientWebSocket`, `StreamWebSocket`, `MessageWebSocket`) | technology | Full-duplex communication over a persistent connection. Use `wss://`. |
| `System.Net.Http.HttpClient` | technology | HTTP(S) requests in .NET apps. |
| `Windows.Web.Http.HttpClient` | technology | Windows Runtime alternative; a different API family (don't mix request, response, or handler types). |
| Background transfer | technology | File transfers managed by Windows separately from the app process. AppContainer apps only. |
| Background Intelligent Transfer Service (BITS) | technology | System-managed file transfers for full-trust desktop apps. |
| `Windows.Networking.Connectivity` (`ConnectionProfile`) | technology | Connectivity, cost and usage information. |
| `Windows.Networking.ServiceDiscovery.Dnssd` | technology | DNS-SD registration; use `Windows.Devices.Enumeration` for Windows Runtime service discovery. |
| `Windows.Devices.Bluetooth` | technology | Connect to and transfer data with other devices over Bluetooth. |
| Windows App SDK push notifications / `Windows.Networking.PushNotifications` | technology | Desktop apps use the Windows App SDK push notification APIs; UWP apps use the WinRT namespace with WNS. |
| `Windows.Networking.Proximity` | technology | Near-field communications / tap. |
| `Windows.Web.Syndication` | technology | RSS and Atom feeds. |
| `Windows.Devices.WiFi` | technology | Enumerate Wi-Fi adapters, scan for networks, connect an adapter. |
| `Windows.Devices.Radios` | technology | Find and control radios (Wi-Fi, Bluetooth). |
| `Windows.Devices.WiFiDirect` | technology | Connect to local devices over Wi-Fi Direct ad-hoc networks. |
| `Windows.Devices.WiFiDirect.Services` | technology | Provide and connect to Wi-Fi Direct services (Service Advertiser / Service Seeker). |
| `Windows.Networking.NetworkOperators` | technology | Mobile broadband account management and provisioning; privileged access required, not a general networking client. |
| `Windows.Devices.Sms` | technology | SMS on compatible mobile broadband devices, primarily for mobile operator and other privileged apps; not a general-purpose chat framework. |

## Notes

- Don't implement your own HTTP(S) stack on sockets; use `HttpClient`. If WebSockets meet the need, consider them before custom sockets.
- WebSockets: for infrequent data, individual HTTP requests may be simpler. They may not suit very high volume; model and simulate traffic first.
- `HttpClient` can stream large files, but it doesn't persist a request across process exit; the app implements retry, resumption, and network-cost policy. If you need Windows-managed transfer outside the process, use background transfer (AppContainer) or BITS (full trust).
- Background Transfer requires an AppContainer app with package identity; packaging a normal full-trust desktop app doesn't make it available. Don't exceed 200 combined upload and download operations at a time. Don't assume every upload survives app termination, and attach to persisted transfers on startup.
- For a few small files with no post-processing, `HttpClient` PUT or POST is sufficient; to stream data and use it as it arrives, use `HttpClient`.
- `DnssdServiceWatcher` isn't supported. Native desktop apps can also use `DnsServiceRegister` and `DnsServiceBrowse`.
- Push delivery isn't the same as maintaining a live socket connection.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/networking/which-networking-technology (ms.date 2026-12-15; fetched 2026-12-23).

## Related

- [Networking basics](./networking-basics.md)
- [HttpClient](./http-client.md)
- [Windows.Web.Http vs System.Net.Http](./windows-vs-dotnet-http.md)
- [StreamSocket](./stream-socket.md)
- [MessageWebSocket](./message-web-socket.md)
- [BackgroundDownloader](./background-downloader.md)
- [ConnectionProfile](./connection-profile.md)
- [DNS-SD](./dnssd.md)
- [Proximity](./proximity.md)
- [Syndication](./syndication.md)
