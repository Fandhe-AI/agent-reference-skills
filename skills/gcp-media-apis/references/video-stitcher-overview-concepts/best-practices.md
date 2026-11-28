---
source: https://docs.cloud.google.com/video-stitcher/docs/best-practices
---

# Video Stitcher API Best Practices

Summary of best practices for conditioning source VOD and live manifests, choosing ad markers, verifying playback, managing CDN keys, setting up Media CDN and limiting live session lifetime.

## Signature / Usage

### Avoid ad-break misalignment for HLS

Precondition the source video manifest for midroll ad breaks and configure the VMAP ad tag to return midroll ad breaks at the pre-conditioned offsets. The following video playlist shows an ad placement opportunity at the seven second mark.

```text
#EXTM3U

#EXT-X-VERSION:3
#EXT-X-MEDIA-SEQUENCE:0
#EXT-X-TARGETDURATION:4

#EXTINF:2.0
../video/180_250000/hls/segment_0.ts
#EXTINF:2.0
../video/180_250000/hls/segment_1.ts
#EXTINF:2.0
../video/180_250000/hls/segment_2.ts
#EXTINF:1.0
../video/180_250000/hls/segment_3.ts
#EXT-X-PLACEMENT-OPPORTUNITY
#EXTINF:2.0
../video/180_250000/hls/segment_4.ts
```

The following VMAP configuration specifies an ad break at the seven second mark; the video and audio playlists will contain ad breaks at exactly that mark.

```xml
<vmap:VMAP xmlns:vmap="http://www.iab.net/videosuite/vmap" version="1.0">
  <vmap:AdBreak timeOffset="00:00:07.000" breakType="linear" breakId="midroll‑1">
    <vmap:AdSource id="midroll-1‑ad‑1" allowMultipleAds="false" followRedirects="true">
      <vmap:AdTagURI templateType="vast3">
      <![CDATA[
      https://securepubads.g.doubleclick.net/gampad/ads?...
      ]]>
      </vmap:AdTagURI>
    </vmap:AdSource>
  </vmap:AdBreak>
</vmap:VMAP>
```

## Notes

- Condition VOD assets: configure source encoders and transcoders to output manifests that support ad breaks between DASH periods and HLS segments. The API won't split periods or segments to stitch ad breaks, so ad breaks are only stitched at period and segment boundaries. For ad tags that return VMAP responses, each ad break in the VMAP should match a period or segment boundary; otherwise ad breaks are stitched at the closest boundary.
- Set `EXT-X-PROGRAM-DATE-TIME` for each HLS rendition so segment timings are synced across renditions; this helps players transition smoothly when changing renditions during playback.
- Use multi-period DASH manifests for live and VOD assets (more opportunities to stitch ad breaks at the expected durations). Subtitles for DASH manifests should be encapsulated in ISO base media file format (ISOBMFF), such as MP4.
- Use constant bitrates for livestreams, so the API can stitch ads more consistently to match the encoding profiles in the manifests.
- Use supported ad markers (see [ad-markers.md](./ad-markers.md)).
- Verify source playback before stitching with widely available client players. HLS: hls.js, Safari, Shaka Player, video.js. DASH: dash.js, Shaka Player, video.js.
- Manage CDN keys: if the source media is protected by URL signing, register CDN keys with the API so it can fetch the source video manifests for stitching and sign the source video segments, so that players can fetch them for playback.
- Set up Media CDN: configure separate routes with appropriate TTLs for manifests and media segments. If any routes use private Cloud Storage origins, set the cache mode for these routes to `FORCE_CACHE_ALL`. Set up HTTPS with SSL (TLS) certificates.
- Media CDN signed requests: create an asymmetric key pair (with a private key compatible with the Video Stitcher API), then register the private Media CDN key with the API.
- Duration limit for long-running live sessions: a `LiveSession` resource won't expire unless 5 minutes have elapsed without any playlist requests, but a maximum lifetime of 180 days is enforced for all playback URIs. To continue playback after 180 days you must create a new live session; for reliability, create a new live session at least every 30 days.
- The source also shows the matching audio playlist with the placement opportunity at the seven second mark; it is omitted here.
- The VMAP ad tag URL contains a literal `...` in the source and the `breakId` / `id` values contain non-breaking hyphens; both are kept as written.
- Media CDN is covered by the `gcp-load-balancing` skill.
- Related docs: https://docs.cloud.google.com/video-stitcher/docs/how-to/managing-cdn-keys, https://docs.cloud.google.com/media-edge/docs/quickstart, https://docs.cloud.google.com/media-edge/docs/configure-ssl-certificates, https://docs.cloud.google.com/media-cdn/docs/routing, https://docs.cloud.google.com/media-cdn/docs/origins#private-storage-buckets, https://docs.cloud.google.com/media-edge/docs/signed-requests
- Source: https://docs.cloud.google.com/video-stitcher/docs/best-practices (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [ad-markers.md](./ad-markers.md)
- [manifest-options.md](./manifest-options.md)
- [troubleshooting.md](./troubleshooting.md)
