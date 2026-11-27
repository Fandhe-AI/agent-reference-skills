---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/iam/principals
---

# Managed Service for Apache Spark principals and roles

The three principals (identities) that access and use the service, and the roles each needs for cross-project work: the user identity (Dataproc API user), the control plane identity (Service Agent) and the data plane identity (VM service account).

## Signature / Usage

Granting the data plane identity (VM service account) its Worker role:

```bash
gcloud projects add-iam-policy-binding CLUSTER_PROJECT_ID \
    --member=serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com \
    --role="roles/dataproc.worker"
```

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/iam/principals (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/service-accounts (the principals page has no code of its own).
- Formerly Dataproc on Compute Engine (renamed Managed Service for Apache Spark, https://docs.cloud.google.com/managed-spark/docs/release-notes, retrieved 2026-11-28). The gcloud group stays `dataproc`, roles stay `roles/dataproc.*`.
- Dataproc API user (user identity), for example `username@example.com`: the user that calls the service to create clusters, submit jobs, and make other requests. Usually an individual, but it can also be a service account if the service is invoked through an API client or from another Google Cloud service such as Compute Engine, Cloud Run functions, or Managed Service for Apache Airflow. Related roles: Dataproc roles, Project roles.
- Managed Service for Apache Spark Service Agent (control plane identity), for example `service-project-number@dataproc-accounts.iam.gserviceaccount.com`: performs system operations in the project where the cluster is created, including creation of Compute Engine resources (VM instances, instance groups, and instance templates); `get` and `list` operations to confirm the configuration of images, firewalls, initialization actions, and Cloud Storage buckets; auto-creation of the staging and temp buckets if the user does not specify them; writing cluster configuration metadata to the staging bucket; and accessing VPC networks in a host project. Related role: Dataproc Service Agent (`roles/dataproc.serviceAgent`).
- VM service account (data plane identity), for example `project-number-compute@developer.gserviceaccount.com`: your application code runs as this account on cluster VMs, and user jobs are granted its roles. It communicates with the control plane, reads and writes the staging and temp buckets, and reads and writes Cloud Storage, BigQuery, Cloud Logging, and other Google Cloud resources as your jobs need. Related roles: Dataproc Worker (`roles/dataproc.worker`), Cloud Storage roles, BigQuery roles.
- Dataproc API-submitted jobs run as `root` on Linux.
- Clusters inherit project-wide Compute Engine SSH metadata unless explicitly blocked with `--metadata=block-project-ssh-keys=true` at cluster creation.
- HDFS user directories are created for each project-level SSH user at cluster deployment time; a new (post-deployment) SSH user is not given an HDFS directory on existing clusters.
- For interactive workloads, users can opt to use their user identity to access Cloud Storage objects in buckets owned by the same project that contains the cluster (Personal Cluster Authentication).
- Cross-project work needs these roles set up explicitly; within the project the service sets up the necessary roles and permissions.

## Related

- [iam.md](./iam.md)
- [iam-serverless.md](./iam-serverless.md)
- [service-accounts.md](./service-accounts.md)
- [personal-auth.md](./personal-auth.md)
