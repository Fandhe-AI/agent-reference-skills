---
source: https://docs.cloud.google.com/video-stitcher/docs/how-to/gam/live/ima-sdk/html5
---

# Play Video Stitcher livestreams with the IMA DAI SDK for HTML5

Use the IMA DAI SDK for HTML5 to request and play a livestream for an event registered with the Video Stitcher API (Ad Manager live config), and to insert an ad break during playback. It expands the basic example from the IMA DAI "Get started" guide. Completed samples exist for HLS (`cloudstitching/hls_js`) and DASH (`cloudstitching/dash_js`) in `googleads/googleads-ima-html5-dai`. The SDK supports both HLS and DASH, but each needs a different media player or extension such as HLS.js or DASH.js; this guide configures HLS.js.

## Signature / Usage

### Host the sample locally

Download the IMA DAI examples for HTML5, extract the HLS.js Simple sample into a new folder, and start a web server there. `http.server` is only available in Python 3.x; any other web server works. Open `localhost:8000`; your browser must support HLS.js.

```bash
python3 -m http.server 8000
```

### Request a livestream

To replace the sample VOD stream with your livestream, add a function that returns a `VideoStitcherLiveStreamRequest`, which automatically creates an ad session with Google Ad Manager. The two snippets below are excerpts of one source example: the first is its `initPlayer` function (ID3 metadata from HLS.js is passed to the stream manager); the `let streamManager;` declaration at the top and the `initiatePlayback` function after it are left out, and the source itself elides other parts of the sample with `...`.

```javascript
function initPlayer() {
  videoElement = document.getElementById('video');
  adUiElement = document.getElementById('adUi');
  streamManager = new google.ima.dai.api.StreamManager(
    videoElement,
    adUiElement
  );
  streamManager.addEventListener(
      [
        google.ima.dai.api.StreamEvent.Type.LOADED,
        google.ima.dai.api.StreamEvent.Type.ERROR,
        google.ima.dai.api.StreamEvent.Type.AD_BREAK_STARTED,
        google.ima.dai.api.StreamEvent.Type.AD_BREAK_ENDED
      ],
      onStreamEvent, false);

  hls.on(Hls.Events.FRAG_PARSING_METADATA, function(event, data) {
    if (streamManager && data) {
      // For each ID3 tag in our metadata, we pass in the type - ID3, the
      // tag data (a byte array), and the presentation timestamp (PTS).
      data.samples.forEach(function(sample) {
        streamManager.processMetadata('ID3', sample.data, sample.pts);
      });
    }
  });

  videoElement.addEventListener('pause', () => {
    playButton.style.display = 'block';
  });

  playButton.addEventListener('click', initiatePlayback);
}
```

The second excerpt is the `requestVideoStitcherStream` function at the end of the same example, with the source's original indentation:

```javascript
function requestVideoStitcherStream() {
const streamRequest = new google.ima.dai.api.VideoStitcherLiveStreamRequest();
streamRequest.liveStreamEventId = 'LIVE_CONFIG_ID';
streamRequest.region = 'LOCATION';
streamRequest.projectNumber = 'PROJECT_NUMBER';
streamRequest.oAuthToken = 'OAUTH_TOKEN';
streamRequest.networkCode = 'NETWORK_CODE';
streamRequest.customAssetKey = 'CUSTOM_ASSET_KEY';
streamManager.requestStream(streamRequest);
}
```

### (Optional) Streaming session options

Override the default Video Stitcher configuration with `VideoStitcherLiveStreamRequest.videoStitcherSessionOptions`. This example overrides the manifest options to request two stream manifests with renditions ordered from lowest to highest bitrate. It is an excerpt: the source block starts with `...` (the surrounding code that creates `streamRequest` is left out).

```javascript
// The following session options are examples. Use session options
// that are compatible with your video stream.
streamRequest.videoStitcherSessionOptions = {
"manifestOptions": {
"bitrateOrder": "ascending"
}
};

streamManager.requestStream(streamRequest);
```

## Notes

- Source: https://docs.cloud.google.com/video-stitcher/docs/how-to/gam/live/ima-sdk/html5 (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Variables for the IMA SDK: `LOCATION` (the Google Cloud region where your live config was created), `PROJECT_NUMBER` (the Google Cloud project number using the Video Stitcher API), `OAUTH_TOKEN` (a service account's short-lived OAuth token with the Video Stitcher user role, `roles/videostitcher.user`; it can be reused across multiple requests as long as it has not expired), `NETWORK_CODE` (the Ad Manager network code for requesting ads), `LIVE_CONFIG_ID` (the live config ID you specified when creating your livestream event), `CUSTOM_ASSET_KEY` (the Ad Manager custom asset key generated when creating the live config). For generating the token, see [prepare-client-app-gam.md](./prepare-client-app-gam.md).
- `VideoStitcherLiveStreamRequest` supports HLS streams and multiple-period DASH streams; ad breaks are inserted only between DASH periods. The IMA sample apps only demonstrate HLS stream requests. For a DASH-compatible player, listen to your player's progress events and pass the metadata to `StreamManager.processMetadata()`, which takes `type` (a string that must be `'ID3'` for HLS streams and `'urn:google:dai:2018'` for DASH streams), `data` (for DASH event messages, the message data string) and `timestamp` (a number, the event message start time for DASH streams). Send the metadata as soon and as often as your player events can provide; if metadata is missing or not correct, the IMA DAI SDK might not trigger ad events.
- If you provide an unrecognized session option, the Video Stitcher API responds with an HTTP 400 error.
- For local testing with livestream files in a Cloud Storage bucket, enable CORS for origin `http://localhost:8000`.
- Ad breaks are marked in the manifest by ad markers inserted by the live stream encoder. With your own livestream you insert the ad marker yourself (see the Video Stitcher ad markers documentation for supported HLS and DASH markers). For a stream created with the Live Stream API, insert an ad break channel event. The ad is played immediately after the ad break is inserted.
- When done, follow the livestream clean-up guide (https://cloud.google.com/video-stitcher/docs/how-to/gam/live/clean-up) to remove unneeded resources and assets, and end the local server with `ctrl+C`.

## Related

- [create-live-configs.md](./create-live-configs.md)
- [managing-live-sessions-gam.md](./managing-live-sessions-gam.md)
- [prepare-client-app-gam.md](./prepare-client-app-gam.md)
