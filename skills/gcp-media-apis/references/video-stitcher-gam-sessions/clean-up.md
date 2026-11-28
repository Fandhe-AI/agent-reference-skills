---
source: https://docs.cloud.google.com/video-stitcher/docs/how-to/gam/vod/clean-up
---

# Clean up Ad Manager VOD resources

Steps to avoid charges for resources used by the Ad Manager VOD integration: delete registered CDN keys, ask your Google representative to clean up resources created in your Ad Manager account, delete the VOD config, and delete VOD assets you hosted in Cloud Storage.

## Signature / Usage

### Clean-up steps

1. If CDN keys were registered, delete each CDN key you registered (https://docs.cloud.google.com/video-stitcher/docs/how-to/managing-cdn-keys#delete_cdn_key).
2. If you are completely done, you may contact your Google representative to help clean up the resources created on your Ad Manager account.
3. If you registered a VOD config, delete it with `projects.locations.vodConfigs.delete` (below).
4. If you used Cloud Storage to host your VOD asset and no longer require it, delete the bucket and resources.

### Delete the VOD config

```bash
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://videostitcher.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/vodConfigs/VOD_CONFIG_ID"
```

The response is a long-running operation (LRO) that you can query to track progress:

```text
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.common.OperationMetadata",
    "createTime": CREATE_TIME,
    "target": "projects/PROJECT_NUMBER/locations/LOCATION/vodConfigs/VOD_CONFIG_ID",
    "verb": "delete"
  },
  "done": false
}
```

## Notes

- Deleting the VOD config, CDN keys, and the Cloud Storage bucket is destructive; try it in a disposable project first. Deleting the bucket is covered by `gcp-storage`.
- Placeholders: `PROJECT_NUMBER` (your Google Cloud project number), `LOCATION` (the location of the VOD config; the source lists `us-central1`, `us-east1`, `us-west1`, `asia-east1`, `asia-south1`, `asia-southeast1`, `europe-west1`, `southamerica-east1`), `VOD_CONFIG_ID` (the user-defined identifier for the VOD config).
- The source also shows a PowerShell form.
- The response example uses an unquoted `CREATE_TIME` placeholder as written in the source, so it is shown in a `text` fence.
- Source: https://docs.cloud.google.com/video-stitcher/docs/how-to/gam/vod/clean-up (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [use-custom-integration.md](./use-custom-integration.md)
