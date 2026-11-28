---
source: https://docs.cloud.google.com/livestream/docs/how-to/preview-input-streams
---

# Preview input streams

Preview your Live Stream API input streams with very low latency to detect issues or events in near-real time, so you can take corrective actions such as pausing streams, inserting ads, or displaying slates. The page walks through creating an input endpoint and channel, sending a test stream with `ffmpeg`, calling `projects.locations.inputs.preview` to get an endpoint URL and bearer token, and playing the preview with mpegts.js or FFplay.

## Signature / Usage

Prerequisite: complete the **Before you begin** section of the Quickstart for an HLS live stream (https://docs.cloud.google.com/livestream/docs/quickstarts/quickstart-hls). Replace `PROJECT_NUMBER`, `LOCATION`, `INPUT_ID`, `CHANNEL_ID` and `BUCKET_NAME` first.

### Prepare the input endpoint and the channel

The source first creates an input endpoint (`projects.locations.inputs.create` with the request JSON body `{"type": "RTMP_PUSH"}`), gets its details (`projects.locations.inputs.get`) and copies the `uri` field as `INPUT_STREAM_URI`, then creates a channel (`projects.locations.channels.create`) that generates an HLS live stream with a single, high-definition (1280x720) rendition, and starts it (`projects.locations.channels.start`). These requests and the channel request JSON body are the same as on https://docs.cloud.google.com/livestream/docs/how-to/create-input-endpoints and https://docs.cloud.google.com/livestream/docs/how-to/create-channels.

### Send the input stream

Install `ffmpeg` (in Cloud Shell: `sudo apt install ffmpeg`), open a new terminal, and use `INPUT_STREAM_URI`:

```bash
ffmpeg -re -f lavfi -i "testsrc=size=1280x720 [out0]; sine=frequency=500 [out1]" \
  -acodec aac -vcodec h264 -f flv INPUT_STREAM_URI
```

### Get the endpoint URL and bearer token

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/inputs/INPUT_ID:preview"
```

The response (not valid JSON as written in the source; `ENDPOINT_URL` is a placeholder):

```text
{
  "uri":  ENDPOINT_URL, # For example, "preview.k3fhpvei3vvf.us-central1.livestream.goog/inputs/my-preview-input",
  "bearerToken": "BEARER_TOKEN"
}
```

### Display with mpegts.js

Put the `uri` and `bearerToken` values into this HTML and open it in a browser:

Adapted (not in the official docs): the `Authorization` value is `"Bearer BEARER_TOKEN"` instead of the source's `"BEARER_TOKEN"`, so the header carries the Bearer scheme.

```html
<html>
  <head>
  <script src="https://xqq.im/mpegts.js/dist/mpegts.js"></script>
  <video id="video" autoplay controls muted></video>
  <script>
    function main() {
      if (!mpegts.getFeatureList().mseLivePlayback) {
        console.log("MSE live playback is not supported by the browswer!")
        return;
      }
      var videoElement = document.getElementById("video");
      player = mpegts.createPlayer(
        {
          type: "mse",
          isLive: true,
          <!-- Placeholder: Replace ENDPOINT_URL with the actual endpoint URL -->
          url: "ENDPOINT_URL",
        },
        {
          headers: {
            <!-- Placeholder: Replace BEARER_TOKEN with the actual bearer token -->
            Authorization: "Bearer BEARER_TOKEN",
          },
        }
      );
      player.attachMediaElement(videoElement);
      player.load();
      player.play();
    }
    main();
  </script>
  </body>
</html>
```

### Display with FFplay

```bash
ffplay -headers "Authorization: Bearer BEARER_TOKEN" \
  -fflags nobuffer -flags low_delay -probesize 32 -analyzeduration 0 \
  ENDPOINT_URL
```

### Clean up

The source's clean-up steps: stop the channel (`projects.locations.channels.stop`; you must stop the channel before you can delete it), delete the channel (you must delete the channel before you can delete the input endpoint that is used by the channel), delete the input endpoint (`projects.locations.inputs.delete`), and delete the Cloud Storage bucket. The source's delete-channel samples use the URL parameter `?force=true` to force delete the channel:

```bash
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/channels/CHANNEL_ID?force=true"
```

## Options / Props

### Preview content format

| Item | Value |
|------|-------|
| Format | MPEG-TS |
| Video resolution | 640x480 |
| Video codec | H.264 |
| Video frame rate | 25 frames per second (FPS) |
| Audio codec | AAC |
| Audio sampling rate | 48 kHz |
| Protocol | HTTPS |

### Placeholders

| Name | Description |
|------|-------------|
| `PROJECT_NUMBER` | Google Cloud project number (Project number field on the IAM Settings page) |
| `LOCATION` | One of `us-central1`, `us-east1`, `us-east4`, `us-west1`, `us-west2`, `northamerica-northeast1`, `southamerica-east1`, `asia-east1`, `asia-east2`, `asia-south1`, `asia-northeast1`, `asia-southeast1`, `australia-southeast1`, `europe-north1`, `europe-west1`, `europe-west2`, `europe-west3`, `europe-west4` |
| `INPUT_ID` | User-defined input endpoint ID; 1-63 characters, begins and ends with `[a-z0-9]`, may contain dashes between characters (for example `my-input`) |
| `CHANNEL_ID` | User-defined channel ID; same 1-63 character rule |
| `BUCKET_NAME` | Cloud Storage bucket holding the live stream manifest and segment files |

## Notes

- The create, start, stop and delete calls return a long-running operation (LRO); see https://docs.cloud.google.com/livestream/docs/how-to/manage-long-running-operations to track it. Check that the operation is done before the next step.
- The preview format list in the source nests "Protocol: HTTPS" under the Audio item (after Codec and Sampling rate); it is shown as its own row in the table above.
- The mpegts.js player can only play the first audio track in a stream; `ffplay` switches audio tracks with the 'A' key.
- Corrected from the official docs: the source's mpegts.js HTML sets `Authorization: "BEARER_TOKEN"` and says to replace `BEARER_TOKEN` with the bearer token, which sends the token without an authentication scheme. The `projects.locations.inputs.preview` reference says of `bearerToken`: "For HTTP connections, this token should be included as a bearer token inside the Authorization header." (https://docs.cloud.google.com/livestream/docs/reference/rest/v1/projects.locations.inputs/preview, retrieved 2026-11-28), and the source's FFplay command sends `Authorization: Bearer BEARER_TOKEN`, so the HTML uses `"Bearer BEARER_TOKEN"`.
- The `bearerToken` is the bearer token required for authentication to the preview endpoint URL; the REST reference adds that the token expires after one hour.
- The mpegts.js HTML loads the player script from the third-party host `xqq.im` (`https://xqq.im/mpegts.js/dist/mpegts.js`), not from a Google Cloud domain; mpegts.js is a library available on GitHub (https://github.com/xqq/mpegts.js). The code is kept as the source writes it.
- The source's clean-up section is there "To avoid incurring charges to your Google Cloud account for the resources used on this page"; the `?force=true` delete is destructive, so try the flow in a disposable project first. The bucket deletion is a Console click-path (not shown here).
- If you used `ffmpeg` to send the input stream, the connection is automatically broken after you stop the channel.
- Omitted: the input endpoint create / get, channel create and channel start requests (repeated from the input endpoint and channel pages), the stop-channel and delete-input requests, PowerShell (`Invoke-WebRequest`) variants and example operation responses (which contain unquoted placeholders such as `CREATE_TIME`).
- The GET input response example in the source includes `"type": "RTMP_PUSH"`, a `uri` such as `rtmp://1.2.3.4/live/b8ebdd94-c8d9-4d88-a16e-b963c43a953b`, and `"tier": "HD"`.
- Live Stream has no local Discovery document, so field names are copied from the twin without further verification.
- Source: https://docs.cloud.google.com/livestream/docs/how-to/preview-input-streams (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [monitoring.md](./monitoring.md)
- [audit-logging.md](./audit-logging.md)
- [configure-private-pool.md](./configure-private-pool.md)
