---
source: https://docs.cloud.google.com/dataflow/docs/concepts/security-and-permissions
---

# Dataflow security and permissions

Dataflow pipelines run locally as your gcloud account, or on Google Cloud with two service accounts: the Dataflow service account (service agent) and the worker service account. This page covers roles for the launcher and the workers, access to Cloud Storage / BigQuery / Pub/Sub / Firestore / Artifact Registry, security best practices (network, IAM, encryption, supply chain) and how Dataflow handles end-user and operational data.

## Signature / Usage

### Review the Dataflow service agent role

```bash
gcloud iam roles describe roles/dataflow.serviceAgent
```

Dataflow service account email (created on first use of the `Dataflow Job` resource):

```text
service-PROJECT_NUMBER@dataflow-service-producer-prod.iam.gserviceaccount.com
```

Default worker service account (Compute Engine default service account):

```text
PROJECT_NUMBER-compute@developer.gserviceaccount.com
```

### Read the worker service account of a job (gcloud)

```bash
gcloud dataflow jobs describe JOB_ID \
    --region=REGION \
    --project=PROJECT_ID \
    --full \
    --format="value(environment.serviceAccountEmail)"
```

### Read the worker service account of a job (REST)

```bash
curl -X GET \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    "https://dataflow.googleapis.com/v1b3/projects/PROJECT_ID/locations/REGION/jobs/JOB_ID?view=JOB_VIEW_DESCRIPTION"
```

```json
{
  "id": "JOB_ID",
  "projectId": "PROJECT_ID",
  "name": "JOB_NAME",
  "environment": {
    "serviceAccountEmail": "SERVICE_ACCOUNT_EMAIL"
  }
}
```

### Read the worker service account of a job (Java client library)

```java
import com.google.dataflow.v1beta3.GetJobRequest;
import com.google.dataflow.v1beta3.Job;
import com.google.dataflow.v1beta3.JobView;
import com.google.dataflow.v1beta3.JobsV1Beta3Client;

try (JobsV1Beta3Client jobsClient = JobsV1Beta3Client.create()) {
  GetJobRequest request =
      GetJobRequest.newBuilder()
          .setProjectId("PROJECT_ID")
          .setLocation("REGION")
          .setJobId("JOB_ID")
          .setView(JobView.JOB_VIEW_DESCRIPTION)
          .build();
  Job job = jobsClient.getJob(request);
  System.out.println(job.getEnvironment().getServiceAccountEmail());
}
```

### Read the worker service account of a job (Python and Go client libraries)

```python
from google.cloud import dataflow_v1beta3

client = dataflow_v1beta3.JobsV1Beta3Client()
request = dataflow_v1beta3.GetJobRequest(
    project_id="PROJECT_ID",
    location="REGION",
    job_id="JOB_ID",
    view=dataflow_v1beta3.JobView.JOB_VIEW_DESCRIPTION,
)
job = client.get_job(request=request)
print(job.environment.service_account_email)
```

```go
import (
        "context"

        dataflow "cloud.google.com/go/dataflow/apiv1beta3"
        dataflowpb "cloud.google.com/go/dataflow/apiv1beta3/dataflowpb"
)

ctx := context.Background()
client, err := dataflow.NewJobsV1Beta3Client(ctx)
if err != nil {
        // Handle error.
}
defer client.Close()

req := &dataflowpb.GetJobRequest{
        ProjectId: "PROJECT_ID",
        Location:  "REGION",
        JobId:     "JOB_ID",
        View:      dataflowpb.JobView_JOB_VIEW_DESCRIPTION,
}
job, err := client.GetJob(ctx, req)
if err != nil {
        // Handle error.
}
serviceAccountEmail := job.GetEnvironment().GetServiceAccountEmail()
_ = serviceAccountEmail
```

### Add roles

Adapted (not in the official docs): added the missing closing quote after `EMAIL_ADDRESS` so the shell parses the command.

```bash
gcloud projects add-iam-policy-binding PROJECT_ID --member="user:EMAIL_ADDRESS" --role=roles/iam.serviceAccountUser
```

```bash
gcloud projects add-iam-policy-binding PROJECT_ID --member="serviceAccount:PROJECT_NUMBER-compute@developer.gserviceaccount.com" --role=SERVICE_ACCOUNT_ROLE
```

### Grant a worker service account access to a Cloud Storage bucket

```bash
gcloud storage buckets add-iam-policy-binding gs://BUCKET_NAME --member="serviceAccount:PROJECT_NUMBER-compute@developer.gserviceaccount.com" --role=SERVICE_ACCOUNT_ROLE
```

Adapted (not in the official docs): removed the space after `--project=`.

```bash
gcloud storage buckets list --project=PROJECT_ID
```

### Principal access boundary: allow Google-provided templates

```text
//cloudresourcemanager.googleapis.com/projects/dataflow-templates
```

## Options / Props

### Security quick checklist

| Goal | Security parameter or tool | Purpose |
|---|---|---|
| Key ownership | `--dataflowKmsKey` | Encrypts pipeline state and worker disks using Cloud KMS. |
| Least privilege access | `--serviceAccount` | Executes workers under a restricted identity. |
| No internet exposure | `--usePublicIps=false` | Prevents workers from being assigned public IPs. |
| Prevent exfiltration | VPC Service Controls (VPC-SC) | Restricts data movement outside your trust boundary. |
| Secure API access | Private Google Access | Lets workers reach Cloud Storage and BigQuery privately. |
| Secure credentials | Secret Manager | Dynamically pulls passwords and keys at runtime. |
| Secure Cloud Storage buckets | Least privilege permissions | Restrict permissions on Cloud Storage buckets used by Dataflow. |

## Notes

- Specify a user-managed worker service account:
  - Java: `--serviceAccount=SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com`
  - Java, Flex Template: `--service-account-email=SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com`
  - Python: `--service_account_email=SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com`
  - Go: `--service_account_email=SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com`
- Service accounts:
  - Dataflow service account (service agent) — Used for: Job creation request (project quota check, creating workers) and managing the job during execution; Notes: Holds the Dataflow Service Agent role; used exclusively by Dataflow
  - Worker service account — Used for: Identity of all worker VMs; access to input / output resources such as Cloud Storage buckets and Pub/Sub topics; Notes: Defaults to the Compute Engine default service account; a user-managed service account is recommended
- Roles and permissions for the launch and the workers:
  - Account that launches the pipeline — Role / permission: `iam.serviceAccounts.actAs` (in `roles/iam.serviceAccountUser`); Why: Impersonate the service account
  - User account — Role / permission: `roles/dataflow.developer` (project owners and editors already have its permissions); Why: Depending on other project permissions
  - Worker service account — Role / permission: `roles/dataflow.worker`; Why: Run a job
  - Worker service account — Role / permission: `roles/dataflow.admin`; Why: Create or examine a job
  - Worker service account — Role / permission: At least `roles/bigquery.dataEditor` on the table; Why: Job writes to BigQuery
  - Worker service account — Role / permission: At least `roles/bigquery.dataViewer` on the table; Why: Job reads from BigQuery
  - Worker service account — Role / permission: `roles/artifactregistry.writer` (the source writes `role/artifactregistry.writer`); Why: Upload artifacts for custom containers
  - Worker service account — Role / permission: `roles/pubsub.subscriber` (required); Why: Consume data from Pub/Sub
  - Worker service account — Role / permission: `roles/pubsub.editor` (required); Why: Create a Pub/Sub subscription
  - Worker service account — Role / permission: `roles/pubsub.viewer` (recommended); Why: Query topic and subscription configuration
  - Worker service account — Role / permission: editor of the owning project, or a role such as `roles/datastore.viewer`; Why: Firestore (Native or Datastore mode); also enable the Firestore API in both projects
  - Dataflow service account and Compute Engine Service Agent (`service-PROJECT_NUMBER@compute-system.iam.gserviceaccount.com`) in the worker service account's project — Role / permission: `iam.serviceAccountTokenCreator`, `iam.serviceAccountUser`; Why: User-managed worker service account; in a different project from the job (job in project A, service account in project B) grant them in project B
- Cross-project worker service account:
  - `iam.disableCrossProjectServiceAccountUsage`: Must not be enforced for the project that owns the user-managed service account when the account and the job are in different projects
  - `iam.automaticIamGrantsForDefaultServiceAccounts`: Source recommends enforcing it; enforced by default for organizations created after May 3, 2024
- Job view for the worker service account:
  - `JOB_VIEW_DESCRIPTION`: Returned
  - `JOB_VIEW_ALL`: Returned
  - `JOB_VIEW_SUMMARY` (including `projects.locations.jobs.list` and default summary queries): Omitted
- Cloud Storage temporary data locations:
  - `--stagingLocation`, `--tempLocation`: Java
  - `--staging_location`, `--temp_location`: Python, Go
- Source: https://docs.cloud.google.com/dataflow/docs/concepts/security-and-permissions (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: `--member="user:EMAIL_ADDRESS --role=roles/iam.serviceAccountUser` (unclosed quote) became `--member="user:EMAIL_ADDRESS" --role=roles/iam.serviceAccountUser`; `--project= PROJECT_ID` became `--project=PROJECT_ID`.
- Permissive default: workers use the Compute Engine default service account, which depending on organization policy may be granted the Editor role automatically. The source strongly recommends enforcing `iam.automaticIamGrantsForDefaultServiceAccounts` and replacing Editor with less permissive roles (check the effect with Policy Simulator first). The Add roles example binds roles to the Compute Engine default service account only as an example; a user-managed service account is recommended.
- Permissive role: the source says that for the worker service account to create or examine a job it must have `roles/dataflow.admin`. Dataflow Admin includes job create / cancel / update, snapshot, Cloud Storage object create and Cloud KMS key handle permissions (see access-control.md); grant it to a worker service account only when the workers must create or examine jobs.
- Permissive role: for Firestore in another project the source offers adding the worker service account as editor of the project that owns the database, which grants broad write access across that project; the source's alternative is a more restrictive Datastore role such as `roles/datastore.viewer`.
- Do not grant the Dataflow Service Agent role (`roles/dataflow.serviceAgent`) to any principal except service agents. If the Dataflow service account loses its project permissions, Dataflow cannot launch VMs or perform other management tasks. Removing it from the IAM policy leaves the account in place.
- Service account permissions are project-specific; Dataflow jobs cannot be migrated between projects (recreate the job in the new project).
- Best practices from the source: prefer a user-managed worker service account; grant the minimum role (custom roles allowed) at the lowest resource level (for example the BigQuery table, not the project); create a bucket owned by your project as the staging bucket.
- Security best practices: restrict network access (`--usePublicIps=false`, Private Google Access on the VPC subnet, Shared VPC and VPC Service Controls, dedicated subnets with strict firewall rules and SSH explicitly disabled); separate the launching identity (`roles/dataflow.admin` and `roles/iam.serviceAccountUser` or `iam.serviceAccounts.actAs`) from workers (`roles/dataflow.worker` only); use CMEK via `--dataflowKmsKey` (encrypts worker persistent disks, batch Shuffle state, Streaming Engine state); never hardcode passwords or API keys in Beam code or pipeline options (read them from Secret Manager during `Setup` or `StartBundle`); route failed elements to an encrypted dead-letter Cloud Storage bucket or Pub/Sub topic rather than logging raw elements; scan custom images (`--sdkContainerImage`) in Artifact Registry; update long-running streaming pipelines to the latest Beam SDK.
- VM and image security: Dataflow uses Container-Optimized OS (CIS Level 1 compliant; overall compliance is a shared responsibility). New batch jobs use the latest Dataflow image. For streaming, security bulletins notify you of urgent patches and the source recommends restarting with the `--update` option. Dataflow does not let you run custom SDK container images or Flex Template container images as a non-root user. Worker VMs are not shared across pipelines.
- Local pipelines run as the account configured with the gcloud CLI (`gcloud config list` shows it).
- Assured Workloads (for example EU Regions and Support with Sovereignty Controls): all Cloud Storage, BigQuery, Pub/Sub, I/O connector and other resources the pipeline accesses must be in the organization's Assured Workloads project or folder.
- Cloud Storage: grant at least read and write on the bucket and its contents. Prefer IAM over ACLs; ACL / IAM inconsistency can make a bucket inaccessible after migrating from fine-grained to uniform bucket-level access.
- BigQuery: the account that runs the job and the worker service account both need access to the datasets; `bigquery.datasets.get` is required, and `roles/bigquery.jobUser` is the exception among BigQuery roles that include it.
- Pub/Sub: without `roles/pubsub.viewer` Dataflow cannot query the ack deadline and issues more `modifyAckDeadline` requests than necessary; with VPC Service Controls, IP-address-based ingress rules do not let Dataflow query configurations, so an ingress rule based on the worker service account is required.
- Trusted image policy: a templated job needs access to the `dataflow-service-producer-prod` project, which contains the template images.
- Principal access boundary (PAB) policies can block Google-provided templates. Options: allow the `dataflow-templates` project (project number `473832897378`) in the policy, exempt specific principals with conditions, or build and stage the open source template in your own project.
- Data locality: always specify a region; the default is `us-central1`. Core processing happens only in that region; sources and sinks may be in other regions. With Shuffle or Streaming Engine do not set the zone options; Dataflow auto-selects the zone, and data stays in the specified region.
- Temporary data is encrypted at rest and does not persist after evaluation. By default worker VMs and their persistent disks are deleted when a job ends (success or failure). Cloud Logging is a global service. Telemetry and metrics are encrypted at rest and governed by project read permissions.
- Recommended practice: use the security mechanisms of the underlying sources and sinks; do not mix trust levels in one project.
- The source also shows Console steps and the Go option form.
- The source links client library `GetJob` samples in more languages (https://docs.cloud.google.com/dataflow/docs/samples/dataflow-v1beta3-generated-JobsV1Beta3-GetJob-sync); that page was not retrieved.

## Related

- [access-control.md](./access-control.md)
- [customer-managed-encryption-keys.md](./customer-managed-encryption-keys.md)
- [specifying-networks.md](./specifying-networks.md)
