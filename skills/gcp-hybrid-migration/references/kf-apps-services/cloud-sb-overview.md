---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/cloud-sb-overview
---

# Kf Cloud Service Broker overview (Kf 2.11)

Kf Cloud Service Broker is a Service Broker bundle that includes the open source Cloud Service Broker and the Google Cloud Brokerpak. It is a public Docker image ready to deploy as a Kubernetes service in Kf clusters; developers then provision Google Cloud backing services through it and bind them to Kf Apps. Kf Cloud Service Broker for Google Cloud is a supported component of Kf.

## Signature / Usage

### Override Brokerpak defaults

Brokerpaks are Terraform plans and dependencies in a tar file. Inspect the Terraform plans to see the defaults, then override them at service creation. For example the Cloud SQL for MySQL Terraform configuration has an `authorized_network` variable; if not overridden, the `default` VPC is used.

Override the compute region `config`:

```bash
kf create-service csb-google-postgres small spring-music-postgres-db -c '{"config":"YOUR_COMPUTE_REGION"}'
```

Override the `authorized_network` and compute region `config`:

```bash
kf create-service csb-google-postgres small spring-music-postgres-db -c '{"config":"YOUR_COMPUTE_REGION","authorized_network":"YOUR_CUSTOM_VPC_NAME"}'
```

## Options / Props

### Requirements

| Requirement | Detail |
|---|---|
| Database | A Cloud SQL for MySQL instance, reached from the Kf Cloud Service Broker through the Cloud SQL Auth Proxy. |
| Service account | A service account for accessing the Cloud SQL for MySQL instance and the Google Cloud backing services to be provisioned. |
| Authentication | Requests to Google Cloud services (for example Cloud SQL for MySQL or Memorystore) are authenticated via Workload Identity. |

### Architecture

| Step | Behavior |
|---|---|
| Install | The Kf Cloud Service Broker (CSB) is installed in its own namespace. A Cloud SQL for MySQL instance must be provided on installation to persist its business logic; requests go through the Cloud SQL Auth Proxy. |
| Provision | A Kf Service custom resource is created; its reconciler provisions Google Cloud backing services using the Open Service Broker API. |
| Provision / deprovision requests | CSB sends creation / deletion requests to the Google Cloud service, authenticated with Workload Identity, and persists mappings of Kf services to backing services and service bindings in the Cloud SQL for MySQL instance. |
| Bind | On success the backing service is bound to an App via `VCAP_SERVICES`. |

## Notes

- Kf Cloud Service Broker is not currently customizable, and the default Google Cloud Brokerpak is included. For an unsupported custom Brokerpak, the source points to the [open source Cloud Service Broker Google Cloud installation guide](https://github.com/cloudfoundry/csb-brokerpak-gcp/blob/main/docs/installation.md).
- The source also shows an architecture diagram.
- Cloud SQL, Memorystore and Workload Identity belong to other skills (`gcp-databases-relational`, `gcp-databases-nosql`, `gcp-gke` / `gcp-foundation`); only their use by Kf Cloud Service Broker is described here.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/cloud-sb-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [deploying-cloud-sb.md](./deploying-cloud-sb.md)
- [managed-services.md](./managed-services.md)
