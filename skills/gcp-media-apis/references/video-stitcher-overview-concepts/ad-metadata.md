---
source: https://docs.cloud.google.com/video-stitcher/docs/concepts/ad-metadata
---

# Ad Metadata

Ad metadata is extracted from a VAST ad in an ad tag response and contains ad tracking events and companion ads associated with a stitched ad. The ad tag URL is configured in the session creation request.

## Signature / Usage

### Ad tag and ad tracking mode on a live config

The source page has no code block. The following live config (a `projects.locations.liveConfigs.get` response for a Google Ad Manager live config) shows the `adTagUri` field and the ad tracking mode `"adTracking": "CLIENT"`. The source page itself says the ad tag URL is configured in the session creation request; this example is a live config, not a session.

```json
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/liveConfigs/LIVE_CONFIG_ID",
  "sourceUri": "SOURCE_LIVESTREAM_URI",
  "adTagUri": "AD_TAG_URI",
  "gamLiveConfig": {
    "networkCode": "NETWORK_CODE",
    "assetKey": "ASSET_KEY",
    "customAssetKey": "PROJECT_NUMBER-LOCATION-LIVE_CONFIG_ID"
  },
  "state": "READY",
  "adTracking": "CLIENT",
  "defaultSlate": "projects/PROJECT_NUMBER/locations/LOCATION/slates/SLATE_ID",
  "stitchingPolicy": "CUT_CURRENT"
}
```

### Tracking modes

- Server-side ad tracking: each ad segment URI is wrapped in a redirect URI and the Video Stitcher API processes progress events whenever the player requests those segments. Activity events, such as `pause`, are not handled by the API.
- Client-side ad tracking: the client is responsible for triggering the events, based on the viewer's behavior. Progress events should be triggered when the specified time has elapsed during the ad (for example, event `Start` at the beginning of the ad). Activity events should be triggered when a viewer conducts a specific activity (for example, event `pause` when the viewer pauses the ad video).
- VOD client-side ad tracking: an interstitials object is returned in the response of a VOD session create request; it contains the metadata for each inserted ad.
- Live client-side ad tracking: the API continuously inserts ads into a livestream and generates ad metadata whenever a new ad is inserted. For HLS, the `AdMetadataURI` to fetch ad metadata is in the `#EXT-X-DATERANGE` tag; for DASH, it is in the `<EventStream>` element for each `<Period>` element.
- Companion ads: supplemental ads that may appear along with inserted linear ads.

## Notes

- An ad tracking event contains a callback ping used to track the VAST ad and viewer interaction. A companion ad supplements the parent VAST ad.
- Reference objects: https://docs.cloud.google.com/video-stitcher/docs/reference/rest/v1/Event, https://docs.cloud.google.com/video-stitcher/docs/reference/rest/v1/ProgressEvent, https://docs.cloud.google.com/video-stitcher/docs/reference/rest/v1/Interstitials, https://docs.cloud.google.com/video-stitcher/docs/reference/rest/v1/CompanionAds
- Sessions: https://docs.cloud.google.com/video-stitcher/docs/how-to/managing-live-sessions, https://docs.cloud.google.com/video-stitcher/docs/how-to/managing-vod-sessions; live handling: https://docs.cloud.google.com/video-stitcher/docs/how-to/managing-live-sessions#handle-client-side-ad-tracking
- Snippet taken from https://docs.cloud.google.com/video-stitcher/docs/how-to/gam/live/create-live-configs
- Source: https://docs.cloud.google.com/video-stitcher/docs/concepts/ad-metadata (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [overview.md](./overview.md)
- [ad-markers.md](./ad-markers.md)
