---
source: https://docs.cloud.google.com/video-stitcher/docs/how-to/managing-live-sessions-gam
---

# Manage Video Stitcher live sessions enabled by Google Ad Manager

A live session is created each time playback of a livestream starts, with ads served by Google Ad Manager dynamically stitched during ad breaks. The response contains the playback URL (`playUri`) and the session configuration. Create the session through the IMA SDK (which calls the Video Stitcher API) or directly with `projects.locations.liveSessions.create`. For live sessions that don't use Ad Manager, see the "Manage a live session" page of the Video Stitcher docs.

## Signature / Usage

Before you begin: create a live config with the `gamLiveConfig` object set, and, if you specify a slate, register it with the `gamSlate` object set.

### Create a session with the IMA SDK

If you integrate with the IMA SDK, the IMA SDK creates the live session. You can set optional parameters per session, such as `manifestOptions` (not available in the live config), and override certain live config parameters for a session. In this example the live config's default `adTracking` of `SERVER` is overridden to `CLIENT` and `manifestOptions` is set through the `videoStitcherSessionOptions` JSON object field; `adTagParameters` sets targeting parameters:

```javascript
function requestVideoStitcherStream() {
  const streamRequest = new google.ima.dai.api.VideoStitcherLiveStreamRequest();
  streamRequest.liveStreamEventId = 'LIVE_CONFIG_ID';
  streamRequest.region = 'LOCATION';
  streamRequest.projectNumber = 'PROJECT_NUMBER';
  streamRequest.oAuthToken = 'OAUTH_TOKEN';
  streamRequest.networkCode = 'NETWORK_CODE';
  streamRequest.customAssetKey = 'CUSTOM_ASSET_KEY';
  streamRequest.videoStitcherSessionOptions = {
    adTracking: 'CLIENT',
    'manifestOptions': {
      'includeRenditions': [
        {
          'bitrateBps': 150000,
          'codecs': 'hvc1.1.4.L126.B0'
        },
        {
          'bitrateBps': 440000,
          'codecs': 'hvc1.1.4.L126.B0'
        },
      ],
      'bitrateOrder': 'descending'
    }
  };
  streamRequest.adTagParameters = {
    "key1": "value1",
    "key2": "value2",
  };

  streamManager.requestStream(streamRequest);
}
```

### Create a session with the API directly

The `liveConfig` field is the only required field in the JSON body. Optional per-session parameters: `manifestOptions` (which video renditions are generated in the stitched video manifest and their ordering), `adTracking` (client-side or server-side ad tracking; overrides the value in the live config for the session) and `gamSettings.targetingParameters` (an Ad Manager ad tag can contain targeting parameters that can be updated per session; provide a mapping, for example to replace the `[my_key]` macro with the string `my_value`).

Adapted (not in the official docs): removed the trailing commas after `"my_key": "my_value"` and after the `targetingParameters` object so the request body is valid JSON.

```bash
cat > request.json << 'EOF'
{
  "liveConfig": "projects/PROJECT_NUMBER/locations/LOCATION/liveConfigs/LIVE_CONFIG_ID",
  "manifestOptions": {
    "includeRenditions": [
      {
        "bitrateBps": 150000,
        "codecs": "hvc1.1.4.L126.B0"
      },
      {
        "bitrateBps": 440000,
        "codecs": "hvc1.1.4.L126.B0"
      }
    ],
    "bitrateOrder": "DESCENDING"
  },
  "adTracking": "SERVER",
  "gamSettings": {
    "targetingParameters": {
      "my_key": "my_value"
    }
  }
}
EOF
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://videostitcher.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/liveSessions"
```

The response is a live session object; `playUri` is the URL the client device uses to play the ad-stitched stream for this session; the source's example response also includes `gamSettings.streamId`.

When generating a session on behalf of your customers' devices, you can set these HTTP headers (add them to the preceding `curl` request; this is a fragment, not a standalone command):

```text
-H "x-forwarded-for: CLIENT_IP" \
-H "referer: REFERRER_URL" \
-H "user-agent: USER_AGENT" \
```

### Get a session

Use `projects.locations.liveSessions.get`.

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://videostitcher.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/liveSessions/SESSION_ID"
```

The source's get response has the same fields as its create response and also includes `gamSettings.targetingParameters`.

## Options / Props

### HTTP headers for sessions created on behalf of devices

| Parameter | HTTP Header |
|-----------|-------------|
| `CLIENT_IP` | `x-forwarded-for` |
| `REFERRER_URL` | `referer` |
| `USER_AGENT` | `user-agent` |

## Notes

- Source: https://docs.cloud.google.com/video-stitcher/docs/how-to/managing-live-sessions-gam (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Placeholders: `PROJECT_NUMBER` (your Google Cloud project number), `LOCATION` (one of the supported regions; the source lists `us-central1`, `us-east1`, `us-west1`, `asia-east1`, `asia-south1`, `asia-southeast1`, `europe-west1`, `southamerica-east1`), `LIVE_CONFIG_ID` (the user-defined identifier for the live config), `SESSION_ID` (the live session ID).
- A session expires if the `playUri` is not requested within the past 5 minutes. The Video Stitcher API generates a unique session ID for each request.
- If `x-forwarded-for` is not provided, the Video Stitcher API uses the client's IP address in ad metadata requests, which may not match the IP of your customers' devices when sessions are generated on their behalf.
- You can't use the ad tag details endpoint (`projects.locations.liveSessions.liveAdTagDetails`) for live sessions enabled by Google Ad Manager; use the Stream activity monitor in Ad Manager to see details about ad requests.
- Adapted from the official docs: the request body had trailing commas, `"my_key": "my_value",` and `},` after `targetingParameters`, which are invalid JSON.
- The source also shows PowerShell, C#, Go, Java, Node.js, PHP, Ruby and Python forms for create and get, the basic IMA SDK request without overrides, the create and get JSON responses, and a before / after HLS playlist example (ad segments are stitched in after `#EXT-X-DISCONTINUITY` tags from `dai.google.com`); these are omitted here. The Python `create_live_session` / `get_live_session` samples were left out because only partial fragments fit the page.

## Related

- [create-live-configs.md](./create-live-configs.md)
- [ima-sdk-html5.md](./ima-sdk-html5.md)
- [prepare-client-app-gam.md](./prepare-client-app-gam.md)
