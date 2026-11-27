---
source: https://docs.cloud.google.com/data-fusion/docs/how-to/configure-private-service-connect
---

# Create a private instance with Private Service Connect

Private Service Connect interfaces give a Cloud Data Fusion instance private connectivity to resources in your VPC or on-premises networks without VPC peering, keeping design-time operations (connection validations and previews) on private IP addresses. Available only in Cloud Data Fusion version 6.10.0 and later, and only when you create a new instance (existing instances cannot be migrated).

## Signature / Usage

### Required roles and permissions

- To create a Cloud Data Fusion instance: Cloud Data Fusion Admin (`roles/datafusion.admin`). To create, view and delete network attachments: Compute Network Admin (`roles/compute.networkAdmin`).
- Grant the Cloud Data Fusion service agent (`service-CUSTOMER_PROJECT_NUMBER@gcp-sa-datafusion.iam.gserviceaccount.com`) Compute Network Viewer (`roles/compute.networkViewer`) for the VPC associated with the network attachment.
- For Cloud Data Fusion to add its tenant project to the producer accept list of the network attachment, the service agent needs `compute.networkAttachments.get`, `compute.networkAttachments.update` and `compute.networkAttachments.list`. The most restrictive role with these permissions is Compute Network Admin (`roles/compute.networkAdmin`). These permissions are part of the Cloud Data Fusion API Service Agent role (`roles/datafusion.serviceAgent`), granted automatically to the service agent, so no action is required unless the grant has been explicitly removed.

### Create a network attachment

Create one or more subnetworks (used by the network attachment):

```bash
gcloud compute networks subnets create subnet-1 --network=network-0 --range=10.10.1.0/24 --region=REGION
```

Create the network attachment in the same region as the instance with `connection-preference` set to `ACCEPT_MANUAL`. The output is a network attachment URL of the form `projects/PROJECT/locations/REGION/network-attachments/NETWORK_ATTACHMENT_ID`; note it, because Cloud Data Fusion needs it.

Adapted (not in the official docs): added the missing `\` line continuations so the command runs as one command in a shell.

```bash
gcloud compute network-attachments create NAME \
--region=REGION \
--connection-preference=ACCEPT_MANUAL \
--subnets=SUBNET
```

Or with the REST API:

```bash
alias authtoken="gcloud auth print-access-token"
NETWORK_ATTACHMENT_NAME=NETWORK_ATTACHMENT_NAME
REGION=REGION
SUBNET=SUBNET
PROJECT_ID=PROJECT_ID

read -r -d '' BODY << EOM
{
  "name": "$NETWORK_ATTACHMENT_NAME",
  "description": "Network attachment for private Cloud Data Fusion",
  "connectionPreference": "ACCEPT_MANUAL",
  "subnetworks": [
    "projects/$PROJECT_ID/regions/$REGION/subnetworks/$SUBNET"
  ]
}
EOM

curl -H "Authorization: Bearer $(authtoken)" \
-H "Content-Type: application/json" \
-X POST   -d "$BODY" "https://compute.googleapis.com/compute/v1/projects/$PROJECT_ID/regions/$REGION/networkAttachments"
```

### Create the instance with Private Service Connect (REST API)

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

Replace `EDITION` with the Cloud Data Fusion edition (`BASIC`, `DEVELOPER` or `ENTERPRISE`), `REGION` with the region (the same as the Cloud Data Fusion instance), `INSTANCE_ID` with the ID of your instance and `NETWORK_ATTACHMENT_ID` with the ID of your network attachment.

### Advanced: control the unreachable range

Specify `unreachableCidrBlock` at creation (the page's block sets `UNREACHABLE_RANGE`, for example `10.0.0.0/25`, and uses the full network attachment path):

Adapted (not in the official docs): `privateInstance` is sent as the boolean `true` (the Discovery document types it as a boolean) instead of the string `"true"`, and the `/` before `?instanceId=` is removed (the Discovery path is `v1/{+parent}/instances`).

```bash
alias authtoken="gcloud auth print-access-token"

EDITION=EDITION
PROJECT_ID=PROJECT_ID
REGION=REGION
CDF_ID=INSTANCE_ID
NETWORK_ATTACHMENT_ID=NETWORK_ATTACHMENT_ID
UNREACHABLE_RANGE=UNREACHABLE_RANGE

read -r -d '' BODY << EOM
{
  "description": "PSC enabled instance",
  "version": "6.10",
  "type": "$EDITION",
  "privateInstance": true,
  "networkConfig": {
    "connectionType": "PRIVATE_SERVICE_CONNECT_INTERFACES",
    "privateServiceConnectConfig": {
      "unreachableCidrBlock": "$UNREACHABLE_RANGE",
      "networkAttachment": "projects/$PROJECT_ID/regions/$REGION/networkAttachments/$NETWORK_ATTACHMENT_ID"
    }
  }
}
EOM

curl -H "Authorization: Bearer $(authtoken)" \
-H "Content-Type: application/json" \
-X POST -d "$BODY" "https://datafusion.googleapis.com/v1/projects/$PROJECT_ID/locations/$REGION/instances?instanceId=$CDF_ID"
```

## Notes

- Each instance requests up to 32 IP addresses from the network attachment; no secondary range is required.
- Cloud Data Fusion uses a /25 CIDR block (128 IPs) in the tenant project, the unreachable or reserved range, by default in the non-RFC 1918 range `240.0.0.0/8`; it must not overlap the primary range of any subnet associated with the network attachment.
- Choose **Accept connections for selected projects** (`ACCEPT_MANUAL`). `ACCEPT_AUTOMATIC` ("Automatically accept connections for all projects") is less secure because it allows any service to obtain IP addresses from your subnet; the source does not recommend it. Cloud Data Fusion adds its tenant project to the accepted list automatically.
- Share one network attachment among instances to share subnets (recommended for a uniform firewall policy), or use a dedicated attachment for a dedicated subnet. With Shared VPC, the network attachment lives in the service project and its subnets can only be in the host project. VPC peering needs a /22 CIDR block (1024 IPs) per instance.
- Security: egress firewall rules control what Cloud Data Fusion can access in your VPC; Cloud Data Fusion VMs block any traffic originating from your VPC that isn't a response packet. Internet resources need Cloud NAT in the customer VPC.
- Data ingress and egress through Private Service Connect is charged (low expected cost because it is used for design time operations).
- Private Google Access must be enabled on the subnet used by Managed Service for Apache Spark clusters (otherwise the pipeline run fails); enable DNS Peering for hostname access.
- Replace `NAME` with the name for the network attachment, `REGION` with the region (the same as the Cloud Data Fusion instance) and `SUBNET` with the name of the subnet; in the REST block, also `NETWORK_ATTACHMENT_NAME` and `PROJECT_ID`. `UNREACHABLE_RANGE` is the unreachable range, for example `10.0.0.0/25`.
- Corrected from the official docs: the source's `gcloud compute network-attachments create NAME` command wrote `--region=REGION`, `--connection-preference=ACCEPT_MANUAL` and `--subnets=SUBNET` on separate lines without `\`; continuations were added.
- Corrected from the official docs: both instance-creation blocks send `"privateInstance": "true",` (a string) and post to `.../instances/?instanceId=$CDF_ID`; the Discovery document types `privateInstance` as a boolean (the create-private-ip page sends `"privateInstance": true`) and its path is `v1/{+parent}/instances`.
- Instance creation takes up to 30 minutes; try it in a disposable project first.
- The source also shows Console steps and diagrams. Managed Service for Apache Spark is the name used in the source for what was formerly called Dataproc.
- Source: https://docs.cloud.google.com/data-fusion/docs/how-to/configure-private-service-connect (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-private-ip.md](./create-private-ip.md)
- [networking.md](./networking.md)
- [security.md](./security.md)
