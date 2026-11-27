---
source: https://docs.cloud.google.com/data-fusion/docs/how-to/create-private-ip
---

# Create a private instance (VPC network peering)

Create a Cloud Data Fusion instance with an internal IP address in a VPC network or a Shared VPC network. In Cloud Data Fusion 6.10.0 and later, creating private instances with Private Service Connect is recommended instead of VPC network peering.

## Signature / Usage

### Allocate an IP range (Shared VPC only)

If you aren't using a Shared VPC network, Cloud Data Fusion allocates an IP range by default when you create the instance. For Shared VPC, in the console open the VPC network, click **Private service connection**, then **Allocate IP range**: name the range, choose **Automatic** (custom ranges must be valid private IPv4 ranges, including non-RFC 1918; privately used external ranges are not supported) and specify a prefix size of `22`.

### Create the instance in a VPC network

The console allocates a `/22` range by default; to choose a different range use cURL. After you create an instance, you cannot change its edition.

```bash
export PROJECT=PROJECT_ID
export LOCATION=REGION
export DATA_FUSION_API_NAME=datafusion.googleapis.com
```

Adapted (not in the official docs): the query parameter is `instanceId` (as in the Discovery document and the Shared VPC example on this page) instead of `instance_id`, and the URL is quoted (see Notes).

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" "https://$DATA_FUSION_API_NAME/v1/projects/$PROJECT/locations/$LOCATION/instances?instanceId=INSTANCE_ID" -X POST -d '{"description": "Private CDF instance created through REST.", "type": "ENTERPRISE", "privateInstance": true, "networkConfig": {"network": "NETWORK_NAME", "ipAllocation": "IP_RANGE"}}'
```

### Create the instance in a Shared VPC network (cURL only, not the console)

Adapted (not in the official docs): the URL is quoted (see Notes).

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" "https://$DATA_FUSION_API_NAME/v1/projects/$PROJECT/locations/$LOCATION/instances?instanceId=INSTANCE_ID" -X POST -d '{"description": "Private CDF instance created through REST.", "type": "ENTERPRISE", "privateInstance": true, "networkConfig": {"network": "projects/SHARED_VPC_HOST_PROJECT_ID/global/networks/NETWORK_NAME", "ipAllocation": "IP_RANGE"}}'
```

Replace `INSTANCE_ID` with the ID string the new instance gets, `NETWORK_NAME` with the name of the VPC network where the private instance is created, `SHARED_VPC_HOST_PROJECT_ID` with the ID of the project hosting the Shared VPC network, and `IP_RANGE` with the IP range you allocated (VPC network details > **Private service connection** > **Internal IP range**). `IP_RANGE` must be the same range allocated earlier and cannot be a range allocated to another Google Cloud service.

### Shared VPC IAM

Grant the Compute Network User role to the Cloud Data Fusion service account (`service-PROJECT_NUMBER@gcp-sa-datafusion.iam.gserviceaccount.com`) and the Managed Service for Apache Spark service account (`service-PROJECT_NUMBER@dataproc-accounts.iam.gserviceaccount.com`): on the host project to access all subnets, or on a specific subnet plus Network Viewer on the host project.

### Set up VPC network peering

Get the **Tenant project ID** from the instance's details page, then create a peering connection (VPC network peering page, **Create connection**): **Peered VPC network** = **In another project**, project ID = tenant project ID, VPC network name = `INSTANCE_REGION-INSTANCE_ID` (a network with this name is created in the tenant project), select **Export custom routes**.

### Create a firewall rule (versions earlier than 6.2.0)

Replace `FIREWALL_NAME` with the firewall rule name and `PROJECT_ID` with the project hosting the VPC network.

```bash
gcloud compute firewall-rules create FIREWALL_NAME-allow-ssh --allow=tcp:22 --source-ranges=IP_RANGE --network=NETWORK_NAME --project=PROJECT_ID
```

## Notes

- A `/22` IP range is required per instance and cannot be shared by multiple instances; it belongs to Google Cloud and hosts the underlying components. The range must not overlap with any range allocations you make in the future.
- With Shared VPC, the VPC network peering name (VPC network name plus instance name) must not exceed 63 characters.
- The firewall rule is required only for versions earlier than 6.2.0 (allows SSH from the allocated range); the source command allows TCP 22 from `IP_RANGE` only.
- Private Google Access must be enabled on the subnet containing the Managed Service for Apache Spark clusters; if there are multiple subnets in a region, configure Cloud Data Fusion to choose the subnet with Private Google Access (edit the compute profile after instance creation). Otherwise the pipeline run fails.
- Optional: enable DNS Peering when connecting through hostnames or when the target is behind a load balancer (for example some SAP deployments).
- Instance creation takes up to 30 minutes; try it in a disposable project first.
- Corrected from the official docs: the first cURL example used `?instance_id=INSTANCE_ID`; the Discovery document names the parameter `instanceId`, as the Shared VPC example on the same page does.
- Managed Service for Apache Spark is the name used in the source for what was formerly called Dataproc.
- The source also shows Console steps.
- Source: https://docs.cloud.google.com/data-fusion/docs/how-to/create-private-ip (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: both cURL examples pass the URL `https://$DATA_FUSION_API_NAME/v1/projects/$PROJECT/locations/$LOCATION/instances?instanceId=INSTANCE_ID` without quotes; the `?` is a glob character in the shell (zsh stops with "no matches found"), so the URL is quoted.

## Related

- [configure-private-service-connect.md](./configure-private-service-connect.md)
- [networking.md](./networking.md)
- [security.md](./security.md)
