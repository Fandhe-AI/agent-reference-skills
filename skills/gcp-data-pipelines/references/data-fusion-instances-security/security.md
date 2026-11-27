---
source: https://docs.cloud.google.com/data-fusion/docs/concepts/security
---

# Cloud Data Fusion security overview

Security recommendations and controls for Cloud Data Fusion: isolation, authentication, networking, access control, key storage, encryption, service accounts, projects, audit logs, plugins and workforce identity federation.

## Signature / Usage

Creating a private instance with Private Service Connect (REST), taken from the Private Service Connect guide:

Adapted (not in the official docs): `privateInstance` is sent as the boolean `true` (the Discovery document types it as a boolean) instead of the string `"true"`, and the `/` before `?instanceId=` is removed (the Discovery path is `v1/{+parent}/instances`).

```bash
alias authtoken="gcloud auth print-access-token"

EDITION=EDITION
PROJECT_ID=PROJECT_ID
REGION=REGION
CDF_ID=INSTANCE_ID
NETWORK_ATTACHMENT_ID=NETWORK_ATTACHMENT_ID

read -r -d '' BODY << EOM
{
  "description": "PSC enabled instance",
  "version": "6.10",
  "type": "$EDITION",
  "privateInstance": true,
  "networkConfig": {
    "connectionType": "PRIVATE_SERVICE_CONNECT_INTERFACES",
    "privateServiceConnectConfig": {
      "networkAttachment": "$NETWORK_ATTACHMENT_ID"
    }
  }
}
EOM

curl -H "Authorization: Bearer $(authtoken)" \
-H "Content-Type: application/json" \
-X POST   -d "$BODY" "https://datafusion.googleapis.com/v1/projects/$PROJECT_ID/locations/$REGION/instances?instanceId=$CDF_ID"
```

### Recommendations and controls

- Strong isolation: place security-sensitive workloads in a different Google Cloud project. To control access to specific resources, enable role-based access control (RBAC) in your instances. To ensure the instance isn't publicly accessible and to reduce the risk of sensitive data exfiltration, enable internal IP addresses and VPC Service Controls (VPC-SC).
- Authentication: the web UI supports the authentication mechanisms supported by the Google Cloud console, with access controlled through IAM.
- Networking: a private instance connects to your VPC network through VPC peering or Private Service Connect, has an internal IP address and isn't exposed to the public internet; VPC Service Controls can establish a security perimeter around a private instance.
- Access to the instance: RBAC-enabled instances support managing access at a namespace level through IAM; RBAC-disabled instances only at an instance level (if you have access to an instance, you have access to all pipelines and metadata in it). Pipeline access to data is provided by granting access to the service account, which can be a custom service account you specify.
- Firewall rules: for a pipeline execution, control ingress and egress with firewall rules on the customer VPC on which the pipeline runs.
- Key storage: passwords, keys and other data are stored in Cloud Data Fusion encrypted with keys stored in Cloud KMS; at runtime Cloud Data Fusion calls Cloud KMS to retrieve the key used to decrypt stored secrets.
- Encryption: by default data is encrypted at rest with Google-owned and Google-managed encryption keys and in transit with TLS v1.2. Use CMEK to control the data written by pipelines, including Managed Service for Apache Spark cluster metadata and Cloud Storage, BigQuery and Pub/Sub data sources and sinks.
- Service accounts: pipelines run in Managed Service for Apache Spark clusters in the customer project and can run with a custom service account, which must be granted the Service Account User role.
- Projects: Cloud Data Fusion services are created in Google-managed tenant projects that users can't access; pipelines run on clusters inside customer projects, which customers can access during their lifetime.
- Audit logs: available from Cloud Logging.
- Workforce identity federation: federated users can create, delete, upgrade and list instances; see the supported products and limitations page.

## Notes

- Pipeline execution on pre-created internal IP Managed Service for Apache Spark clusters: use a private instance with the remote Hadoop provisioner; the cluster must be on the VPC network peered with Cloud Data Fusion, and the provisioner is configured with the internal IP address of the cluster's master node.
- Operators and Admins should be wary of installing untrusted plugins or artifacts, as they might present a security risk.
- Managed Service for Apache Spark is the name used in the source for what was formerly called Dataproc.
- Corrected from the official docs: the borrowed block sends `"privateInstance": "true",` (a string) and posts to `.../instances/?instanceId=$CDF_ID`; the Discovery document types `privateInstance` as a boolean and its path is `v1/{+parent}/instances`.
- In the borrowed block, replace `EDITION` with `BASIC`, `DEVELOPER` or `ENTERPRISE`, `REGION` with the region of the network attachment and the instance, `INSTANCE_ID` with the ID of your instance and `NETWORK_ATTACHMENT_ID` with the ID of your network attachment.
- Snippet taken from https://docs.cloud.google.com/data-fusion/docs/how-to/configure-private-service-connect
- Source: https://docs.cloud.google.com/data-fusion/docs/concepts/security (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-private-ip.md](./create-private-ip.md)
- [configure-private-service-connect.md](./configure-private-service-connect.md)
- [customer-managed-encryption-keys.md](./customer-managed-encryption-keys.md)
- [access-control.md](./access-control.md)
