---
source: https://docs.cloud.google.com/video-stitcher/docs/concepts/overview
---

# Video Stitcher API Overview

The Video Stitcher API manipulates video content to dynamically insert ads before delivery to client devices. You can monetize video-on-demand (VOD) and livestream videos by inserting ads described by metadata stored on ad servers.

## Signature / Usage

### Data model

The API relies on the following resources:

- Video-on-demand manifests stored and distributed via a Content Delivery Network (CDN).
- Registered CDN keys that the Video Stitcher API requires to retrieve videos prior to stitching.
- Video Multiple Ad Playlist (VMAP), SmartXML, or Video Ad Serving Template (VAST) compliant ad servers to deliver ad metadata.

### Example: register a Media CDN key

The source page has no code block. The following request body registers a Media CDN key with `projects.locations.cdnKeys.create` (`POST https://videostitcher.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/cdnKeys?cdnKeyId=CDN_KEY_ID`).

```json
{
  "hostname": "HOSTNAME",
  "mediaCdnKey": {
    "keyName": "MEDIA_CDN_KEYNAME",
    "privateKey": "MEDIA_CDN_PRIVATE_KEY"
  }
}
```

## Options / Props

### Video stitching entities

| Entity | Responsibilities |
|---|---|
| Content Provider | Wants to monetize content with ads; serves source content using a CDN; calls the Video Stitcher API to create a session in which to stitch ad and source content; the content provider may supply information about the viewer for the session |
| Video Stitcher API | Calls the ad provider to get the ad metadata, which includes ad videos and ad tracking events; encodes the ad content; stitches ad content and source content (from the content provider) into a manifest; serves ad segments using a CDN; reports playback activity (for server-side ad tracking) |
| Ad Provider | Usually a third-party; serves ad metadata (what ads should be shown to this user? what ad events should be triggered for each ad?); serves ad videos using a CDN; tracks ad events from the viewer (for both client-side and server-side ad tracking) |
| Viewer | Consumes stitched source and ad content using a media player or SDK; uses the manifest provided by the Video Stitcher API; authenticated by the content provider and not Google Cloud; reports playback activity (for client-side ad tracking) |

## Notes

- The Video Stitcher API does not store the content provider's source content (media). It provides a manifest that references the content provider's CDN for source content.
- Adaptive bitrate HTTP streaming: supported formats are Common Media Application Format (CMAF) compliant HTTP Live Streaming (HLS) and Dynamic Adaptive Streaming over HTTP (DASH). For HLS, ads are stitched after the closest segment to the time offset specified by the VMAP or SmartXML metadata; for DASH, after the closest period to that time offset.
- Ad server compliance: IAB Tech Lab Digital Video Ad Serving Template (VAST), up to version 4.0; IAB Tech Lab Digital Video Multiple Ad Playlist (VMAP); FreeWheel SmartXML.
- VMAP and SmartXML provide a complete ad playlist, including time offsets. If you provide a VAST-only ad tag, the API treats the ad pod (a sequenced group of ads) as pre-roll and inserts it before the start of the VOD asset.
- Server-side ad tracking: the API can trigger ad tracking events on the server side on behalf of the client, which can help avoid loss of revenue due to client-side ad blocking.
- CDN tokenization support: the API supports retrieving raw videos distributed through Media CDN and the ability to tokenize the segment URLs.
- Ad re-encoding: ad videos are re-encoded so the best quality ads are delivered to a variety of client players. There is a limit of 1000 ads per Google Cloud project. Every new ad must be encoded before it can be stitched into a live or VOD session; expect each ad to be encoded within five minutes.
- Once encoded, an ad can be reused in any number of subsequent sessions. Encoding is asynchronous and needs no action to enable or initiate. Because of encoding time, ads may not be stitched in the first ad break of a live session or in the first VOD session created with the given ad tag.
- Pricing: https://cloud.google.com/video-stitcher/pricing
- Snippet taken from https://docs.cloud.google.com/video-stitcher/docs/quickstarts/inserting-ads-into-live
- Media CDN is covered by the `gcp-load-balancing` skill; VOD source files can be made with the Transcoder API (same `gcp-media-apis` skill).
- Source: https://docs.cloud.google.com/video-stitcher/docs/concepts/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [ad-markers.md](./ad-markers.md)
- [ad-metadata.md](./ad-metadata.md)
- [manifest-options.md](./manifest-options.md)
- [best-practices.md](./best-practices.md)
- [access-control.md](./access-control.md)
