---
source: https://docs.cloud.google.com/data-fusion/docs/concepts/security
---

# Cloud Data Fusion security overview

Security recommendations and controls for Cloud Data Fusion: isolation, authentication, networking, access control, key storage, encryption, service accounts, projects, audit logs, plugins and workforce identity federation.

## Signature / Usage

Creating a private instance with Private Service Connect (REST), taken from the Private Service Connect guide:

Adapted (not in the official docs): `privateInstance` is sent as the boolean `true` instead of the string `"true"`, the `/` before `?instanceId=` is removed, the `authtoken` alias is replaced with `$(gcloud auth print-access-token)`, `"version"` is the latest `6.11.2` instead of `6.10`, and `networkAttachment` is the full `projects/.../regions/.../networkAttachments/...` name (see Notes).

```bash
EDITION=EDITION
PROJECT_ID=PROJECT_ID
REGION=REGION
CDF_ID=INSTANCE_ID
NETWORK_ATTACHMENT_ID=NETWORK_ATTACHMENT_ID

read -r -d '' BODY << EOM
{
  "description": "PSC enabled instance",
  "version": "6.11.2",
  "type": "$EDITION",
  "privateInstance": true,
  "networkConfig": {
    "connectionType": "PRIVATE_SERVICE_CONNECT_INTERFACES",
    "privateServiceConnectConfig": {
      "networkAttachment": "projects/$PROJECT_ID/regions/$REGION/networkAttachments/$NETWORK_ATTACHMENT_ID"
    }
  }
}
EOM

curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
-X POST   -d "$BODY" "https://datafusion.googleapis.com/v1/projects/$PROJECT_ID/locations/$REGION/instances?instanceId=$CDF_ID"
```

### Recommendations and controls

- Strong isolation: place security-sensitive workloads in a different Google Cloud project. To control access to specific resources, enable role-based access control (RBAC) in your instances (version 6.11.2 and later always have RBAC enabled). To ensure the instance isn't publicly accessible and to reduce the risk of sensitive data exfiltration, enable internal IP addresses and VPC Service Controls (VPC-SC).
- Authentication: the web UI supports the authentication mechanisms supported by the Google Cloud console, with access controlled through IAM.
- Networking: a private instance connects to your VPC network through VPC peering or Private Service Connect, has an internal IP address and isn't exposed to the public internet; VPC Service Controls can establish a security perimeter around a private instance.
- Access to the instance: RBAC manages access to the instance and namespaces through IAM. In version 6.11.2 and later, RBAC is enabled by default in all editions and can't be disabled; in earlier versions, an instance without RBAC supports access control only at the instance level (if you have access to the instance, you have access to all its pipelines and metadata).
- Namespace service accounts (NSA) control pipeline access to data per namespace during design-time operations (Wrangler, preview, validation). NSA requires RBAC and is available in version 6.10.0 and later; in 6.11.2 and later it is available in all editions.
- Pipeline execution access to data is provided by granting IAM roles to the service account, which can be a custom service account you specify.
- Firewall rules: for a pipeline execution, control ingress and egress with firewall rules on the customer VPC on which the pipeline runs.
- Key storage: passwords, keys and other data are stored in Cloud Data Fusion encrypted with keys stored in Cloud KMS; at runtime Cloud Data Fusion calls Cloud KMS to retrieve the key used to decrypt stored secrets.
- Encryption: by default data is encrypted at rest with Google-owned and Google-managed encryption keys and in transit with TLS v1.2. Use CMEK to control the data written by pipelines, including Managed Service for Apache Spark cluster metadata and Cloud Storage, BigQuery and Pub/Sub data sources and sinks.
- Service accounts: pipelines run in Managed Service for Apache Spark clusters in the customer project and can run with a custom service account. Grant the Cloud Data Fusion service agent (`service-PROJECT_NUMBER@gcp-sa-datafusion.iam.gserviceaccount.com`) the Service Account User role (`roles/iam.serviceAccountUser`) on that service account (the service account of the cluster VMs), as described in [granting-service-account-permission.md](./granting-service-account-permission.md) (see Notes).
- Projects: Cloud Data Fusion services are created in Google-managed tenant projects that users can't access; pipelines run on clusters inside customer projects, which customers can access during their lifetime.
- Audit logs: available from Cloud Logging.
- Workforce identity federation: federated users can create, delete, upgrade and list instances; see the supported products and limitations page.

## Notes

- Pipeline execution on pre-created internal IP Managed Service for Apache Spark clusters: from a private instance, create a compute profile that uses the **Existing Dataproc** provisioner; the cluster must be on the VPC network peered with Cloud Data Fusion. Configure the profile with your cluster and monitoring details and select it in the pipeline's compute configuration.
- Operators and Admins should be wary of installing untrusted plugins or artifacts, as they might present a security risk.
- Managed Service for Apache Spark is the name used in the source for what was formerly called Dataproc.
- Corrected from the official docs: the source's service accounts section says "A custom service account must be granted the Service Account User role." The Cloud Data Fusion page on granting service account permissions describes granting "the Service Account User role on Managed Service for Apache Spark Service Account to Cloud Data Fusion Service Agent" (https://docs.cloud.google.com/data-fusion/docs/how-to/granting-service-account-permission, retrieved 2026-11-28): the role is granted to the service agent, with the VM service account as the resource.
- Corrected from the official docs: the borrowed block starts with `alias authtoken="gcloud auth print-access-token"` and sends `$(authtoken)`; the `authtoken` alias in the source is not expanded in a non-interactive bash shell (aliases are expanded only in interactive shells unless `expand_aliases` is set), so `$(authtoken)` fails in a script; the commands call `gcloud auth print-access-token` directly. It also sends `"version": "6.10"` and `"networkAttachment": "$NETWORK_ATTACHMENT_ID"`. The version support policy lists 6.10 with the last day of support March 31, 2026 and 6.11.1 with February 28, 2027 (https://docs.cloud.google.com/data-fusion/docs/version-support-policy, retrieved 2026-11-28). The block sends `"version": "6.11.2"` (the latest release per the release notes of 2026-12-23, which also enables RBAC; the version support policy retrieved 2026-12-26 does not list 6.11.2 yet), and the `datafusion` v1 Discovery document describes `PrivateServiceConnectConfig.networkAttachment` as "Required. The reference to the network attachment used to establish private connectivity. It will be of the form projects/{project-id}/regions/{region}/networkAttachments/{network-attachment-id}."
- Source inconsistency: the `datafusion` v1 Discovery document describes `Instance.version` as "Optional. Current version of the Data Fusion. Only specifiable in Update.", while the source's create requests and the `gcloud beta data-fusion instances create --version` flag ("The version of Cloud Data Fusion to use when creating the instance") set it at creation.
- Corrected from the official docs: the borrowed block sends `"privateInstance": "true",` (a string) and posts to `.../instances/?instanceId=$CDF_ID`; the Discovery document types `privateInstance` as a boolean and its path is `v1/{+parent}/instances`.
- In the borrowed block, replace `EDITION` with `BASIC`, `DEVELOPER` or `ENTERPRISE`, `REGION` with the region of the network attachment and the instance, `INSTANCE_ID` with the ID of your instance and `NETWORK_ATTACHMENT_ID` with the ID of your network attachment (the body builds the full `projects/$PROJECT_ID/regions/$REGION/networkAttachments/$NETWORK_ATTACHMENT_ID` name from it).
- Snippet taken from https://docs.cloud.google.com/data-fusion/docs/how-to/configure-private-service-connect
- Source: https://docs.cloud.google.com/data-fusion/docs/concepts/security (retrieved 2026-12-26; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/data-fusion/docs/release-notes (6.11.2, 2026-12-23; retrieved 2026-12-26)

## Related

- [create-private-ip.md](./create-private-ip.md)
- [configure-private-service-connect.md](./configure-private-service-connect.md)
- [customer-managed-encryption-keys.md](./customer-managed-encryption-keys.md)
- [access-control.md](./access-control.md)
