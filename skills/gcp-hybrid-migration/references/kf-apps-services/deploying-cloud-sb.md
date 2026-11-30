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

Type the database user's password at the `read -rs` prompt (no echo, not saved in the shell history); the later steps use the same `DB_PASSWORD` variable. `gcloud sql users create` has no prompt option (in gcloud 593.0.0 only `gcloud sql users set-password` has `--prompt-for-password`), so the password is still an argument of `gcloud`, and other local users can read it in the process list while the command runs.

Run this line on its own and type the value at the prompt; run the next block after the prompt returns (a multi-line paste would feed the next line to `read`):

Adapted (not in the official docs): this line is not in the source; it reads the database user's password into `DB_PASSWORD`, which the next block uses.

```bash
read -rs DB_PASSWORD
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. `--project="${CLUSTER_PROJECT_ID}"` is added, as in the other commands on this page. The sample password `csbpassword` is replaced by the variable `DB_PASSWORD`, read with `read -rs` in the block above.

```bash
gcloud sql users create csbuser -i "${INSTANCE_NAME}" --project="${CLUSTER_PROJECT_ID}" --password="${DB_PASSWORD}"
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

Type a password for the broker API at the `read -rs` prompt; the heredoc writes the `DB_PASSWORD` and `BROKER_PASSWORD` variables into the file. The values are written unquoted, as in the source, so choose passwords that YAML reads as plain strings (no `: ` or ` #`, and no leading `*`, `&`, `!`, `"` or `'`).

Run this line on its own and type the value at the prompt; run the next block after the prompt returns (a multi-line paste would feed the next line to `read`):

Adapted (not in the official docs): this line is not in the source; it reads a password for the broker API into `BROKER_PASSWORD`, which the heredoc in the next block uses.

```bash
read -rs BROKER_PASSWORD
```

Adapted (not in the official docs): the file is written with `>` instead of appended to with `>>`, and the sample passwords `csbpassword` and `password` are replaced by the variables `DB_PASSWORD` and `BROKER_PASSWORD`, read with `read -rs` in the blocks above.

```bash
cat << EOF > ./config.yml
gcp:
  credentials: ""
  project: ${CLUSTER_PROJECT_ID}
db:
  host: 127.0.0.1
  password: ${DB_PASSWORD}
  user: csbuser
  tls: false
api:
  user: servicebroker
  password: ${BROKER_PASSWORD}
EOF
```

```bash
kubectl create ns kf-csb
```

Create the Secret, then remove the local file that holds the passwords:

Adapted (not in the official docs): `rm ./config.yml` is added after the Secret is created.

```bash
kubectl create secret generic csb-secret --from-file=config.yml -n kf-csb
rm ./config.yml
```

### Install the broker

```bash
gcloud storage cp gs://kf-releases/csb/v1.1.0/kf-csb.yaml /tmp/kf-csb.yaml
```

Adapted (not in the official docs): the three `sed -i` edits are made in one `sed` run that writes `/tmp/kf-csb-configured.yaml`, because `sed -i` without a suffix does not work with the BSD `sed` of macOS.

```bash
sed -e "s|<GSA_NAME>|csb-${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com|g" \
    -e "s|<INSTANCE_CONNECTION_NAME>|${CLUSTER_PROJECT_ID}:${COMPUTE_REGION}:${INSTANCE_NAME}|g" \
    -e "s|<DB_PORT>|3306|g" \
    /tmp/kf-csb.yaml > /tmp/kf-csb-configured.yaml
```

Adapted (not in the official docs): the configured file `/tmp/kf-csb-configured.yaml` is applied instead of `/tmp/kf-csb.yaml`.

```bash
kubectl apply -f /tmp/kf-csb-configured.yaml
```

```bash
kubectl get pods -n kf-csb
```

### Create the service broker and validate

The user and password must match the Kubernetes secret. The password is an argument of `kf create-service-broker`, so other local users can read it in the process list while the command runs; no other input for it is confirmed.

Adapted (not in the official docs): the sample password `password` is replaced by the variable `BROKER_PASSWORD` read in the configuration step.

```bash
kf create-service-broker cloud-service-broker servicebroker "${BROKER_PASSWORD}" http://csb-controller.kf-csb/
```

The broker URL is an in-cluster `http://` address, so the broker user and password are sent without TLS. For an `https` broker URL with a self-signed certificate, the Kf controller needs the CA certificate ([customizing-features.md](./customizing-features.md)).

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

Adapted (not in the official docs): this removal of the project-level `roles/cloudsql.admin` binding is not in the source's cleanup (see Notes).

```bash
gcloud projects remove-iam-policy-binding "${CLUSTER_PROJECT_ID}" \
--member="serviceAccount:csb-${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com" \
--role=roles/cloudsql.admin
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
- Adapted from the official docs: the source creates the database user `csbuser` with the sample password `csbpassword`, uses `password: password` for the broker API in `config.yml` and in `kf create-service-broker cloud-service-broker servicebroker password ...`, and writes `config.yml` with `cat << EOF >> ./config.yml`, which appends a second copy of the keys when the step is run again. The example reads the passwords with `read -rs` into the variables `DB_PASSWORD` and `BROKER_PASSWORD` (so they are not typed into a command line or the heredoc and are not saved in the shell history), overwrites the file with `>`, and removes it after `kubectl create secret`; the passwords then live only in the Kubernetes Secret `csb-secret` in namespace `kf-csb`. The source says to set a secure password for the default `root` user of Cloud SQL for MySQL and to replace the default user and password if desired. Document the database name and user, which are used in later steps. `--password="${DB_PASSWORD}"` and the `kf create-service-broker` password are still passed on the command line, as the source does: the gcloud 593.0.0 help for `gcloud sql users create` lists only `--password=PASSWORD`, while `gcloud sql users set-password` also has `--prompt-for-password` ("Prompt for the Cloud SQL user's password with character echo disabled.").
- `roles/cloudsql.admin` and `roles/redis.admin` are admin roles granted at project level so the broker can provision instances; the source describes them as the roles required to provision Cloud SQL for MySQL and Memorystore.
- The Workload Identity member is `${CLUSTER_PROJECT_ID}.svc.id.goog[kf-csb/csb-user]`.
- Cleanup is destructive (deletes the broker, the `kf-csb` namespace, the Cloud SQL instance and the service account). Try the whole flow in a disposable project first.
- Adapted from the official docs: the setup grants `--role="roles/cloudsql.admin"` at project level, but the source's cleanup removes only `roles/cloudsql.client`, `roles/compute.networkUser` and `roles/redis.admin`, which leaves the `roles/cloudsql.admin` binding in place; the example adds its removal before the service account is deleted.
- Corrected from the official docs: the source writes `--member='serviceAccount:csb-${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com'` in the three `remove-iam-policy-binding` commands; single quotes stop the shell from expanding the variables.
- Omitted blocks: the Windows PowerShell variable block, the two "verify" commands (`gcloud projects get-iam-policy` with `CSB_SERVICE_ACCOUNT_NAME` and `gcloud iam service-accounts get-iam-policy`), and the sample `kf marketplace` output (it lists `csb-google-bigquery`, `csb-google-dataproc`, `csb-google-mysql`, `csb-google-postgres`, `csb-google-redis`, `csb-google-spanner`, `csb-google-stackdriver-trace`, `csb-google-storage-bucket`).
- The broker manifest is `kf-csb.yaml` v1.1.0 from `gs://kf-releases/csb/v1.1.0/kf-csb.yaml`; the `sed` command replaces its `<GSA_NAME>`, `<INSTANCE_CONNECTION_NAME>` and `<DB_PORT>` placeholders.
- Adapted from the official docs: the source edits the manifest in place with three `sed -i "s|...|...|g" /tmp/kf-csb.yaml` commands and applies `/tmp/kf-csb.yaml`. GNU `sed` accepts `-i` without a suffix, but the BSD `sed` of macOS takes the next argument as the backup suffix; the example runs one `sed -e ... -e ... -e ...` that writes `/tmp/kf-csb-configured.yaml` and applies that file.
- The broker is registered with the in-cluster URL `http://csb-controller.kf-csb/` as the source writes it; the source does not say whether that traffic is encrypted. The Kf CA certificate setting for `https` broker URLs is on [customizing-features.md](./customizing-features.md).
- Test the broker with the [Spring Music guide](https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/spring-music).
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/deploying-cloud-sb (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [cloud-sb-overview.md](./cloud-sb-overview.md)
- [managed-services.md](./managed-services.md)
