---
source: https://docs.cloud.google.com/video-stitcher/docs/how-to/gam/vod/dai-api/use-custom-integration
---

# Custom integration for Ad Manager VOD playback without the IMA DAI SDK

Playback instructions for Google Ad Manager VOD assets when the IMA DAI SDK is not available on your platform: your application calls the required APIs and triggers the ad media verifications itself. Complete "Integrate Google Ad Manager (GAM) with VOD assets" first. The source strongly recommends using the IMA DAI SDK on platforms where it is supported.

## Signature / Usage

Required inputs: `LOCATION` (the Google Cloud region where your config was created), `PROJECT_NUMBER` (the project number of the Google Cloud project using the Video Stitcher API), `OAUTH_TOKEN` (a service account's short-lived OAuth token with the Video Stitcher user role, `roles/videostitcher.user`; it can be reused across multiple requests as long as it has not expired), `NETWORK_CODE` (the Ad Manager network code for requesting ads), and `VOD_CONFIG_ID` (the VOD config ID you specified when creating your vod stream event).

### 1. Register a stream with Ad Manager

```text
POST: /ondemand/pods/api/v1/network/NETWORK_CODE/stream_registration
Host: dai.google.com
Content-Type: application/json
```

```bash
curl -X POST \
     -H "Content-Type: application/json" \
     -d '@request.json' \
  https://dai.google.com/ondemand/pods/api/v1/network/21775744923/stream_registration
```

```json
{
  "targeting_parameters": {
    "cust_params": "sport%3Dfootball%26city%3Dnewyork"
  }
}
```

```json
{
  "media_verification_url": "https://dai.google.com/.../media/",
  "metadata_url": "https://dai.google.com/.../metadata",
  "stream_id": "6e69425c-0ac5-43ef-b070-c5143ba68541:CHS",
  "valid_for": "8h0m0s",
  "valid_until": "2023-03-24T08:30:26.839717986-07:00"
}
```

### 2. Generate a Video Stitcher VOD session

```text
POST: /v1/projects/PROJECT_NUMBER/locations/LOCATION/vodSessions/
Host: videostitcher.googleapis.com
Authorization: Bearer OAUTH_TOKEN
Content-Type: application/json
```

```bash
curl -X POST \
     -H "Content-Type: application/json" \
     -H "Authorization: Bearer OAUTH_TOKEN" \
     -d '@request.json' \
  https://videostitcher.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/vodSessions/
```

```json
{
  "vod_config": "projects/PROJECT_NUMBER/locations/LOCATION/vodConfigs/VOD_CONFIG_ID",
  "ad_tracking": "CLIENT",
  "gam_settings": {
    "network_code": "NETWORK_CODE",
    "stream_id": "STREAM_ID"
  }
}
```

The response returns `name`, `playUri`, `adTracking`, `vodConfig` and `gamSettings` (see the table below). Play the ad-stitched stream by referencing the URI from the `playUri` field.

### 3. Request ad pod metadata

After you have received the stitched manifest from the playback URI, GET the `metadata_url`:

```bash
curl METADATA_URL
```

The response is a JSON object describing the stream's ad breaks, ads and ad events (`tags`, `ads`, `ad_breaks`; see the table below). Store these values to associate them with timed metadata events in the video stream.

### 4. Listen to ID3 events and track playback

1. Store the media events in a queue, saving each media ID along with its timestamp, if surfaced by the player.
2. On each time update from the player or at a set frequency (500 ms recommended), check the queue for recently played events by comparing event timestamps to the playhead.
3. For events that have played, look up the media ID in the stored ad break tags to get the type. The tags object holds only a truncated media ID (the first 10 digits after the `google_` prefix), so there is no direct match with ID3 media verification IDs; this prevents verification pings from being sent before the ID3 event arrives. Build the full media verification URL by appending the full ad event ID to `media_verification_url`.
4. Use `progress` events to track whether a user is inside an ad break; do not send them to the media verification endpoint (HTTP error). For other event types append the media ID to the media verification URL and make a GET request.
5. Remove the media event from the queue.

```text
GET: MEDIA_VERIFICATION_URLAD_MEDIA_ID
Host: dai.google.com
```

```bash
curl MEDIA_VERIFICATION_URLAD_MEDIA_ID
```

```text
HTTP/1.1 204 No Content
```

## Options / Props

### Stream registration (`dai.google.com`)

| Item | Description |
|------|-------------|
| Path parameter `NETWORK_CODE` | Your Google Ad Manager 360 network code. |
| Body `targeting_parameters` | A set of optional JSON-encoded targeting parameters. |
| Response `media_verification_url` | The base URL to ping playback tracking events. A complete media verification URL is formed by appending an ad event ID to this base URL (`MEDIA_VERIFICATION_URL`). |
| Response `metadata_url` | The URL to request ad pod metadata (`METADATA_URL`). |
| Response `stream_id` | The string used to identify the current stream session (`STREAM_ID`). |
| Response `valid_for` | The amount of time left until the current stream session expires, in `dhms` (days, hours, minutes, seconds) format. For example, `2h0m0.000s` represents a duration of 2 hours. |
| Response `valid_until` | The time at which the current stream session expires, as an ISO 8601 datetime string in `yyyy-MM-dd'T'hh:mm:ss.sssssssss[+\|-]hh:mm` format. |

### VOD session (`videostitcher.googleapis.com`)

| Item | Description |
|------|-------------|
| Path parameter `PROJECT_NUMBER` | Your Google Cloud project number. |
| Path parameter `LOCATION` | Your Google Cloud region. |
| Path parameter `NETWORK CODE` | Your Google Ad Manager 360 network code. |
| Body `vodConfig` | A string containing your project number, location, and VOD config id: `projects/PROJECT_NUMBER/locations/LOCATION/vodConfigs/VOD_CONFIG_ID`. |
| Body `adTracking` | Set to `"CLIENT"` to enable client-side tracking. |
| Body `gamSettings` | An object containing the network code and stream id: `{ "networkCode":"NETWORK_CODE", "streamId":"STREAM_ID" }`. |
| Response `name` | The name of the VOD session, containing the session ID. |
| Response `playUri` | The URI of the stitched stream manifest, to load into your video player for playback (`SESSION_PLAYBACK_URI`). |
| Response `adTracking` | The same `adTracking` value sent to the API in your request body. |
| Response `vodConfig` | The same `vodConfig` string sent to the API in your request body. |
| Response `gamSettings` | The same `gamSettings` object sent to the API in your request body. |

### Ad pod metadata response (`GET METADATA_URL`, host `dai.google.com`)

| Key | Contents |
|-----|----------|
| `tags` | Key-value pairs describing ad media events which will occur within the stream. Each key is either the first 17 characters of an ad media ID that will appear in the stream's ID3 metadata or, for `progress` events, the entire ad media id. Each value has `ad` (the id of the ad containing the ad media event), `ad_break_id` (the id of the ad break containing the ad media event) and `type`: `start` (the ad has started), `firstquartile` (25% complete), `midpoint` (50% complete), `thirdquartile` (75% complete), `complete` (the ad has ended), `progress` (fired every second while an ad is playing). |
| `ads` | Key-value pairs describing ads which will appear within the stream. Each key is an ad id. Each value has `ad_break_id`, `position` (the position of the ad within the ad break; the first ad in a break has a position of `1`), `duration` (floating-point seconds), `title`, `description` and `ad_system` (as defined in the VAST), the ad id and the creative id (as defined in the VAST), `clickthrough_url` (the url to open when a user interacts with the ad), and `universal_ad_id` (an object representing the universal ad id, as defined in the VAST). |
| `ad_breaks` | Key-value pairs describing ad breaks which will occur within the stream. Each key is an ad break id. Each value has `type` (`pre`: pre-roll, `mid`: mid-roll, `post`: post-roll), `duration` and `expected_duration` (floating-point seconds), and `ads` (the number of ads in the ad break). |

### Media verification (`GET MEDIA_VERIFICATION_URLAD_MEDIA_ID`, host `dai.google.com`)

| Item | Description |
|------|-------------|
| Path parameter `MEDIA_VERIFICATION_URL` | The value returned by the stream registration endpoint, in the `media_verification_url` field. |
| Path parameter `AD_MEDIA_ID` | The full ad media ID, as it appears in the stream's ID3 metadata. |
| `HTTP/1.1 204 No Content` | Successful empty response. |
| `HTTP/1.1 404 Not Found` | Media verification ID was not recognized. |
| `HTTP/1.1 409 Conflict` | Media verification ID has already been sent. |

## Notes

- Use the URLs returned in API responses as provided rather than constructing them yourself; they are subject to change without notice. Errors return standard HTTP error codes with no JSON body.
- Webview limitations for targeting: the user agent is a browser-specific value instead of the underlying platform; `rdid`, `idtype` and `is_lat` are not properly passed, which limits frequency capping, sequential ad rotation and audience segmentation / targeting.
- The `curl MEDIA_VERIFICATION_URLAD_MEDIA_ID` example is as written in the source: the two placeholders are concatenated (`media_verification_url` followed directly by the full ad media ID).
- Source inconsistency: the VOD session path-parameter table lists `NETWORK CODE`, which is not in the path; the body table uses camelCase while the request example uses snake_case (`vod_config`, `ad_tracking`, `gam_settings`); the `ads` metadata description labels the ad id and creative id entries `ad_system`; the closing sentence for the VOD session refers to "the ad-stitched live stream".
- Omitted: the example VOD session response and the example ad pod metadata response (abbreviated with `...` in the source). For generating the short-lived `OAUTH_TOKEN`, see [prepare-client-app-gam.md](./prepare-client-app-gam.md).
- Source: https://docs.cloud.google.com/video-stitcher/docs/how-to/gam/vod/dai-api/use-custom-integration (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [clean-up.md](./clean-up.md)
- [prepare-client-app-gam.md](./prepare-client-app-gam.md)
