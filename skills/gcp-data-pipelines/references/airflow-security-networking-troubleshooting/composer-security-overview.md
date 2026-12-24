---
source: https://docs.cloud.google.com/composer/docs/composer-3/composer-security-overview
---

# Managed Airflow security overview

Managed Airflow (Gen 3) offers basic security features that are on by default, advanced features you can configure (CMEK, VPC Service Controls, web server ACLs, Secret Manager) and a list of compliance standards.

## Signature / Usage

Private IP plus restricted package installation and a web server access flag, as shown in the VPC Service Controls guide.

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

## Options / Props

### Basic security features (default)

| Feature | Description |
|---------|-------------|
| Encryption at rest | Data is stored in several services (Airflow metadata DB in Cloud SQL, DAGs in Cloud Storage buckets). By default encrypted with Google-owned and Google-managed keys. |
| Uniform bucket-level access | Also applies to the environment's bucket, which stores DAGs and plugins. |
| IAM roles and permissions | Environments in a project can be accessed only by users whose accounts are added to the project's IAM. |
| Managed Airflow-specific roles and permissions | Assigned to user accounts; each role defines the operations allowed on environments. |
| Airflow UI Access Control | Airflow Role-Based Access Control (Airflow RBAC); users can have different access levels in the Airflow UI. |
| Domain Restricted Sharing (DRS) | Supports the Domain Restricted Sharing organization policy; only users from the selected domains can access environments. |
| Private IP environments | Airflow components (and DAGs) have no access to the public internet; depending on the VPC network configuration the environment can reach the internet through the VPC network. An existing environment can be switched to Private IP. |
| Shielded VMs | The nodes of the environment cluster run on Shielded VMs. |

### Advanced security features

| Feature | Description |
|---------|-------------|
| Customer-managed encryption keys (CMEK) | More control over keys that encrypt data at rest in a project. |
| VPC Service Controls support | Managed Airflow can be a secured service inside a perimeter. Only Private IP environments can be created in a VPC SC perimeter. |
| Web server network access control levels (ACL) | Web servers are always provisioned with an externally accessible IP address; you control which IPv4 and IPv6 ranges can access the Airflow UI (Google Cloud console, `gcloud`, API, Terraform). |
| Secret Manager | Airflow can use Secret Manager as the backend for connection variables; DAG code can also read variables and connections stored in Secret Manager. |

### Compliance standards listed

| Standard |
|----------|
| HIPAA Compliance |
| Access Transparency |
| PCI DSS |
| ISO/IEC 27001, 27017, 27018 |
| SOC 1, SOC 2, SOC 3 |
| NIST800-53, NIST800-171 |
| DRZ FedRamp Moderate |
| Data Residency / Location Restrictions (configuration guide for Managed Airflow) |

## Notes

- Source: https://docs.cloud.google.com/composer/docs/composer-3/composer-security-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/composer/docs/composer-3/configure-vpc-sc
- Corrected from the official docs: the create command (taken from the VPC Service Controls guide) is `gcloud composer environments create example-environment --location us-central1 --enable-private-environment --web-server-allow-all --enable-private-builds-only`, without `--image-version` and `--service-account`. The Managed Airflow (Gen 3) environment creation page says "You must specify an image version for Managed Airflow (Gen 3). By default, Cloud Composer API uses the default image for Managed Airflow (Gen 2)." and "You can't change the service account of your environment later." (https://docs.cloud.google.com/composer/docs/composer-3/create-environments, retrieved 2026-12-24). The command here adds `--image-version composer-3-airflow-3.3.1-build.16` and `--service-account "example-account@example-project.iam.gserviceaccount.com"`, the values of that page's filled-in examples.
- Managed Airflow is the new name of Cloud Composer; this is the Managed Airflow (Gen 3) page.
- `--web-server-allow-all` in the snippet allows access to the web server from all IP addresses; the source recommends allowing only specific IP ranges to improve protection.
- The source links to the Airflow Summit 2020 talk "Run Airflow DAGs in a secure way".
- Source: https://docs.cloud.google.com/composer/docs/composer-3/create-environments (retrieved 2026-12-24): image version of the borrowed create command.

## Related

- [access-control.md](./access-control.md)
- [configure-vpc-sc.md](./configure-vpc-sc.md)
