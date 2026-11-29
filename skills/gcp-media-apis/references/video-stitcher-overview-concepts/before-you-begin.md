---
source: https://docs.cloud.google.com/video-stitcher/docs/how-to/gam/before-you-begin
---

# Before You Begin (Google Ad Manager Integration)

How to set up a Google Cloud project and service accounts for the Video Stitcher API with Google Ad Manager (GAM), link the service account to Ad Manager for livestreams, and meet the source manifest requirements.

## Signature / Usage

### Set up the project

```bash
gcloud init
```

Check that the following command outputs a text string without errors:

```bash
gcloud auth application-default print-access-token
```

### Activate the service account

```bash
gcloud config set project YOUR_PROJECT_ID
```

```bash
gcloud auth activate-service-account --key-file PATH_TO_YOUR_SERVICE_KEY
```

## Notes

- The source's check runs `gcloud auth application-default print-access-token` right after `gcloud init`. The gcloud CLI 593.0.0 help says this command prints a token for the current Application Default Credential (ADC), which is set by `gcloud auth application-default login`, `gcloud auth login --cred-file=/path/to/cred/file --update-adc` or the `GOOGLE_APPLICATION_CREDENTIALS` environment variable; if the check fails after `gcloud init`, set up ADC with one of these first.
- To create the service account you need the Create Service Accounts IAM role (`roles/iam.serviceAccountCreator`) and the Project IAM Admin role (`roles/resourcemanager.projectIamAdmin`).
- Grant the **Video Stitcher User** role (`roles/videostitcher.user`) to the service account.
- Create a **separate** service account with only permission to create a session, because an OAuth token is passed to a client application; a leaked token then cannot compromise resources such as VOD/live configs or CDN keys.
- Creating a service account key downloads a JSON key file to your computer (Console steps: Keys, Add key, Create new key). Console click-paths are otherwise omitted here.
- Livestream setup: in Ad Manager go to Admin > Global Settings, make sure API access is enabled, click Add a service account user, enter the service account email, and select a role that includes the **Manage video content with dynamic ad insertion from Google Cloud Video Stitcher** permission. This lets the API create livestream events on your behalf.
- The source recommends an Ad Manager custom role named **Live Stream Manager** for this service account, with at least these permissions: **Manage video content with dynamic ad insertion from Google Cloud Video Stitcher**; **View creatives** (required by the preceding permission); **View video content, bundles, and metadata**; **View content sources**.
- If your Ad Manager network uses teams, you must assign the "All entities" team to the service account user.
- The livestream is optional (HLS and MPEG-DASH are supported); keep it active and do not follow the Clean up section until done. The Live Stream API quickstarts use Application Default Credentials; to use this service account instead, make sure it has the **Live Stream Editor** role (`roles/livestream.editor`). Live Stream is covered in the same `gcp-media-apis` skill.
- VOD setup needs an MPEG-DASH (MPD) or HLS (M3U8) manifest and the segment files; you can create them with the Transcoder API.
- The API registers the config with Ad Manager by parsing the source manifest. Source manifest requirements:
  - HLS: the container format may be muxed MPEG-TS, unmuxed MPEG-TS or unmuxed FMP4; at least one rendition in the manifest has properly populated `codecs` and `bandwidth` fields.
  - MPEG-DASH: `MPD@type` set to dynamic (`@type="dynamic"`); `MPD@profiles` includes the ISO Live profile `urn:mpeg:dash:profile:isoff-live:2011`; should be multi-period with each period containing one or more Adaptation Sets; each Adaptation Set contains one or more Representations; the Representations contain or inherit a `SegmentTemplate` with the `$Number$` or the `$Time$` identifier; `@segmentAlignment` set to true for all Adaptation Sets; Representations must be non-empty.
- Source: https://docs.cloud.google.com/video-stitcher/docs/how-to/gam/before-you-begin (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-vod-configs.md](./create-vod-configs.md)
- [create-vod-source-files.md](./create-vod-source-files.md)
- [access-control.md](./access-control.md)
