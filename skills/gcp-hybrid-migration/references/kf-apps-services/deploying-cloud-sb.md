---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/deploying-cloud-sb
---

# Deploying Kf Cloud Service Broker (Kf 2.11)

Deploy Kf Cloud Service Broker for Google Cloud and use it to provision or deprovision backing resources: create a Cloud SQL for MySQL database, a Google service account with Workload Identity, a Kubernetes Secret with the configuration, install the broker, and register it with `kf create-service-broker`.

## Signature / Usage

### Create environment variables

```bash
export PROJECT_ID=YOUR_PROJECT_ID
export CLUSTER_PROJECT_ID=YOUR_PROJECT_ID
export CLUSTER_NAME=kf-cluster
export INSTANCE_NAME=cloud-service-broker
export COMPUTE_REGION=us-central1
```

### Set up the database

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. `--project="${CLUSTER_PROJECT_ID}"` is added, as in the other commands on this page.

```bash
gcloud sql instances create "${INSTANCE_NAME}" --project="${CLUSTER_PROJECT_ID}" --cpu=2 --memory=7680MB --require-ssl --region="${COMPUTE_REGION}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. `--project="${CLUSTER_PROJECT_ID}"` is added, as in the other commands on this page.

```bash
gcloud sql databases create servicebroker -i "${INSTANCE_NAME}" --project="${CLUSTER_PROJECT_ID}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. `--project="${CLUSTER_PROJECT_ID}"` is added, as in the other commands on this page.

```bash
gcloud sql users create csbuser -i "${INSTANCE_NAME}" --project="${CLUSTER_PROJECT_ID}" --password=csbpassword
```

### Set up a Google Service Account

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud iam service-accounts create "csb-${CLUSTER_NAME}-sa" \
  --project="${CLUSTER_PROJECT_ID}" \
  --description="GSA for CSB at ${CLUSTER_NAME}" \
  --display-name="csb-${CLUSTER_NAME}"
```

Grant `roles/cloudsql.client` (required to connect the broker pod to Cloud SQL through the Cloud SQL Auth proxy):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud projects add-iam-policy-binding "${CLUSTER_PROJECT_ID}" \
  --member="serviceAccount:csb-${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com" \
  --role="roles/cloudsql.client"
```

Grant the roles to provision Cloud SQL for MySQL and Memorystore:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud projects add-iam-policy-binding "${CLUSTER_PROJECT_ID}" \
  --member="serviceAccount:csb-${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com" \
  --role="roles/compute.networkUser"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud projects add-iam-policy-binding "${CLUSTER_PROJECT_ID}" \
  --member="serviceAccount:csb-${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com" \
  --role="roles/cloudsql.admin"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud projects add-iam-policy-binding "${CLUSTER_PROJECT_ID}" \
  --member="serviceAccount:csb-${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com" \
  --role="roles/redis.admin"
```

### Set up Workload Identity

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud iam service-accounts add-iam-policy-binding "csb-${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com" \
  --project="${CLUSTER_PROJECT_ID}" \
  --role="roles/iam.workloadIdentityUser" \
  --member="serviceAccount:${CLUSTER_PROJECT_ID}.svc.id.goog[kf-csb/csb-user]"
```

### Create the configuration Secret

```bash
cat << EOF >> ./config.yml
gcp:
  credentials: ""
  project: ${CLUSTER_PROJECT_ID}
db:
  host: 127.0.0.1
  password: csbpassword
  user: csbuser
  tls: false
api:
  user: servicebroker
  password: password
EOF
```

```bash
kubectl create ns kf-csb
```

```bash
kubectl create secret generic csb-secret --from-file=config.yml -n kf-csb
```

### Install the broker

```bash
gcloud storage cp gs://kf-releases/csb/v1.1.0/kf-csb.yaml /tmp/kf-csb.yaml
```

```bash
sed -i "s|<GSA_NAME>|csb-${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com|g" /tmp/kf-csb.yaml
sed -i "s|<INSTANCE_CONNECTION_NAME>|${CLUSTER_PROJECT_ID}:${COMPUTE_REGION}:${INSTANCE_NAME}|g" /tmp/kf-csb.yaml
sed -i "s|<DB_PORT>|3306|g" /tmp/kf-csb.yaml
```

```bash
kubectl apply -f /tmp/kf-csb.yaml
```

```bash
kubectl get pods -n kf-csb
```

### Create the service broker and validate

The user and password must match the Kubernetes secret.

```bash
kf create-service-broker cloud-service-broker servicebroker password http://csb-controller.kf-csb/
```

```bash
kf marketplace
```

### Clean up

```bash
kf delete-service-broker cloud-service-broker
```

```bash
kubectl delete ns kf-csb
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud sql instances delete "${INSTANCE_NAME}" --project="${CLUSTER_PROJECT_ID}"
```

Adapted (not in the official docs): the `--member` value uses double quotes so that `${CLUSTER_NAME}` and `${CLUSTER_PROJECT_ID}` are expanded by the shell. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud projects remove-iam-policy-binding "${CLUSTER_PROJECT_ID}" \
--member="serviceAccount:csb-${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com" \
--role=roles/cloudsql.client
```

Adapted (not in the official docs): the `--member` value uses double quotes so that `${CLUSTER_NAME}` and `${CLUSTER_PROJECT_ID}` are expanded by the shell. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud projects remove-iam-policy-binding "${CLUSTER_PROJECT_ID}" \
--member="serviceAccount:csb-${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com" \
--role=roles/compute.networkUser
```

Adapted (not in the official docs): the `--member` value uses double quotes so that `${CLUSTER_NAME}` and `${CLUSTER_PROJECT_ID}` are expanded by the shell. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud projects remove-iam-policy-binding "${CLUSTER_PROJECT_ID}" \
--member="serviceAccount:csb-${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com" \
--role=roles/redis.admin
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud iam service-accounts delete "csb-${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com" \
  --project="${CLUSTER_PROJECT_ID}"
```

## Options / Props

### Roles granted to the service account

| Role | Purpose |
|---|---|
| `roles/cloudsql.client` | Connect the broker pod to Cloud SQL for MySQL through the Cloud SQL Auth proxy. |
| `roles/compute.networkUser`, `roles/cloudsql.admin`, `roles/redis.admin` | Provision Cloud SQL for MySQL and Memorystore instances. Grant the roles for any other managed services listed in `kf marketplace` that you want to provision. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Adapted from the official docs: the source creates the Cloud SQL instance, database and user (`gcloud sql instances create`, `gcloud sql databases create`, `gcloud sql users create`) without `--project`, while the service account, the IAM bindings, the instance connection name `${CLUSTER_PROJECT_ID}:${COMPUTE_REGION}:${INSTANCE_NAME}` in `kf-csb.yaml` and the cleanup `gcloud sql instances delete` all use `CLUSTER_PROJECT_ID`. Exporting `CLUSTER_PROJECT_ID` does not change the gcloud `core/project` property, so `--project="${CLUSTER_PROJECT_ID}"` is added to the three create commands.
- Credentials: the source creates the database user `csbuser` with the sample password `csbpassword` and uses `password: password` for the broker API in `config.yml`, which is stored in the Kubernetes Secret `csb-secret` in namespace `kf-csb`. It says to set a secure password for the default `root` user of Cloud SQL for MySQL and to replace the default user and password if desired. Document the database name and user, which are used in later steps.
- `roles/cloudsql.admin` and `roles/redis.admin` are admin roles granted at project level so the broker can provision instances; the source describes them as the roles required to provision Cloud SQL for MySQL and Memorystore.
- The Workload Identity member is `${CLUSTER_PROJECT_ID}.svc.id.goog[kf-csb/csb-user]`.
- Cleanup is destructive (deletes the broker, the `kf-csb` namespace, the Cloud SQL instance and the service account). Try the whole flow in a disposable project first.
- Source inconsistency: the setup grants `--role="roles/cloudsql.admin"` at project level, but the source's cleanup removes only `roles/cloudsql.client`, `roles/compute.networkUser` and `roles/redis.admin`, so the `roles/cloudsql.admin` binding is left in place. To remove it, run the same `gcloud projects remove-iam-policy-binding` command with `--role=roles/cloudsql.admin` before you delete the service account.
- Corrected from the official docs: the source writes `--member='serviceAccount:csb-${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com'` in the three `remove-iam-policy-binding` commands; single quotes stop the shell from expanding the variables.
- Omitted blocks: the Windows PowerShell variable block, the two "verify" commands (`gcloud projects get-iam-policy` with `CSB_SERVICE_ACCOUNT_NAME` and `gcloud iam service-accounts get-iam-policy`), and the sample `kf marketplace` output (it lists `csb-google-bigquery`, `csb-google-dataproc`, `csb-google-mysql`, `csb-google-postgres`, `csb-google-redis`, `csb-google-spanner`, `csb-google-stackdriver-trace`, `csb-google-storage-bucket`).
- The broker manifest is `kf-csb.yaml` v1.1.0 from `gs://kf-releases/csb/v1.1.0/kf-csb.yaml`; the `sed` commands replace its `<GSA_NAME>`, `<INSTANCE_CONNECTION_NAME>` and `<DB_PORT>` placeholders.
- Test the broker with the Spring Music guide (linked from the source).
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/deploying-cloud-sb (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [cloud-sb-overview.md](./cloud-sb-overview.md)
- [managed-services.md](./managed-services.md)
