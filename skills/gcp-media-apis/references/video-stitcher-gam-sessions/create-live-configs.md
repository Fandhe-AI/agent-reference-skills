---
source: https://docs.cloud.google.com/video-stitcher/docs/how-to/gam/live/create-live-configs
---

# Create a Video Stitcher live config for Google Ad Manager

For Ad Manager integration, create a live configuration for a livestream event; the Video Stitcher API registers this config with Ad Manager. Before that, register a slate (any MP4 file with at least one audio track) that the API inserts when ads can't be inserted. The slate can be a default network slate created in Ad Manager or a slate created with the Video Stitcher API (`projects.locations.slates.create`, with the `gamSlate` object).

## Signature / Usage

### Create a slate with the Video Stitcher API

Skip this step if you created a default network slate in Ad Manager (see "Create a slate to fill content gaps" in Ad Manager help). The request body must include `gamSlate` to use the slate with Google Ad Manager.

```bash
cat > request.json << 'EOF'
{
  "uri": "SLATE_URL",
  "gamSlate": {
    "networkCode": "NETWORK_CODE"
  }
}
EOF
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://videostitcher.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/slates?slateId=SLATE_ID"
```

The response is a long-running operation (LRO); copy the returned `OPERATION_ID`, the last part of the `name` field.

### Check for the result

Use `projects.locations.operations.get`. If the response contains `"done: false"`, repeat the command until it contains `"done: true"`.

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://videostitcher.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/operations/OPERATION_ID"
```

The completed operation's `response` is the `Slate`, including `gamSlate.networkCode` and `gamSlate.gamSlateId`.

### Create the live config

Use `projects.locations.liveConfigs.create`. Optional fields (such as custom headers via `sourceFetchOptions`) are in the live config REST reference. The registration with Ad Manager is asynchronous and may take a couple of minutes.

Adapted (not in the official docs): removed the trailing comma after `"networkCode": "NETWORK_CODE"` so the request body is valid JSON.

```bash
cat > request.json << 'EOF'
{
  "sourceUri": "SOURCE_LIVESTREAM_URI",
  "adTagUri": "AD_TAG_URI",
  "defaultSlate": "projects/PROJECT_NUMBER/locations/LOCATION/slates/SLATE_ID",
  "gamLiveConfig": {
    "networkCode": "NETWORK_CODE"
  },
  "adTracking": "AD_TRACKING"
}
EOF
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     -H "x-goog-user-project: PROJECT_NUMBER" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://videostitcher.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/liveConfigs?liveConfigId=LIVE_CONFIG_ID"
```

The response is an LRO; check it as in "Check for the result".

### Get the config

Use `projects.locations.liveConfigs.get`. Copy the returned `customAssetKey` (`CUSTOM_ASSET_KEY`); it is sent to the Interactive Media Ads (IMA) SDK in a later step.

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://videostitcher.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/liveConfigs/LIVE_CONFIG_ID"
```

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

## Notes

- Source: https://docs.cloud.google.com/video-stitcher/docs/how-to/gam/live/create-live-configs (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Placeholders:
  - `PROJECT_NUMBER`: your Google Cloud project number (the **Project number** field on the IAM Settings page).
  - `LOCATION`: one of the supported regions; the source lists `us-central1`, `us-east1`, `us-west1`, `asia-east1`, `asia-south1`, `asia-southeast1`, `europe-west1`, `southamerica-east1`.
  - `SLATE_ID`, `LIVE_CONFIG_ID`: user-defined identifiers; only lower-case letters, numbers, and hyphens; the first character must be a letter, the last character must be a letter or a number, and the entire ID has a 63 character maximum.
  - `SLATE_URL`: the public URI for an MP4 video with at least one audio track.
  - `NETWORK_CODE`: the numeric identifier for your Ad Manager network (in the **Global settings** for the publisher account).
  - `SOURCE_LIVESTREAM_URI`: the source URL of the livestream video manifest; it must be accessible to the Video Stitcher API, either publicly accessible or, if URL signing is enabled for the CDN, with a registered CDN key provided to the Video Stitcher API. For a test livestream created with the Live Stream API, it is the URI of the `main.m3u8` or `main.mpd` file in the Cloud Storage bucket.
  - `AD_TAG_URI`: the URL for ad metadata retrieved from ad servers; for Ad Manager integration, it must be a valid Ad Manager live video ad tag. When generating it in Ad Manager: enable **Live traffic**, select **Google IMA SDK** as the **Player SDK type**, and add the parameter `ad_rule=0` to the tag (for example, add `&ad_rule=0` to the end).
  - `AD_TRACKING`: `CLIENT` for IMA SDK integrations, `SERVER` for server-side ad tracking; you may override it per session later.
- If you created a default network slate in Ad Manager, remove the `defaultSlate` field from the live config request to use it.
- `"done: false"` / `"done: true"` are written this way in the source; the REST field is `done`.
- Adapted from the official docs: the request body had a trailing comma, `"networkCode": "NETWORK_CODE",` followed by `},`, which is invalid JSON.
- Omitted: the LRO response examples of the slate and live config requests and the completed slate operation (the source's completed-slate example omits a comma after `"networkCode": "NETWORK_CODE"` and writes `createTime` / `endTime` unquoted), and PowerShell variants of each request.
- The curl for the live config request uses an Application Default Credentials token and `x-goog-user-project`; the source notes that `GOOGLE_APPLICATION_CREDENTIALS` must be set to the path for your service account private key file.

## Related

- [managing-live-sessions-gam.md](./managing-live-sessions-gam.md)
- [ima-sdk-html5.md](./ima-sdk-html5.md)
- [prepare-client-app-gam.md](./prepare-client-app-gam.md)
