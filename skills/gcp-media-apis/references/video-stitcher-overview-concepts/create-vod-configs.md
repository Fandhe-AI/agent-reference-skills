---
source: https://docs.cloud.google.com/video-stitcher/docs/how-to/gam/vod/create-vod-configs
---

# Create a VOD Config for Google Ad Manager

For Ad Manager integration you create an ad tag for the VOD session and a VOD config; the Video Stitcher API registers the config with Ad Manager.

## Signature / Usage

### Create the VOD config

Save the request body in `request.json`:

```bash
cat > request.json << 'EOF'
{
  "sourceUri": "VOD_URI",
  "adTagUri": "AD_TAG_URI",
  "gamVodConfig": {
    "networkCode": "NETWORK_CODE"
  }
}
EOF
```

Send the request:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://videostitcher.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/vodConfigs?vodConfigId=VOD_CONFIG_ID"
```

The response is a long-running operation (placeholders are unquoted in the source):

```text
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.common.OperationMetadata",
    "createTime": CREATE_TIME,
    "target": "projects/PROJECT_NUMBER/locations/LOCATION/vodConfigs/VOD_CONFIG_ID",
    "verb": "create",
    "cancelRequested": false,
    "apiVersion": "v1"
  },
  "done": false
}
```

### Check for the result

If the response contains `"done: false"`, repeat the command until it contains `"done: true"`, then check that `state` is `READY`.

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://videostitcher.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/operations/OPERATION_ID"
```

```text
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.common.OperationMetadata",
    "createTime": CREATE_TIME,
    "endTime": END_TIME,
    "target": "projects/PROJECT_NUMBER/locations/LOCATION/vodConfigs/VOD_CONFIG_ID",
    "verb": "create"
  },
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.cloud.video.stitcher.v1.VodConfig",
    "name": "projects/PROJECT_NUMBER/locations/LOCATION/vodConfigs/VOD_CONFIG_ID",
    "sourceUri": "VOD_URI",
    "adTagUri": "AD_TAG_URI",
    "gamVodConfig": {
      "networkCode": "NETWORK_CODE"
    },
    "state": "READY"
  }
}
```

## Notes

- `PROJECT_NUMBER`: your Google Cloud project number, in the **Project number** field on the IAM Settings page.
- `LOCATION`: one of the supported regions: `us-central1`, `us-east1`, `us-west1`, `asia-east1`, `asia-south1`, `asia-southeast1`, `europe-west1`, `southamerica-east1`.
- `VOD_CONFIG_ID`: a user-defined identifier for the VOD config. It can only contain lower-case letters, numbers and hyphens; the first character must be a letter, the last character must be a letter or a number, and the entire ID has a 63 character maximum.
- `VOD_URI`: the URI of the media to stitch; it must reference an MPEG-DASH manifest (MPD) file or an HLS manifest (M3U8) file. Use a public URI or an unsigned URI for which you registered a CDN key. You must make the manifest files public so that the Video Stitcher API can access them; a public manifest can be fetched by anyone who has its URI.
- `AD_TAG_URI`: the URL for ad metadata retrieved from ad servers; for Ad Manager integration, this must be a valid Ad Manager video ad tag.
- `NETWORK_CODE`: the numeric identifier for your Ad Manager network, in the Global settings of the publisher account.
- Create the ad tag in Ad Manager first: add a new ad unit, activate ad rules, create a new ad rule (select the new ad unit in the **Targeting > Inventory** section), then generate a video ad tag with these modifications: Player SDK type **Google IMA SDK**; add `ad_rule=1` (for example `&ad_rule=1` at the end); add `vid_d=vod-asset-duration-in-secs` (for example `&vid_d=1800` for a 30 minute VOD asset); change `output=vast` to `output=xml_vmap1` (VMAP is the only supported output type).
- Do not create a VOD config if your target platform is the IMA SDK on Chromecast.
- The create call creates a long-running operation; copy `OPERATION_ID` (last part of the `name` field). See the LRO page: https://docs.cloud.google.com/video-stitcher/docs/how-to/manage-long-running-operations
- Optional fields such as custom headers (`source_fetch_options`): https://docs.cloud.google.com/video-stitcher/docs/reference/rest/v1/projects.locations.vodConfigs
- The source also shows PowerShell forms; they are omitted here.
- Source: https://docs.cloud.google.com/video-stitcher/docs/how-to/gam/vod/create-vod-configs (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [before-you-begin.md](./before-you-begin.md)
- [manage-long-running-operations.md](./manage-long-running-operations.md)
- [create-vod-source-files.md](./create-vod-source-files.md)
