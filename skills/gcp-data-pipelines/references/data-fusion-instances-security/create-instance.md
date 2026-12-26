---
source: https://docs.cloud.google.com/data-fusion/docs/how-to/create-instance
---

# Create a public Cloud Data Fusion instance

A public instance is the default instance type. It uses your project's default VPC network to run execution clusters and connect to external endpoints over the public internet.

## Signature / Usage

### Prerequisites

- Enable the Cloud Data Fusion API.
- The permission `instances.create` is required to create instances.
- Instances run as the Compute Engine default service account.
- By default, pipelines run on a Managed Service for Apache Spark cluster in your project; the project must meet the Managed Service for Apache Spark networking requirements.
- New projects start with a default network with the firewall rule `default-allow-ssh` (TCP port 22 from any source). In versions earlier than 6.2.0, if the rule allowing ingress on TCP port 22 doesn't exist in the network used by the instance, you must create it.

After you create an instance, you cannot change its edition.

### Create in the console

Go to Cloud Data Fusion, click **Instances**, then **Create an instance**, and enter instance name, description, region, Cloud Data Fusion **Version** and **Edition** (default **Basic**). Optionally add accelerators and specify the Managed Service for Apache Spark service account (default: the Compute Engine account); make sure it has appropriate IAM roles. Click **Create**; creation takes up to 30 minutes.

### Create with the API

Construct an `instances.create` request, filling in the `Instance` resource with your configuration. The source shows no request body.

### Create with gcloud (example from the gcloud help)

```bash
gcloud beta data-fusion instances create my-instance \
    --project=my-project --location=my-location --zone=my-zone
```

## Options / Props

### Advanced options and defaults

| Category | Setting | Description | Default |
|---|---|---|---|
| Private IP | Enable internal IP addresses | Create the instance with an internal IP address. | Disabled |
| Advanced monitoring and logging | Enable Managed Service for Apache Spark Cloud Logging; Enable Managed Service for Apache Spark Cloud Monitoring | View advanced pipeline logs in Cloud Logging. | Disabled |
| Knowledge Catalog data lineage integration | Enable or disable integration with Knowledge Catalog data lineage | View lineage in Knowledge Catalog. | Disabled |
| Encryption | Use a customer-managed encryption key (CMEK) | Encrypt instance data with a CMEK; without one, instance data is encrypted with a Google-owned and Google-managed encryption key (GMEK) by default. | Disabled |
| Labels | A key-value pair | Resource labels used to annotate underlying resources such as Compute Engine VMs. Keys and values can only contain letters, numbers, dashes and underscores. Keys must start with a letter or number. | None |
| Maintenance | Enable maintenance window | Window of time when maintenance operations can be performed. | Disabled |

## Notes

- Role-based access control (RBAC): the **Enable Granular Role Based Access Control** option is for an **Enterprise** instance in a version earlier than 6.11.2 (starting with 6.5). In version 6.11.2 and later, RBAC is enabled by default in all editions and can't be disabled, so the checkbox isn't shown. For instances running 6.11.2 or later, or with RBAC enabled, grant predefined Cloud Data Fusion roles to users so they can work with namespaces and pipelines.
- After you create an instance, you cannot add or remove the Cloud Logging / Cloud Monitoring options or Private IP. To update these options with the API, call the `PATCH` method.
- Managed Service for Apache Spark is the name used in the source for what was formerly called Dataproc.
- The source shows only Console steps and the `instances.create` API; it shows no gcloud command. In the gcloud 593.0.0 help, `gcloud beta data-fusion instances create` (beta track only) has `--edition=EDITION` (`basic`, `enterprise` or `developer`; default `basic`), `--version`, `--patch_revision`, `--enable_stackdriver_logging`, `--enable_stackdriver_monitoring`, `--enable_rbac`, `--labels`, `--tags`, `--options` and the maintenance-window flags; `--zone` is "Only needed for DEVELOPER edition".
- Creation takes up to 30 minutes; try it in a disposable project first.
- Source: https://docs.cloud.google.com/data-fusion/docs/how-to/create-instance (retrieved 2026-12-26; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/beta/data-fusion/instances/create (gcloud 593.0.0 help)

## Related

- [create-private-ip.md](./create-private-ip.md)
- [networking.md](./networking.md)
- [access-control.md](./access-control.md)
- [granting-service-account-permission.md](./granting-service-account-permission.md)
