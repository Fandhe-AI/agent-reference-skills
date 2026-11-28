---
source: https://docs.cloud.google.com/video-stitcher/docs/how-to/gam/live/prepare-client-app-gam
---

# Prepare a client application for Ad Manager live sessions

Collect the information Google Ad Manager needs to create a live stream session, generate short-lived OAuth tokens for testing, and build a service that hands this information (including tokens) to client applications securely using two service accounts.

## Signature / Usage

### Generate short-lived OAuth tokens for testing

Use the service account that has the **Video Stitcher User** role (`roles/videostitcher.user`). Replace `PATH_TO_YOUR_SERVICE_KEY` with the path to the JSON key file you downloaded.

```bash
gcloud auth activate-service-account --key-file PATH_TO_YOUR_SERVICE_KEY
```

Retrieve the OAuth 2.0 bearer token from the service account:

```bash
gcloud auth print-access-token
```

The token is short-lived; generate it again periodically with `gcloud auth print-access-token` and send the new tokens to your client applications.

### Create a service to provide information to client applications

When an application asks your service how to play a live stream, the service should return the information in the table below, and it must provide OAuth tokens to client applications securely. Configure it with two service accounts, one impersonating the other; one has the **Service Token Creator** role (the IAM role Service Account Token Creator, `roles/iam.serviceAccountTokenCreator`) and creates an OAuth token for the service account that has the **Video Stitcher User** role:

- Service account 1 (caller): has the **Service Token Creator** permission on service account 2 and impersonates service account 2 to client applications.
- Service account 2: the privilege-bearing service account that has the **Video Stitcher User** role to create sessions.

## Options / Props

### Required information for Ad Manager-enabled live stream sessions

| Field | Description |
|-------|-------------|
| `projectNumber` | Google Cloud project number (`PROJECT_NUMBER`) used to create Ad Manager-enabled sessions; alternatively, the project ID. |
| `region` | Location (`LOCATION`) where the live configuration is registered. |
| `liveConfigId` | Live config ID (`LIVE_CONFIG_ID`), the last part of `projects/PROJECT_NUMBER/locations/LOCATION/liveConfigs/LIVE_CONFIG_ID`. The config location must be the same location in which you create the session. |
| `customAssetKey` | Custom asset key (`CUSTOM_ASSET_KEY`) created during live config registration; the IMA SDK needs it to create the stream. |
| `networkCode` | Numeric identifier (`NETWORK_CODE`) of your Ad Manager network. |
| `oAuthToken` | Short-lived OAuth token for the service account with the **Video Stitcher User** role (`roles/videostitcher.user`). |

## Notes

- Source: https://docs.cloud.google.com/video-stitcher/docs/how-to/gam/live/prepare-client-app-gam (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Regenerating an OAuth token is a time-consuming operation; try to reuse an OAuth token as much as possible when creating sessions. The source says you can extend the lifetime of a token using the `--lifetime` flag and links it to the `gcloud auth application-default print-access-token` reference. In the gcloud 593.0.0 source (`surface/auth/application_default/print_access_token.py`), `--lifetime` takes a duration up to 43200s and is for service account impersonation only (it only works when the `--impersonate-service-account` flag or the `auth/impersonate_service_account` property is set); extending beyond 3600 seconds requires the org policy constraint `constraints/iam.allowServiceAccountCredentialLifetimeExtension`.
- For client library code samples that provide an OAuth token from your service, see "Create a short-lived access token" in the IAM docs (https://docs.cloud.google.com/iam/docs/create-short-lived-credentials-direct#sa-credentials-oauth).
- The source uses a downloaded service account key file (`gcloud auth activate-service-account --key-file`) only in its testing section; for production it describes the impersonation-based token service above.
- Distance line: general IAM, service accounts and ADC are covered by `gcp-foundation`.

## Related

- [ima-sdk-html5.md](./ima-sdk-html5.md)
- [managing-live-sessions-gam.md](./managing-live-sessions-gam.md)
- [create-live-configs.md](./create-live-configs.md)
