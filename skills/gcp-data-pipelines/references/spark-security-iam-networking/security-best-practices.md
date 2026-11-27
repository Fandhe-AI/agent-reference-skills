---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/security-best-practices
---

# Managed Service for Apache Spark security best practices

Checklist of security controls for network security, IAM, encryption and cluster configuration, to protect sensitive data and prevent unauthorized access.

## Signature / Usage

Create a cluster that uses a custom VM service account instead of the Compute Engine default service account:

```bash
gcloud dataproc clusters create CLUSTER_NAME \
    --region=REGION \
    --service-account=SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com \
    --scopes=SCOPE
```

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/security-best-practices (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/service-accounts (the best-practices page has no code of its own).
- Network security: deploy clusters in a dedicated private VPC, isolating them from other networks and the public internet; use private IP addresses so clusters are not exposed to the public internet; implement strict firewall rules that allow only necessary ports and protocols; establish VPC Network Peering between the cluster VPC and other sensitive VPCs for controlled communication; enable Component Gateway when you create clusters to access Hadoop ecosystem UIs (YARN, HDFS, or Spark server UI) instead of opening firewall ports.
- IAM: use different data plane service accounts for different clusters and assign them only the permissions the clusters need; don't use the Compute Engine default service account for your clusters; grant only the minimum necessary permissions to service accounts and users; consider setting IAM permissions for each cluster (RBAC); create fine-grained custom IAM roles for specific job functions; regularly audit IAM permissions and roles and remove excessive or unused privileges.
- Encryption: use Cloud KMS or CMEK for data at rest and organizational policies to enforce encryption at rest for cluster creation; enable SSL/TLS for communication between components (by enabling Hadoop Secure Mode) and external services; be careful when storing and passing sensitive data such as PII or passwords, and use encryption and secrets management where required.
- Secure cluster configuration: implement Hadoop Secure Mode with Kerberos authentication; use a strong root principal password and secure KMS-based storage (for clusters that use Kerberos, security hardening features are configured automatically for all open source components in the cluster); enable OS Login for added security when managing cluster nodes using SSH; segregate staging and temp buckets for each cluster for permission isolation; use Secret Manager to store credentials such as API keys, passwords, and certificates; use a custom organization policy to allow or deny specific operations on clusters (a create or update request that fails custom constraint validation fails and an error is returned to the caller).
- Formerly Dataproc / Google Cloud Serverless for Apache Spark (renamed Managed Service for Apache Spark, https://docs.cloud.google.com/managed-spark/docs/release-notes, retrieved 2026-11-28). The gcloud group stays `dataproc`.
- The page's "What's next" links to secure multi-tenancy through service accounts, Confidential VM with inline memory encryption, and an authorization service (Ranger plugin) on each cluster VM.

## Related

- [service-accounts.md](./service-accounts.md)
- [network.md](./network.md)
- [customer-managed-encryption.md](./customer-managed-encryption.md)
- [personal-auth.md](./personal-auth.md)
- [iam.md](./iam.md)
