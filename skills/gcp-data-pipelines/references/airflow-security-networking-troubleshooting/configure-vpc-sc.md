---
source: https://docs.cloud.google.com/composer/docs/composer-3/configure-vpc-sc
---

# Configure VPC Service Controls for Managed Airflow

Managed Airflow (Gen 3) environments can be deployed inside a VPC Service Controls perimeter to reduce data exfiltration risk. Only Private IP environments with public PyPI installation disabled can be placed in a perimeter. Gen 3 routes Google API traffic through `restricted.googleapis.com`.

## Signature / Usage

### Create an environment in a perimeter

Adapted (not in the official docs): adds `--image-version` and `--service-account` with the values of the filled-in examples on the Gen 3 environment creation page, because the source's command sets neither (see Notes).

```bash
gcloud composer environments create example-environment \
  --location us-central1 \
  --image-version composer-3-airflow-3.3.1-build.16 \
  --service-account "example-account@example-project.iam.gserviceaccount.com" \
  --enable-private-environment \
  --web-server-allow-all \
  --enable-private-builds-only
```

### Add an existing Managed Airflow (Gen 3) environment to the perimeter

Make sure the perimeter is already created or configured as in the previous section, enable Private IP with `--enable-private-environment`, disallow the installation of packages from public internet repositories with `--enable-private-builds-only` and, if required, configure access to the Airflow web server (only from specific IP ranges for better protection).

Adapted (not in the official docs): the source's single `update` command is split into two commands, one per flag, because gcloud 593.0.0 accepts exactly one update type per `gcloud composer environments update` and rejects the two flags together.

```bash
gcloud composer environments update example-environment \
  --location us-central1 \
  --enable-private-environment
gcloud composer environments update example-environment \
  --location us-central1 \
  --enable-private-builds-only
```

## Options / Props

### Services to protect in the perimeter

| Service | API |
|---------|-----|
| Cloud Composer API | `composer.googleapis.com` |
| Artifact Registry API | `artifactregistry.googleapis.com` |
| Compute Engine API | `compute.googleapis.com` |
| Kubernetes Engine API | `container.googleapis.com` |
| Container File System API | `containerfilesystem.googleapis.com` |
| Cloud DNS API | `dns.googleapis.com` |
| Backup for GKE API | `gkebackup.googleapis.com` |
| Service Account Credentials API | `iamcredentials.googleapis.com` |
| Cloud Logging API | `logging.googleapis.com` |
| Cloud Monitoring API | `monitoring.googleapis.com` |
| Cloud Pub/Sub API | `pubsub.googleapis.com` |
| Cloud SQL Admin API | `sqladmin.googleapis.com` |
| Cloud Storage API | `storage.googleapis.com` |

For all other services used by DAGs: add the service to restricted services and to VPC accessible services (for example `aiplatform.googleapis.com` for a Vertex AI operator).

### Environment creation flags used in a perimeter

| Flag | Purpose |
|------|---------|
| `--enable-private-environment` | Enable Private IP |
| `--web-server-allow-all`, `--web-server-allow-ip`, `--web-server-deny-all` | Web server access parameters |
| `--enable-private-builds-only` | Disallow installation of packages from public internet repositories |

### Projects that must be in the same perimeter

| Project | Description |
|---------|-------------|
| Service project | Contains the Managed Airflow environment |
| Host project | Contains the Shared VPC network |
| Key project | Hosts the Cloud Key Management Service keys |

### Service accounts visible in VPC SC logs

| Service account | Role |
|-----------------|------|
| `cloud-airflow-prod@system.gserviceaccount.com` | Manages tenant project components of environments |
| `service-PROJECT_ID@cloudcomposer-accounts.iam.gserviceaccount.com` | Composer Service Agent Service Account; manages environment components in service and host projects |

## Notes

- Source: https://docs.cloud.google.com/composer/docs/composer-3/configure-vpc-sc (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Managed Airflow is the new name of Cloud Composer; this is the Managed Airflow (Gen 3) page. Gen 2 and Legacy Gen 1 have separate pages.
- Enable Access Context Manager API and Cloud Composer API for the project before creating the perimeter. If the perimeter restricts access with VPC accessible services, the allowed list must include all services used by Managed Airflow.
- The creation example uses `--web-server-allow-all`, which allows web server access from all IP addresses. The source says to only allow specific IP ranges to improve protection.
- By default Airflow UI and API access is allowed only from inside the perimeter; use access levels or ingress and egress rules for outside access. By default the environment cannot reach resources outside the perimeter, even if the API is in the VPC accessible services (for example a Cloud KMS key in perimeter A and an environment in perimeter B); use a perimeter bridge, egress and ingress rules, or move the resources into one perimeter.
- Perimeter misalignment among the service, host and key projects can block critical database management operations and cause environment creation or update failures.
- Private IP: all internal traffic is routed to your VPC network except traffic to Google APIs, services and domains available to Private IP environments through Private Google Access. Depending on the VPC network configuration, the environment can reach the internet through the VPC network.
- Gen 3 blocks calls to Google APIs, services and domains that are not in the required API list; services that do not support VPC Service Controls and are not available through `restricted.googleapis.com` cannot be accessed. Gen 2 allows configuring such access, but the source strongly recommends avoiding it in any VPC SC protected environment.
- Third-party identities (workforce identity federation) are not supported in ingress and egress rules for Airflow UI operations; `ANY_IDENTITY` allows all identities, including third-party ones.
- Existing environments can only be added to a perimeter if they use Private IP and public PyPI installation is disabled.
- PyPI packages: by default only private repositories reachable from the VPC's internal IP space are supported; public PyPI is not accessible in a perimeter. Recommended: a private PyPI repository with vetted packages. Public repositories via an Artifact Registry remote repository (with access to upstream sources) can be an exfiltration vector; understand the risks first.
- Corrected from the official docs: the source's create command is `gcloud composer environments create example-environment --location us-central1 --enable-private-environment --web-server-allow-all --enable-private-builds-only`, without `--image-version` and `--service-account`. The Managed Airflow (Gen 3) environment creation page says "You must specify an image version for Managed Airflow (Gen 3). By default, Cloud Composer API uses the default image for Managed Airflow (Gen 2)." and "You can't change the service account of your environment later." (https://docs.cloud.google.com/composer/docs/composer-3/create-environments, retrieved 2026-12-24). The command here adds `--image-version composer-3-airflow-3.3.1-build.16` and `--service-account "example-account@example-project.iam.gserviceaccount.com"`, the values of that page's filled-in examples.
- Corrected from the official docs: the source example is one command, `gcloud composer environments update example-environment --location us-central1 --enable-private-environment --enable-private-builds-only`. The gcloud 593.0.0 help for `gcloud composer environments update` lists the flags under "The update type. Exactly one of these must be specified:", with `--enable-private-environment` as one choice and `--enable-private-builds-only` in a separate "Or at most one of these can be specified:" group, and the parser rejects the combined command. The two steps of the source (enable Private IP, then disallow public package installation) are run as two commands.
- Environment creation and update change networking and builds; try them in a disposable project first.
- Isolated source builds: starting from `composer-3-airflow-3.3.1-build.8`, `composer-3-airflow-3.2.2-build.12` and `composer-3-airflow-2.11.1-build.25`, `pip` builds `.tar.gz` source packages in an isolated environment. If a private repository is the only package index, see [install-python-dependencies.md](../airflow-dags/install-python-dependencies.md).
- Source: https://docs.cloud.google.com/composer/docs/composer-3/configure-vpc-sc (retrieved 2026-12-24): isolated source builds.
- Source: https://docs.cloud.google.com/composer/docs/composer-3/create-environments (retrieved 2026-12-24): image version of the create command.

## Related

- [composer-security-overview.md](./composer-security-overview.md)
- [access-control.md](./access-control.md)
