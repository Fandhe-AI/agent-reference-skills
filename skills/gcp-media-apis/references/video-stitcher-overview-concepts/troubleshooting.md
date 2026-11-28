---
source: https://docs.cloud.google.com/video-stitcher/docs/troubleshooting
---

# Video Stitcher Troubleshooting

How to resolve Video Stitcher API specific errors. Only the first error is returned; fix it and retry to see the next error. For generic Google API errors see the Cloud APIs Errors page.

## Signature / Usage

### Unable to fetch playlist when creating a session

Occurs when the API cannot fetch the video manifest from the specified `sourceUri`.

```text
{
  "error": {
    "code": 404,
    "message": "got status code 403 when fetching playlist from URI \"https://example.com/manifest.m3u8\"",
    "status": "NOT_FOUND",
  }
}
```

### No ads inserted: check the ad tag

An empty VAST response:

```xml
<VAST version="3.0"/>
```

Request the ad tag directly; some ad servers require a `User-Agent` header.

```bash
curl AD_TAG_URI
```

```bash
curl -H "User-Agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/51.0.2704.103 Safari/537.36" \
    AD_TAG_URI
```

An empty VMAP response (VOD):

```xml
<VMAP xmlns:vmap="http://www.iab.net/vmap-1.0" version="1.0"/>
```

## Notes

- Unable to fetch playlist: (1) verify that `sourceUri` links to a valid video manifest (use `curl` with the `sourceUri`; if the manifest is intended to be publicly accessible, ensure the URL can be reached publicly); (2) if the manifest requires URL signing, ensure the CDN key has been registered with the API in the same region as the request and that a CDN key configuration matching the `sourceUri` hostname exists; after registering, wait at least 5 minutes for the configuration to propagate; (3) if you suspect the private key used for signing the URL is incorrect, update the registered CDN key with the correct private key.
- CDN key is outdated: if the key was recently registered, wait at least 5 minutes for the update to propagate. Verify that only one CDN key is registered for one hostname for the region; if multiple CDN keys have the same hostname, the API selects one of them to sign the URL. Delete the obsolete CDN key.
- No ads inserted in a live session: (1) verify that the source manifest contains supported ad markers (otherwise the encoder hasn't triggered an ad break or needs to be changed); (2) verify that the ad tag returns a non-empty VAST response (browser, then `curl`, then `curl` with a `User-Agent` header); if only the `User-Agent` request works, that header needs to be passed to the API when creating the live session; if the response is still empty, confirm the ad tag and any ad tag macro values; (3) inspect the live session; (4) ad re-encoding: ads usually take a few minutes to encode, so retry creating a new session after a few minutes; if no ads are inserted, an ad may have failed to encode because its media URLs are not reachable.
- No ads inserted in a VOD session: the same steps, with the ad tag returning a non-empty VAST, VMAP or SmartXML response, the `User-Agent` header passed when creating the VOD session, and the VOD session inspected; then allow for ad re-encoding.
- Source inconsistency: the error example shows HTTP `code` 404 with message "got status code 403 when fetching playlist", and ends `"status": "NOT_FOUND",` with a trailing comma, so it is shown in a `text` fence.
- The VOD section of the source repeats the browser-check instruction twice; both are treated as one step.
- Ad tag macros: https://docs.cloud.google.com/video-stitcher/docs/how-to/managing-live-sessions#ad-tag-macros and https://docs.cloud.google.com/video-stitcher/docs/how-to/managing-vod-sessions#ad-tag-macros
- CDN key management: https://docs.cloud.google.com/video-stitcher/docs/how-to/managing-cdn-keys
- Source: https://docs.cloud.google.com/video-stitcher/docs/troubleshooting (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [ad-markers.md](./ad-markers.md)
- [best-practices.md](./best-practices.md)
- [manage-long-running-operations.md](./manage-long-running-operations.md)
