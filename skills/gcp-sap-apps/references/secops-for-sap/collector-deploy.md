---
source: https://docs.cloud.google.com/sap/docs/secops/ingest-sap-rise-logs
---

# Deploy and update the SAP Application Telemetry Collector

Run the Application Telemetry Collector (a containerized Java application that connects to SAP application servers over RFC) as a Docker container on an always-on host. The procedure is the same for SAP RISE and self-managed systems.

## Signature / Usage

### Prepare the collector host

- Host options: Compute Engine instances, on-premises servers, or container orchestration such as GKE. Standard Linux such as Debian 11 or 12 with Docker Engine 20.10 or later.
- Network: connectivity to the SAP system (for RISE, for example VPC peering or Cloud Interconnect, with egress open to SAP Gateway ports `32INSTANCE_NUMBER` or `33INSTANCE_NUMBER`; for self-managed, internal network access to the Bindplane server plus outbound access to the SAP server and Cloud Storage).
- Continuity: keep the host always on to avoid log gaps; do not use serverless platforms like Cloud Run.
- Identity within Google Cloud: attach the collector service account to the host; in the console set Access Scopes to Allow full access to all Cloud APIs.
- Identity outside Google Cloud: service account keys (https://docs.cloud.google.com/iam/docs/keys-create-delete) or Workload Identity Federation (https://docs.cloud.google.com/iam/docs/workload-identity-federation).

### Update the collector

Skip this when deploying for the first time. Pull the latest General Availability (GA) image from Artifact Registry for your region:

```bash
docker pull IMAGE_PATH
```

Stop the running collector gracefully:

Adapted (not in the official docs): `docker rm sap-telemetry-collector` is added after `docker stop`; a stopped container keeps its name, so the following `docker run --name sap-telemetry-collector` would fail with a name conflict.

```bash
docker stop sap-telemetry-collector
docker rm sap-telemetry-collector
```

Restart it with the exact same `docker run` command, environment variables and volume mounts as the initial setup. The block below is the external-host form (the source's update step shows only this form). If the collector runs on a Google Cloud host with an attached service account, restart it with the Google Cloud command from "Run the collector container" below (no `-v` mount and no `GOOGLE_APPLICATION_CREDENTIALS`):

```bash
docker run -d \
    --name sap-telemetry-collector \
    --restart always \
    --network host \
    -v /etc/sap-collector:/tmp/keys:ro \
    -e GOOGLE_APPLICATION_CREDENTIALS=/tmp/keys/creds.json \
    -e COLLECTOR_GCS_BUCKET=gs://BUCKET_NAME \
    -e LOCK_LEASE_TIMEOUT_MINUTES=LEASE_TIMEOUT \
    -e LOCK_HEARTBEAT_INTERVAL_MINUTES=HEARTBEAT_INTERVAL \
    IMAGE_PATH
```

### Prepare host directory and credentials (external hosts)

For hosts outside Google Cloud without a VM service account, create the configuration directory:

```bash
sudo mkdir -p /etc/sap-collector
```

Then provide a service account key or configure Workload Identity Federation. For a key: create it, configure it as application default credentials on the host, rename the downloaded JSON key to `creds.json` and move it to the directory:

```bash
sudo mv /path/to/downloaded-key.json /etc/sap-collector/creds.json
```

For Workload Identity Federation, configure it to authenticate using an external identity provider instead (no key file). The container still reads its credentials from `GOOGLE_APPLICATION_CREDENTIALS=/tmp/keys/creds.json`: save the Workload Identity Federation credential configuration file as `/etc/sap-collector/creds.json`, and make the external credential it references (for example a token file) available inside the container at the path that the configuration names, such as with an additional read-only `-v` mount; host-level credential settings are not inherited by the container.

### Run the collector container

Google Cloud host with an attached service account:

```bash
docker run -d \
    --name sap-telemetry-collector \
    --restart always \
    --network host \
    -e COLLECTOR_GCS_BUCKET=gs://BUCKET_NAME \
    -e LOCK_LEASE_TIMEOUT_MINUTES=LEASE_TIMEOUT \
    -e LOCK_HEARTBEAT_INTERVAL_MINUTES=HEARTBEAT_INTERVAL \
    IMAGE_PATH
```

External host (the volume mount links the host's `/etc/sap-collector` to the container's `/tmp/keys`, and `GOOGLE_APPLICATION_CREDENTIALS` points to `creds.json`):

```bash
docker run -d \
    --name sap-telemetry-collector \
    --restart always \
    --network host \
    -v /etc/sap-collector:/tmp/keys:ro \
    -e GOOGLE_APPLICATION_CREDENTIALS=/tmp/keys/creds.json \
    -e COLLECTOR_GCS_BUCKET=gs://BUCKET_NAME \
    -e LOCK_LEASE_TIMEOUT_MINUTES=LEASE_TIMEOUT \
    -e LOCK_HEARTBEAT_INTERVAL_MINUTES=HEARTBEAT_INTERVAL \
    IMAGE_PATH
```

Lease lock: to ensure only one collector instance pulls logs at a time, the collector uses a distributed lease-lock mechanism through Cloud Storage generation preconditions. This prevents duplicate log ingestion and supports containerized deployments across multiple hosts. If an instance stops and you start a new one, the new instance starts collecting only after `LOCK_LEASE_TIMEOUT_MINUTES` expires. To skip the wait, manually delete the `sap_app_telemetry_collector.lock` file from the root folder of your Cloud Storage bucket. Delete it only when the old instance is really stopped: deleting it while another instance still runs can lead to duplicate ingestion (see `troubleshooting.md`).

## Options / Props

### Placeholders

| Placeholder | Description |
| --- | --- |
| `BUCKET_NAME` | Bucket with the SAP JCo libraries and `collector_config.json`; format `gs://BUCKET_NAME` without trailing slashes or subdirectories |
| `LEASE_TIMEOUT` | Optional; minutes the instance holds a lease on the lock file; default `5` |
| `HEARTBEAT_INTERVAL` | Optional; minutes between lease renewals on the Cloud Storage lock file; default `1` |
| `IMAGE_PATH` | Collector image URI in Artifact Registry |

### Image paths

| Region | Path |
| --- | --- |
| US | `us-docker.pkg.dev/sap-core-eng-products/sap-application-telemetry/google-cloud-sap-application-telemetry:TAG` |
| Europe | `europe-docker.pkg.dev/sap-core-eng-products/sap-application-telemetry/google-cloud-sap-application-telemetry:TAG` |
| Asia | `asia-docker.pkg.dev/sap-core-eng-products/sap-application-telemetry/google-cloud-sap-application-telemetry:TAG` |

`TAG` is the image version, for example `latest`. For updates the source lists the same paths with `:latest`.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/secops/ingest-sap-rise-logs (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/secops/ingest-self-managed-sap-logs (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- What these open: `--network host` shares the host network namespace with the container, and "Allow full access to all Cloud APIs" gives the VM every API scope its service account permits; the service account roles still limit access. The service account key placed in `/etc/sap-collector/creds.json` authenticates as the collector service account; protect it. The source mounts the directory read-only (`:ro`).
- The `docker stop` and restart commands interrupt log collection on a running system; the lock lease delays a replacement instance. The source's `sudo mv /path/to/downloaded-key.json /etc/sap-collector/creds.json` is malformed markup in the source (a `bash` marker inside inline code); it is shown here as a normal fenced command.
- The two source pages carry the same text for these steps.
- Source inconsistency: this deployment guide says "a standard Linux distribution, such as Debian 11 or 12", while the planning guide's requirements table (see `overview-and-planning.md`) lists "Debian 11 or later, Ubuntu 22.04 or later" as the supported OS for the log collector and agents. Both are kept as written; check the planning guide's table if you plan to use Ubuntu or a newer Debian.
- Boundary: Cloud Storage is covered by `gcp-storage`; service accounts and Workload Identity Federation by `gcp-foundation`.
- Adapted from the official docs: the update steps stop the container and run it again with the same `--name`; `docker rm` is added between them because `docker stop` does not remove the container.
- Adapted from the official docs: the source says "provide a service account key or configure Workload Identity Federation (WIF)" and its `docker run` command sets `-e GOOGLE_APPLICATION_CREDENTIALS=/tmp/keys/creds.json`; with Workload Identity Federation the `docker run` command still points `GOOGLE_APPLICATION_CREDENTIALS` to `/tmp/keys/creds.json`, so the page says to store the credential configuration file there and to make its external credential source reachable from the container. Creating a credential configuration is covered by the gcp-foundation skill.

## Related

- [collector-config-and-ingestion.md](./collector-config-and-ingestion.md)
- [prepare-environment.md](./prepare-environment.md)
- [troubleshooting.md](./troubleshooting.md)
