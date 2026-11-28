---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project
---

# Configure your project for Agent Platform Pipelines

Set up the Google Cloud project, a service account with granular permissions, a Cloud Storage bucket for pipeline artifacts, and optionally a CMEK-encrypted Vertex ML Metadata store before running pipelines.

## Signature / Usage

### Create a service account and grant access

```bash
gcloud iam service-accounts create SERVICE_ACCOUNT_ID \
    --description="DESCRIPTION" \
    --display-name="DISPLAY_NAME" \
    --project=PROJECT_ID
```

```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="serviceAccount:SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com" \
    --role="roles/aiplatform.user"
```

Grant access to other resources the pipelines use:

```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="serviceAccount:SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com" \
    --role="ROLE_NAME"
```

Let the user who runs pipelines act as the service account:

```bash
gcloud iam service-accounts add-iam-policy-binding \
    SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com \
    --member="user:USER_EMAIL" \
    --role="roles/iam.serviceAccountUser"
```

### Or use the Compute Engine default service account

Enable the Compute Engine API, then grant access:

```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="serviceAccount:PROJECT_NUMBER-compute@developer.gserviceaccount.com" \
    --role="roles/aiplatform.user"
```

### Cloud Storage bucket for artifacts

```bash
gcloud storage buckets create gs://BUCKET_NAME --location=BUCKET_LOCATION --project=PROJECT_ID
```

```bash
gcloud storage buckets add-iam-policy-binding gs://BUCKET_NAME \
--member=serviceAccount:SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com \
--role=roles/storage.objectUser
```

For the Compute Engine default service account:

```bash
gcloud storage buckets add-iam-policy-binding gs://BUCKET_NAME \
--member=serviceAccount:PROJECT_NUMBER-compute@developer.gserviceaccount.com \
--role=roles/storage.objectUser
```

### Create a CMEK metadata store (optional)

Configure CMEK with Cloud Key Management Service first. Then create the project's default metadata store with a REST call (`POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores?metadata_store_id=default`). Save the request body in `request.json`:

Adapted (not in the official docs): removed the trailing comma after the `encryption_spec` object, which makes the source's request body invalid JSON.

```bash
cat > request.json << 'EOF'
{
  "encryption_spec": {
    "kms_key_name": "projects/PROJECT_ID/locations/LOCATION_ID/keyRings/KEY_RING/cryptoKeys/KEY_NAME"
  }
}
EOF
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores?metadata_store_id=default"
```

## Notes

- Placeholders: `SERVICE_ACCOUNT_ID` is the ID for the service account; `DESCRIPTION` (optional) a description of it; `DISPLAY_NAME` its display name; `PROJECT_ID` the project the service account (or bucket) belongs to; `ROLE_NAME` the IAM role to grant to the service account for other resources; `USER_EMAIL` the email address of the user that runs pipelines as this service account; `PROJECT_NUMBER` the project number of the Compute Engine default service account (named `PROJECT_NUMBER-compute@developer.gserviceaccount.com`; `gcloud iam service-accounts list` shows it); `BUCKET_LOCATION` the bucket location, for example `US-CENTRAL1`; `LOCATION_ID` your region; `KEY_RING` and `KEY_NAME` the Cloud KMS key ring and key for the metadata store.
- Minimum permissions to run a pipeline: `aiplatform.metadataStores.get`, `storage.buckets.get`, `storage.objects.create` and `storage.objects.get`; the first time you run a pipeline in a new project, also `aiplatform.metadataStores.create`. To run with minimal permissions, create a custom role with these permissions and grant it to the service account "instead of **roles/aiplatform.user**".
- If you don't specify a service account, the pipeline run uses the Compute Engine default service account. The source recommends creating a service account to run your pipelines and granting it granular permissions.
- "It might take some time for the access change to propagate."
- Pipeline runs store artifacts in Cloud Storage and metadata in Vertex ML Metadata. If the project's metadata store doesn't exist when you first run a pipeline, Agent Platform creates it, using the CMEK key used when you run the pipeline for the first time; "After the metadata store is created, it uses a CMEK key that's different from the CMEK key used in a pipeline run." To use CMEK, create the metadata store with your key before you run a pipeline.
- Enabling APIs needs `serviceusage.services.enable` (Owner `roles/owner` or Service Usage Admin `roles/serviceusage.serviceUsageAdmin`).
- You can use Artifact Registry to host container images and Kubeflow Pipelines templates (Artifact Registry is in `gcp-devops`). Service accounts and IAM in general are in `gcp-foundation`, CMEK in `gcp-security`, Cloud Storage in `gcp-storage`.
- Corrected from the official docs: the request body ended the `"encryption_spec": {...}` object with a trailing comma (`},` before the closing `}`). The snake_case field names `encryption_spec` / `kms_key_name` and the `metadata_store_id` query parameter are kept as written (proto3 JSON accepts the proto field names; the `aiplatform.v1` Discovery document writes `encryptionSpec`, `kmsKeyName` and `metadataStoreId`).
- The source also shows the PowerShell form of the REST call and an example response (a long-running operation with `CreateMetadataStoreOperationMetadata`); omitted.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [build-pipeline.md](./build-pipeline.md)
- [run-pipeline.md](./run-pipeline.md)
- [create-pipeline-template.md](./create-pipeline-template.md)
