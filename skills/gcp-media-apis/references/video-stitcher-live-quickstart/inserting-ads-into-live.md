---
source: https://docs.cloud.google.com/video-stitcher/docs/quickstarts/inserting-ads-into-live
---

# Insert Ads into Livestreams (Video Stitcher API Quickstart)

Quickstart for inserting ads into a livestream with the Video Stitcher API using `curl`, PowerShell, or the client libraries. The flow is: (optionally) register a CDN key, create a slate, create a live config, create a live session, play the returned `playUri`, insert ad breaks, then clean up. All requests use API version `v1` at `https://videostitcher.googleapis.com`. Create and delete operations for CDN keys, slates and live configs are long-running operations (LRO).

## Signature / Usage

### Prerequisites

- This quickstart requires an MPEG-DASH or HTTP Live Streaming (HLS) manifest file. You can create one by following one of the Live Stream API quickstarts up through the **Play the generated livestream** section (https://docs.cloud.google.com/livestream/docs/quickstart).
- A content delivery network (CDN) is optional. If you haven't configured one, follow the Media CDN quickstart (https://docs.cloud.google.com/media-cdn/docs/quickstart) with these modifications: upload MPEG-DASH or HLS manifest files and media segments into the Cloud Storage bucket; you don't have to make the bucket publicly readable; you can use signed URLs or unsigned URLs.

### 1. Create a CDN key (Media CDN)

Only needed if the video asset is protected by URL signing; skip to the slate step if you are not using a CDN or your CDN uses unsigned URLs. Uses `projects.locations.cdnKeys.create`.

```bash
cat > request.json << 'EOF'
{
  "hostname": "HOSTNAME",
  "mediaCdnKey": {
    "keyName": "MEDIA_CDN_KEYNAME",
    "privateKey": "MEDIA_CDN_PRIVATE_KEY"
  }
}
EOF
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://videostitcher.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/cdnKeys?cdnKeyId=CDN_KEY_ID"
```

Response (copy `OPERATION_ID`, the last part of `name`):

```text
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.common.OperationMetadata",
    "createTime": CREATE_TIME,
    "target": "projects/PROJECT_NUMBER/locations/LOCATION/cdnKeys/CDN_KEY_ID",
    "verb": "create",
    "cancelRequested": false,
    "apiVersion": "v1"
  },
  "done": false
}
```

Cloud CDN request body (same endpoint and curl command):

```bash
cat > request.json << 'EOF'
{
  "hostname": "HOSTNAME",
  "googleCdnKey": {
    "keyName": "GCDN_KEYNAME",
    "privateKey": "GCDN_PRIVATE_KEY"
  }
}
EOF
```

Akamai CDN request body (same endpoint and curl command):

```bash
cat > request.json << 'EOF'
{
  "hostname": "HOSTNAME",
  "akamaiCdnKey": {
    "tokenKey": "AKAMAI_TOKEN_KEY"
  }
}
EOF
```

### 2. Check an operation's result

Use `projects.locations.operations.get`. If the response contains `"done: false"`, repeat the command until the response contains `"done: true"`.

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://videostitcher.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/operations/OPERATION_ID"
```

Completed CDN key operation (the source's completed slate operation differs only in `target` and `response`):

```text
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.common.OperationMetadata",
    "createTime": CREATE_TIME,
    "endTime": END_TIME,
    "target": "projects/PROJECT_NUMBER/locations/LOCATION/cdnKeys/CDN_KEY_ID",
    "verb": "create",
    "cancelRequested": false,
    "apiVersion": "v1"
  },
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.cloud.video.stitcher.v1.CdnKey",
    "name": "projects/PROJECT_NUMBER/locations/LOCATION/cdnKeys/CDN_KEY_ID",
    "hostname": "HOSTNAME",
    "mediaCdnKey": {
      "keyName": "MEDIA_CDN_KEYNAME"
    }
  }
}
```

### 3. Create a slate

The Video Stitcher API inserts a default slate video when ads can't be inserted. The slate video can be any MP4 file with at least one audio track. You can skip this step if you want to use in-stream ads instead of a slate in the absence of ads. Uses `projects.locations.slates.create`.

```bash
cat > request.json << 'EOF'
{
  "uri": "SLATE_URL"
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

### 4. Create the live config

Many live sessions can share the same live config. Uses `projects.locations.liveConfigs.create`.

```bash
cat > request.json << 'EOF'
{
  "sourceUri": "SOURCE_LIVESTREAM_URI",
  "adTagUri": "AD_TAG_URI",
  "defaultSlate": "projects/PROJECT_NUMBER/locations/LOCATION/slates/SLATE_ID",
  "adTracking": "SERVER",
  "stitchingPolicy": "CUT_CURRENT"
}
EOF
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://videostitcher.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/liveConfigs?liveConfigId=LIVE_CONFIG_ID"
```

Python:

```python
import argparse

from google.cloud.video import stitcher_v1
from google.cloud.video.stitcher_v1.services.video_stitcher_service import (
    VideoStitcherServiceClient,
)


def create_live_config(
    project_id: str,
    location: str,
    live_config_id: str,
    live_stream_uri: str,
    ad_tag_uri: str,
    slate_id: str,
) -> stitcher_v1.types.LiveConfig:
    """Creates a live config.
    Args:
        project_id: The GCP project ID.
        location: The location in which to create the live config.
        live_config_id: The user-defined live config ID.
        live_stream_uri: Uri of the livestream to stitch; this URI must reference either an MPEG-DASH
                    manifest (.mpd) file or an M3U playlist manifest (.m3u8) file.
        ad_tag_uri: Uri of the ad tag.
        slate_id: The user-defined slate ID of the default slate to use when no slates are specified in an ad break's message.

    Returns:
        The live config resource.
    """

    client = VideoStitcherServiceClient()

    parent = f"projects/{project_id}/locations/{location}"
    default_slate = f"projects/{project_id}/locations/{location}/slates/{slate_id}"

    live_config = stitcher_v1.types.LiveConfig(
        source_uri=live_stream_uri,
        ad_tag_uri=ad_tag_uri,
        ad_tracking="SERVER",
        stitching_policy="CUT_CURRENT",
        default_slate=default_slate,
    )

    operation = client.create_live_config(
        parent=parent, live_config_id=live_config_id, live_config=live_config
    )
    response = operation.result()
    print(f"Live config: {response.name}")
    return response
```

### 5. Get the live config

Uses `projects.locations.liveConfigs.get`.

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
  "state": "READY",
  "adTracking": "SERVER",
  "defaultSlate": "projects/PROJECT_NUMBER/locations/LOCATION/slates/SLATE_ID",
  "stitchingPolicy": "CUT_CURRENT"
}
```

### 6. Create a live session

Uses `projects.locations.liveSessions.create`.

```bash
cat > request.json << 'EOF'
{
  "liveConfig": "projects/PROJECT_NUMBER/locations/LOCATION/liveConfigs/LIVE_CONFIG_ID"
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

```text
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/liveSessions/SESSION_ID",
  "playUri": "PLAY_URI",
  "liveConfig": "projects/PROJECT_NUMBER/locations/LOCATION/liveConfigs/LIVE_CONFIG_ID",
}
```

### 7. Play, insert ad breaks, confirm

Play the stream using the URI in the `playUri` field. In Shaka Player (https://shaka-player-demo.appspot.com/demo/): click **Custom Content**, click **+**, paste the `playUri` value into **Manifest URL**, type a **Name**, click **Save**, then click **Play**.

The Video Stitcher API inserts ads retrieved from the ad tag for each ad break. Ad breaks are denoted in the manifest using ad markers inserted by the livestream encoders (https://docs.cloud.google.com/video-stitcher/docs/concepts/ad-markers). If you used the Live Stream API to create your livestream, you can use channel events to insert ad breaks (https://docs.cloud.google.com/livestream/docs/how-to/create-channel-events).

An ad must be encoded before it can be stitched into a live session. If you see slate video instead of an ad, wait for ad encoding and insert another ad break.

### 8. Clean up

Delete the live config:

```bash
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://videostitcher.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/liveConfigs/LIVE_CONFIG_ID"
```

Delete the slate:

```bash
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://videostitcher.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/slates/SLATE_ID"
```

Delete the CDN key:

```bash
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://videostitcher.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/cdnKeys/CDN_KEY_ID"
```

Optionally revoke credentials:

```bash
gcloud auth application-default revoke
```

```bash
gcloud auth revoke
```

## Notes

- Source: https://docs.cloud.google.com/video-stitcher/docs/quickstarts/inserting-ads-into-live (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Placeholders:
  - `PROJECT_NUMBER`: your Google Cloud project number (the **Project number** field on the IAM Settings page).
  - `LOCATION`: the location of the resource; use one of the supported regions (https://docs.cloud.google.com/video-stitcher/docs/locations). The source lists `us-central1`, `us-east1`, `us-west1`, `asia-east1`, `asia-south1`, `asia-southeast1`, `europe-west1` and `southamerica-east1`.
  - `CDN_KEY_ID`, `SLATE_ID`, `LIVE_CONFIG_ID`: user-defined identifiers (the CDN key ID becomes the final component of the CDN key's resource name). Each can only contain lower-case letters, numbers, and hyphens; the first character must be a letter, the last character must be a letter or a number, and the entire ID has a 63 character maximum.
  - `HOSTNAME`: the hostname of the CDN to associate with the CDN key (for example, an IP address like `35.190.60.252` or a domain name like `cdn.example.com`).
  - `MEDIA_CDN_KEYNAME`: the keyset name of the Media CDN key; `MEDIA_CDN_PRIVATE_KEY`: the 64-byte Ed25519 private key as a base64-encoded string.
  - `GCDN_KEYNAME`: the name of the Cloud CDN key; `GCDN_PRIVATE_KEY`: the base64-encoded string secret for the Cloud CDN key; `AKAMAI_TOKEN_KEY`: the base64-encoded string token key for the Akamai CDN edge configuration.
  - `SLATE_URL`: the public URI for an MP4 video with at least one audio track.
  - `SOURCE_LIVESTREAM_URI`: the URI of the livestream manifest; use a public URI or an unsigned URI for which you registered a CDN key. The Python sample says it must reference either an MPEG-DASH manifest (`.mpd`) or an M3U playlist manifest (`.m3u8`).
  - `AD_TAG_URI`: the public URI for the default ad tag. If you don't have one, you can use a Single Inline Linear sample (https://developers.google.com/interactive-media-ads/docs/sdks/html5/client-side/tags).
  - `OPERATION_ID`: the identifier for the operation (the last part of the LRO `name`).
- Live sessions are ephemeral: the Video Stitcher API generates a unique session ID for each request, and a session expires if the `playUri` is not requested within the past 5 minutes.
- Creating and deleting CDN keys, slates and live configs returns an LRO; poll `projects.locations.operations.get` until `"done: true"`.
- You must manually delete all user-generated content from your project (for example, slates and CDN keys). The Video Stitcher API does not automatically delete this content, even if you remove the service or delete the project. Try the create / delete steps in a disposable project first.
- The CDN key request bodies carry private key material (`MEDIA_CDN_PRIVATE_KEY`, `GCDN_PRIVATE_KEY`, `AKAMAI_TOKEN_KEY`); the source writes them as placeholders.
- The operation and session responses are shown in `text` fences because the source writes placeholders such as `CREATE_TIME` unquoted and the session response has a trailing comma; they are not valid JSON as printed.
- The source also shows PowerShell (Windows), C#, Go, Java, Node.js, PHP, Ruby and Python versions of the CDN key, slate, get-config, live session and delete steps; only the Python `create_live_config` sample is kept here.
- Distance lines: creating the source livestream is covered by the Live Stream API pages of this skill; Media CDN / Cloud CDN setup belongs to `gcp-load-balancing`; Cloud Storage buckets belong to `gcp-storage`.

## Related

- [Video Stitcher API reference documentation](https://docs.cloud.google.com/video-stitcher/docs/reference)
- [Live Stream API quickstart](https://docs.cloud.google.com/livestream/docs/quickstart)
