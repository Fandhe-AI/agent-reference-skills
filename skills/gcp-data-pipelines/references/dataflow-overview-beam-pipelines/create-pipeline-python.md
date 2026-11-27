---
source: https://docs.cloud.google.com/dataflow/docs/guides/create-pipeline-python
---

# Create a Dataflow pipeline using Python

Build an Apache Beam pipeline with the Apache Beam SDK for Python (the `wordcount` example), run it with the direct local runner, then run it on the Dataflow service.

## Signature / Usage

### Grant roles and create a bucket

Run the command once for each of the roles `roles/dataflow.admin`, `roles/dataflow.worker` and `roles/storage.objectAdmin` (see Notes), replacing `SERVICE_ACCOUNT_ROLE`.

```bash
gcloud projects add-iam-policy-binding PROJECT_ID --member="serviceAccount:PROJECT_NUMBER-compute@developer.gserviceaccount.com" --role=SERVICE_ACCOUNT_ROLE
```

```bash
gcloud storage buckets create gs://BUCKET_NAME --default-storage-class STANDARD --location US
```

### Set up Python and install the SDK

```bash
python --version
python -m pip --version
```

```bash
pip install apache-beam[gcp]
```

### Run locally

```bash
python -m apache_beam.examples.wordcount \
  --output outputs
```

```bash
more outputs*
```

### Run on the Dataflow service

```bash
python -m apache_beam.examples.wordcount \
    --region DATAFLOW_REGION \
    --input gs://dataflow-samples/shakespeare/kinglear.txt \
    --output gs://BUCKET_NAME/results/outputs \
    --runner DataflowRunner \
    --project PROJECT_ID \
    --temp_location gs://BUCKET_NAME/tmp/
```

### View results

```bash
gcloud storage ls gs://BUCKET_NAME/results/outputs* --long
```

```bash
gcloud storage cat gs://BUCKET_NAME/results/outputs*
```

### Modify the pipeline (case-insensitive word count)

Download `wordcount.py` from the Apache Beam GitHub repository and examine the pipeline steps in the `run` function:

```python
counts = (
        lines
        | 'Split' >> (beam.ParDo(WordExtractingDoFn()).with_output_types(str))
        | 'PairWithOne' >> beam.Map(lambda x: (x, 1))
        | 'GroupAndSum' >> beam.CombinePerKey(sum))
```

Lowercase the words after `Split`. This maps `str.lower` onto every word, equivalent to `beam.Map(lambda word: str.lower(word))`.

```python
counts = (
        lines
        | 'Split' >> (beam.ParDo(WordExtractingDoFn()).with_output_types(str))
        | 'lowercase' >> beam.Map(str.lower)
        | 'PairWithOne' >> beam.Map(lambda x: (x, 1))
        | 'GroupAndSum' >> beam.CombinePerKey(sum))
```

```bash
python wordcount.py \
    --region DATAFLOW_REGION \
    --input gs://dataflow-samples/shakespeare/kinglear.txt \
    --output gs://BUCKET_NAME/results/outputs \
    --runner DataflowRunner \
    --project PROJECT_ID \
    --temp_location gs://BUCKET_NAME/tmp/
```

### Clean up

Delete the bucket (Console) and revoke the roles from the Compute Engine default service account (run once per role).

```bash
gcloud projects remove-iam-policy-binding PROJECT_ID \
    --member=serviceAccount:PROJECT_NUMBER-compute@developer.gserviceaccount.com \
    --role=SERVICE_ACCOUNT_ROLE
```

```bash
gcloud auth application-default revoke
```

```bash
gcloud auth revoke
```

## Notes

- IAM roles granted to the Compute Engine default service account:
  - `roles/dataflow.admin`
  - `roles/dataflow.worker`
  - `roles/storage.objectAdmin`
- Placeholders:
  - `PROJECT_ID`: Your project ID.
  - `PROJECT_NUMBER`: Your project number (see Identify projects or `gcloud projects describe`).
  - `BUCKET_NAME`: A unique bucket name. Don't include sensitive information: the bucket namespace is global and publicly visible. Bucket settings: storage class `S` (Standard), location `US` (United States).
  - `DATAFLOW_REGION`: The region where you want to deploy the Dataflow job, for example `europe-west1`. The `--region` flag overrides the default region set in the metadata server, your local client, or environment variables.
- Dataflow no longer supports pipelines using Python 2. For supported Python versions see the Apache Beam runtime support page.
- The source recommends a Python virtual environment (`venv`) and shows installing the latest Apache Beam SDK for Python with the `gcp` extra.
- `wordcount` reads `gs://dataflow-samples/shakespeare/kinglear.txt`, parses each line into words, and counts word frequency.
- To specify a user-managed worker service account, include the `--service_account_email` pipeline option. User-managed worker service accounts are recommended for production workloads. Without one, Dataflow uses the Compute Engine default service account.
- Permissive roles: the source grants `roles/dataflow.admin` and `roles/storage.objectAdmin` to the Compute Engine default service account for the quickstart; this gives that account broad control over Dataflow jobs and Cloud Storage objects in the project. Use a disposable project and revoke the roles afterwards.
- Irreversible: deleting the bucket removes the pipeline outputs. Try the quickstart in a disposable project first.
- The source also shows the Console "Guide me" walkthrough and Console steps for viewing jobs and deleting the bucket.
- Source: https://docs.cloud.google.com/dataflow/docs/guides/create-pipeline-python (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [deploying-a-pipeline.md](./deploying-a-pipeline.md)
- [setting-pipeline-options.md](./setting-pipeline-options.md)
- [beam-runtime-support.md](./beam-runtime-support.md)
