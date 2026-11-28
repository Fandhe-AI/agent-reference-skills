---
source: https://docs.cloud.google.com/data-fusion/docs/how-to/enable-replication
---

# Enable Replication on a Cloud Data Fusion instance

Replication streams real-time data changes from operational databases. You can enable Replication on an existing instance by enabling the CDC accelerator, then deploy continuous change data capture (CDC) pipelines.

## Signature / Usage

### Enable the Replication accelerator (cURL)

Adapted (not in the official docs): the URL is quoted; the body field is `acceleratorType`, the `datafusion` v1 Discovery name, instead of the source's `accelerator_type` (see Notes).

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
    "https://datafusion.googleapis.com/v1/projects/PROJECT_NAME/locations/LOCATION/instances/INSTANCE_NAME?updateMask=accelerators" \
    -X PATCH \
    -d '{ "accelerators":[{"acceleratorType":"CDC", "state":"ENABLED"}]} '
```

If your instance has labels, include them in the request body so they are not overwritten:

Adapted (not in the official docs): the URL is quoted; the body field is `acceleratorType`, the `datafusion` v1 Discovery name, instead of the source's `accelerator_type` (see Notes).

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
    "https://datafusion.googleapis.com/v1/projects/PROJECT_NAME/locations/LOCATION/instances/INSTANCE_NAME?updateMask=accelerators" \
    -X PATCH \
    -d '{ "accelerators":[{"acceleratorType":"CDC", "state":"ENABLED"}], "labels":{"KEY_1":"VALUE_1","KEY_2":"VALUE_2"}}'
```

Replace `PROJECT_NAME` with the Google Cloud project name, `LOCATION` with the location (for example `us-east1`), `INSTANCE_NAME` with the Cloud Data Fusion instance name, and `KEY_1` and `VALUE_1` with the keys and values of your labels.

### Verify

1. Optional: click **System Admin**. **Delta Assessor** appears in the list of services and the Replication tile appears on the Cloud Data Fusion home page.
2. Check the status of the **Delta Assessor** service on **System Admin**. When the status is green, you can create replication jobs.

## Notes

- Source: https://docs.cloud.google.com/data-fusion/docs/how-to/enable-replication (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source passes the URL `https://datafusion.googleapis.com/v1/projects/PROJECT_NAME/locations/LOCATION/instances/INSTANCE_NAME?updateMask=accelerators` without quotes; the `?` is a glob character in the shell (zsh stops with "no matches found"), so the URL is quoted.
- Caution from the source: if the instance has labels when you enable the accelerator, attach the labels in the request body to prevent them from being overwritten.
- The request modifies a live instance (`updateMask=accelerators`); try it on a disposable instance first.
- Corrected from the official docs: the request bodies send `"accelerator_type":"CDC"`; the `datafusion` v1 Discovery document names the `Accelerator` fields `acceleratorType` and `state`, and the bodies use `"acceleratorType":"CDC"`.
- Source inconsistency: the `datafusion` v1 Discovery document describes the `Instance` field `accelerators` as "Output only. List of accelerators enabled for this CDF instance.", while the source updates it with `updateMask=accelerators`; the request is kept as the source writes it in that respect.

## Related

- [replication.md](./replication.md)
- [replication-ref.md](./replication-ref.md)
