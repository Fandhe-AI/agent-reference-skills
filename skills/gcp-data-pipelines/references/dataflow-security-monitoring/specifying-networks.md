---
source: https://docs.cloud.google.com/dataflow/docs/guides/specifying-networks
---

# Specify a network and subnetwork for Dataflow

How to run a Dataflow job in a specific VPC network or subnetwork, including Shared VPC. If you omit both parameters, Dataflow uses the auto mode VPC network named `default`. If unsure which parameter to use, specify only the subnetwork; the network is then implied.

## Signature / Usage

### Subnetwork URL forms

Complete URL (required for a subnetwork in a Shared VPC network):

```text
https://www.googleapis.com/compute/v1/projects/HOST_PROJECT_ID/regions/REGION_NAME/subnetworks/SUBNETWORK_NAME
```

Example with host project `my-cloud-project`, region `us-central1`, subnetwork `mysubnetwork`:

```text
https://www.googleapis.com/compute/v1/projects/my-cloud-project/regions/us-central1/subnetworks/mysubnetwork
```

Short form:

```text
regions/REGION_NAME/subnetworks/SUBNETWORK_NAME
```

### Run with a network specified (Java)

```bash
mvn compile exec:java \
    -Dexec.mainClass=INPUT_PATH \
    -Dexec.args="--project=HOST_PROJECT_ID \
        --stagingLocation=gs://STORAGE_BUCKET/staging/ \
        --output=gs://STORAGE_BUCKET/output \
        --region=REGION \
        --runner=DataflowRunner \
        --network=NETWORK_NAME"
```

### Run with a network specified (Python)

```bash
python -m INPUT_PATH \
    --project HOST_PROJECT_ID \
    --region=REGION \
    --runner DataflowRunner \
    --staging_location gs://STORAGE_BUCKET/staging \
    --temp_location gs://STORAGE_BUCKET/temp \
    --output gs://STORAGE_BUCKET/output \
    --network NETWORK_NAME
```

### Run with a network specified (gcloud)

```bash
gcloud dataflow jobs run JOB_NAME \
    --gcs-location=gs://STORAGE_BUCKET/templates/template_file \
    --region=REGION \
    --staging-location=gs://STORAGE_BUCKET/staging \
    --network=NETWORK_NAME \
    --parameters inputFile=INPUT_PATH,output=gs://STORAGE_BUCKET/output
```

### Run with a network specified (REST, template launch)

Add `network` or `subnetwork`, or both, to the `environment` object.

```text
POST https://dataflow.googleapis.com/v1b3/projects/[YOUR_PROJECT_ID]/templates:launch?gcsPath=gs://dataflow-templates/wordcount/template_file
```

```json
{
    "jobName": "JOB_NAME",
    "parameters": {
       "inputFile" : "INPUT_PATH",
       "output": "gs://STORAGE_BUCKET/output"
    },
    "environment": {
       "tempLocation": "gs://STORAGE_BUCKET/temp",
       "network": "NETWORK_NAME",
       "zone": "us-central1-f"
    }
}
```

### Run with a subnetwork specified (Python)

```bash
python -m INPUT_PATH \
    --project HOST_PROJECT_ID \
    --region=REGION \
    --runner DataflowRunner \
    --staging_location gs://STORAGE_BUCKET/staging \
    --temp_location gs://STORAGE_BUCKET/temp \
    --output gs://STORAGE_BUCKET/output \
    --subnetwork https://www.googleapis.com/compute/v1/projects/HOST_PROJECT_ID/regions/REGION/subnetworks/SUBNETWORK_NAME
```

### Run with a subnetwork specified (gcloud)

```bash
gcloud dataflow jobs run JOB_NAME \
    --gcs-location=gs://STORAGE_BUCKET/templates/template_file \
    --region=REGION \
    --staging-location=gs://STORAGE_BUCKET/staging \
    --subnetwork=https://www.googleapis.com/compute/v1/projects/HOST_PROJECT_ID/regions/REGION/subnetworks/SUBNETWORK_NAME \
    --parameters inputFile=INPUT_PATH,output=gs://STORAGE_BUCKET/output
```

### Run with a subnetwork specified (REST, template launch)

```text
POST https://dataflow.googleapis.com/v1b3/projects/[YOUR_PROJECT_ID]/templates:launch?gcsPath=gs://dataflow-templates/wordcount/template_file
```

```json
{
    "jobName": "JOB_NAME",
    "parameters": {
       "inputFile" : "INPUT_PATH",
       "output": "gs://STORAGE_BUCKET/output"
    },
    "environment": {
       "tempLocation": "gs://STORAGE_BUCKET/temp",
       "subnetwork": "https://www.googleapis.com/compute/v1/projects/HOST_PROJECT_ID/regions/REGION/subnetworks/SUBNETWORK_NAME",
       "zone": "us-central1-f"
    }
}
```

## Notes

- When to use which parameter:
  - Unsure which parameter to use: Only the subnetwork parameter
  - Both omitted: Auto mode VPC network named `default`; if the project has no `default` network you must specify a network or subnetwork
  - Auto mode VPC network in your project: Network parameter (name only, not the complete URL)
  - Shared VPC network via the network parameter: Only if the network is auto mode AND you are a Service Project Admin with project-level permissions to the whole host project (Compute Network User role on the whole host project)
  - Custom mode VPC network: Subnetwork parameter is required
  - Service Project Admin with subnet-level permissions to a Shared VPC subnetwork: Subnetwork parameter is required
  - Subnetwork in a Shared VPC network: Complete URL, with `HOST_PROJECT_ID` the project that hosts the VPC
  - All other cases: Subnetwork
- Placeholders:
  - `HOST_PROJECT_ID`: The host project ID
  - `REGION` / `REGION_NAME`: The Dataflow region of the job, such as `us-central1`
  - `SUBNETWORK_NAME`: The name of the Compute Engine subnetwork
  - `NETWORK_NAME`: The name of the Compute Engine network
  - `STORAGE_BUCKET`: The storage bucket
  - `INPUT_PATH`: The path to the source
  - `JOB_NAME`: The name of the Dataflow job (API only)
- Source: https://docs.cloud.google.com/dataflow/docs/guides/specifying-networks (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- The `default` network allows Dataflow jobs to run, but other services may use it too; make sure changes are compatible with all services, or create a separate network for Dataflow.
- The subnetwork must be in the same region as the zone where you run the Dataflow workers.
- The number of available IP addresses limits the number of Dataflow workers. Example: a subnet IPv4 range of 10.0.0.0/24 provides 252 usable IP addresses for worker VMs. Plan for horizontal autoscaling and validate with load testing.
- Shared VPC: the subnetwork must be shared with the Dataflow service account, which needs the Compute Network User role (`roles/compute.networkUser`) on the specified subnet (assigned in the host project). If the network is not shared, the job fails with `Error: Message: Required 'compute.subnetworks.get' permission`.
- To turn off external IP addresses, the source points to the "Configure internet access and firewall rules" page (https://docs.cloud.google.com/dataflow/docs/guides/routes-firewall; not retrieved).
- Suspected source errors left verbatim: the Java and Python examples set `-Dexec.mainClass=INPUT_PATH` and `python -m INPUT_PATH` where `INPUT_PATH` is described as "the path to your source".
- The source also shows Go command-line examples (a `wordcount` command with `--network` / `--subnetwork`), and a Console procedure for Shared VPC subnet permissions; they are omitted here.

## Related

- [security-and-permissions.md](./security-and-permissions.md)
- [access-control.md](./access-control.md)
