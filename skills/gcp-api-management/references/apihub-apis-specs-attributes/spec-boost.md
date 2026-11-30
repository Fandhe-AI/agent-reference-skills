---
source: https://docs.cloud.google.com/apigee/docs/apihub/spec-boost
---

# Specification boost add-on

Specification boost is an AI-powered add-on (Preview, Pre-GA Offerings Terms) that generates boosted versions of API specifications with richer examples, clearer descriptions and better error documentation, making them agent ready. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Enable specification boost

Requires the **API hub Add-on Admin** (`roles/apihub.addonsAdmin`) role. Enabling can take 10 minutes and triggers an asynchronous operation that boosts all specification files.

Adapted (not in the official docs): the `Authorization` header is in double quotes (inside single quotes `$(gcloud auth print-access-token)` is not expanded) and the fence is tagged `bash`.

```bash
curl --location 'https://apihub.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/addons/system-specboost:manageConfig' \
  --header "Authorization: Bearer $(gcloud auth print-access-token)" \
  --header 'Content-Type: application/json' \
  --data '{
    "name": "projects/PROJECT_ID/locations/LOCATION/addons/system-specboost",
    "config": {
      "allDataAddonConfig": {
        "enabled": true
      }
    }
  }'
```

### Disable specification boost

Adapted (not in the official docs): the `Authorization` header is in double quotes (inside single quotes `$(gcloud auth print-access-token)` is not expanded) and the fence is tagged `bash`.

```bash
curl --location 'https://apihub.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/addons/system-specboost:manageConfig' \
  --header "Authorization: Bearer $(gcloud auth print-access-token)" \
  --header 'Content-Type: application/json' \
  --data '{
    "name": "projects/PROJECT_ID/locations/LOCATION/addons/system-specboost",
    "config": {
      "allDataAddonConfig": {
        "enabled": false
      }
    }
  }'
```

## Options / Props

| Placeholder | Description |
|-------------|-------------|
| `PROJECT_ID` | The ID of the host project for your API hub instance. |
| `LOCATION` | The location where your API hub instance is hosted. |

### Supported regions

Specification boost is only available for API hub instances provisioned in these regions:

| Region |
|--------|
| `us-central1` |
| `us-east4` |
| `us-west1` |
| `europe-west1` |
| `europe-west2` |
| `europe-west3` |
| `europe-west4` |
| `europe-southwest1` |
| `asia-east1` |
| `asia-northeast1` |
| `asia-south1` |
| `asia-southeast1` |
| `australia-southeast2` |

### Limitations

| Limitation |
|------------|
| Only available for API hub instances in the supported regions. |
| You can't select specific specification files to boost; all are boosted asynchronously after the add-on is enabled. |
| Boosted content can't replace or be merged into the original specification file. |
| At this time, not available for customers using VPC-SC. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/apihub/spec-boost (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Preview: "This feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms. Pre-GA features are available "as is" and might have limited support."
- AI can make mistakes: review all boosted specifications carefully before using them in production.
- Boosted specifications do not overwrite originals; they are created as versions of the same specification file and shown in the **Boosted specification** column (**View diff** in the row menu). Once enabled, any new or updated specification file is boosted automatically and asynchronously.
- Disabling the add-on does not delete boosted specifications already generated; it takes a few minutes and the Console asks you to enter `disable`.
- Corrected from the official docs: the original blocks were tagged `sh` and wrote `--header 'Authorization: Bearer $(gcloud auth print-access-token)'`.
- The source also shows the Console steps.

## Related

- [manage-specifications.md](./manage-specifications.md)
- [validate-spec.md](./validate-spec.md)
