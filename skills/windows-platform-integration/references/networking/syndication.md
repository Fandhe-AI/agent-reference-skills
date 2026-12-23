# Windows.Web.Syndication

Retrieves and parses RSS and Atom feeds. These are Windows Runtime APIs, usable from WinUI 3 desktop apps as well as UWP apps.

## Signature / Usage

```csharp
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Threading;
using System.Threading.Tasks;
using Windows.Web.Syndication;

public sealed class FeedEntry
{
    public string Title { get; set; } = "";
    public Uri Link { get; set; }
    public string Content { get; set; } = "";
    public IReadOnlyList<string> Extensions { get; set; } = Array.Empty<string>();
}

public static class FeedReader
{
    public static async Task<IReadOnlyList<FeedEntry>> ReadAsync(
        string feedAddress, CancellationToken cancellationToken)
    {
        if (!Uri.TryCreate(feedAddress, UriKind.Absolute, out Uri uri) ||
            uri.Scheme != Uri.UriSchemeHttps)
        {
            throw new ArgumentException(
                "Enter an absolute HTTPS feed URI.", nameof(feedAddress));
        }

        var client = new SyndicationClient
        {
            MaxResponseBufferSize = 1024 * 1024
        };
        client.SetRequestHeader("User-Agent", "ContosoFeedReader/1.0");

        try
        {
            SyndicationFeed feed = await client.RetrieveFeedAsync(uri)
                .AsTask(cancellationToken);
            var entries = new List<FeedEntry>();

            foreach (SyndicationItem item in feed.Items)
            {
                Uri link = null;
                foreach (SyndicationLink candidate in item.Links)
                {
                    if ((string.IsNullOrEmpty(candidate.Relationship) ||
                         candidate.Relationship == "alternate") &&
                        candidate.Uri is Uri target && target.IsAbsoluteUri &&
                        (target.Scheme == Uri.UriSchemeHttps ||
                         target.Scheme == Uri.UriSchemeHttp))
                    {
                        link = target;
                        break;
                    }
                }

                var extensions = new List<string>();
                foreach (ISyndicationNode node in item.ElementExtensions)
                {
                    extensions.Add(
                        $"{node.NodeNamespace}:{node.NodeName} = {node.NodeValue}");
                }

                entries.Add(new FeedEntry
                {
                    Title = item.Title?.Text ?? "(untitled)",
                    Link = link,
                    Content = item.Content?.Text ?? item.Summary?.Text ?? "",
                    Extensions = extensions
                });
            }

            return entries;
        }
        catch (OperationCanceledException)
        {
            throw;
        }
        catch (Exception ex)
        {
            SyndicationErrorStatus status = SyndicationError.GetStatus(ex.HResult);
            Debug.WriteLine($"Feed retrieval failed: {status}; {ex.Message}");
            throw;
        }
    }
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `SyndicationClient()` / `SyndicationClient(PasswordCredential)` | constructor | Creates a client, optionally with credentials for an authenticated feed endpoint. |
| `BypassCacheOnRetrieve` | `bool` | Skips the HTTP cache when retrieving the feed. |
| `Timeout` | `uint` | Milliseconds to wait before an asynchronous operation fails as timed out. |
| `MaxResponseBufferSize` | `uint` | Limits the buffered response; larger responses fail instead of being buffered without a practical bound. |
| `ServerCredential` / `ProxyCredential` | `PasswordCredential` | Credentials for the feed server / proxy; configure before retrieving. |
| `SetRequestHeader(string, string)` | method | Sets a request header, such as `User-Agent` or a service-required header (appends, comma-separated, if called again for the same name). |
| `RetrieveFeedAsync(Uri)` | method | Downloads and parses the feed into a `SyndicationFeed`. |
| `SyndicationItem.ElementExtensions` | property | Elements that don't map to a built-in syndication property. |
| `SyndicationError.GetStatus(int)` | method | Converts an exception's `HResult` into a `SyndicationErrorStatus` (for example an XML parsing failure). |

## Notes

- Supported formats: RSS 0.91 through RSS 2.0, and Atom 0.3 and 1.0; the source format is exposed via `SyndicationFeed.SourceFormat`. Use `Windows.Web.AtomPub` for the Atom Publication Protocol.
- AppContainer apps declare the required network capabilities; a full-trust desktop app doesn't acquire AppContainer network restrictions merely because it's packaged. C# desktop apps configure the project to call Windows Runtime APIs.
- Use an absolute HTTPS feed URI. Don't store passwords or access tokens in source code.
- Feed content is untrusted remote input. Display it as text, or apply HTML sanitization and a navigation policy before showing rich content in a web view. Don't execute feed markup or open links automatically; get user consent before opening an external destination.
- Don't assume that a feed provides a title, summary, full content, or any particular extension.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/networking/web-feeds (ms.date 2026-12-15; fetched 2026-12-23).

## Related

- [HttpClient](./http-client.md)
- [Networking basics](./networking-basics.md)
