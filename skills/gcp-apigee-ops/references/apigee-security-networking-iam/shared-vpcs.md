---
source: https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/shared-vpcs
---

# Shared VPC with Apigee

Applies to **Apigee**, but not to **Apigee hybrid** (Apigee Edge is documented separately), and only to organizations created with VPC peering enabled. Apigee VPC peering is not transitive, so reaching backends in another project's VPC would otherwise need extra forwarding proxies. A Shared VPC host project lets the Apigee service project and backend service projects in the same Google Cloud organization share subnets so Apigee reaches the backends without additional networking components. For backends in another organization, on-premises or another cloud, the source suggests Google Cloud Hybrid Connectivity.

## Signature / Usage

### Prerequisites

Create and provision a host project for Shared VPC (organization admin or the appropriate IAM roles are required), and create a second project as the service project.

### Download the provisioning script

```bash
git clone https://github.com/apigee/devrel.git
```

```bash
cd devrel/tools/apigee-x-trial-provision
```

```bash
export HOST_PROJECT=HOST_PROJECT_ID
export SERVICE_PROJECT=SERVICE_PROJECT_ID
```

### Configure the host project

```bash
export NETWORK=YOUR_SHARED_VPC
export SUBNET=YOUR_SHARED_SUBNET
export PEERING_CIDR=CIDR_BLOCK
```

`CIDR_BLOCK` is the CIDR block for the Apigee VPC, for example `10.111.0.0/23`. Configure Apigee VPC peering and the firewall:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
./apigee-x-trial-provision.sh \
    -p "${HOST_PROJECT}" --shared-vpc-host-config --peering-cidr "${PEERING_CIDR}"
```

The script prints fully qualified paths; export them:

```text
export NETWORK=projects/$HOST_PROJECT/global/networks/$NETWORK
export SUBNET=projects/$HOST_PROJECT/regions/us-west1/subnetworks/$SUBNET
```

### Configure the Apigee service project

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
./apigee-x-trial-provision.sh \
    -p "${SERVICE_PROJECT}"
```

The script creates and deploys a sample proxy and prints a `curl` command to test the provisioning:

```bash
curl -v https://10-111-111-111.nip.io/hello-world
```

### Add a backend service project

From the backend service project, list the shared subnets:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute networks subnets list-usable --project "${HOST_PROJECT}"  --format yaml
```

Create a test `httpbin` backend on a shared subnet (`BACKEND_SERVICE_PROJECT` and `SHARED_VPC_SUBNET` are the backend project ID and one of the listed subnetworks):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute --project="${BACKEND_SERVICE_PROJECT}" instances create-with-container httpbin \
  --machine-type=e2-small --subnet="${SHARED_VPC_SUBNET}" \
  --image-project=cos-cloud --image-family=cos-stable --boot-disk-size=10GB \
  --container-image=kennethreitz/httpbin --container-restart-policy=always --tags http-server
```

Get the internal IP address of the VM where the target service is running:

Adapted (not in the official docs): adds `--project="${BACKEND_SERVICE_PROJECT}"`, the project in which the previous command creates the `httpbin` VM.

```bash
gcloud compute instances list --filter=name=httpbin --project="${BACKEND_SERVICE_PROJECT}"
```

Create and deploy an Apigee API proxy by following the steps in Create an API proxy (https://docs.cloud.google.com/apigee/docs/api-platform/get-started/create-proxy). Use the proxy basepath `/myproxy`, and as the target URL the VM's internal IP address from the previous command, for example `http://INTERNAL_IP`: the source says to "use its private RFC1918 IP address as the target URL for your Apigee API proxies". In the Apigee UI this is the target URL field, "URL (including HTTP or HTTPS) of the backend service that this API proxy invokes".

Call the proxy through Apigee, using the hostname of the environment group where the proxy is deployed (`ENV_GROUP_HOSTNAME`). With the provisioning script, that is the host of the test URL it prints, such as `10-111-111-111.nip.io`:

Adapted (not in the official docs): the request goes to the Apigee environment group hostname `ENV_GROUP_HOSTNAME` instead of the source's `INTERNAL_IP`, the address of the `httpbin` VM, which a request reaches without going through Apigee.

```bash
curl -v https://ENV_GROUP_HOSTNAME/myproxy
```

## Options / Props

### Environment variables used by the script

| Variable | Meaning |
|---|---|
| `HOST_PROJECT` | Project ID of the Shared VPC host project |
| `SERVICE_PROJECT` | Project ID of the Apigee service project |
| `NETWORK` | Name of the Shared VPC network |
| `SUBNET` | Name of the Shared VPC subnet |
| `PEERING_CIDR` | CIDR block for the Apigee VPC, for example `10.111.0.0/23` |
| `BACKEND_SERVICE_PROJECT` | Service project created for the backend services |
| `SHARED_VPC_SUBNET` | One of the subnetworks from `list-usable` |
| `INTERNAL_IP` | Internal IP address of the `httpbin` VM, used in the proxy's target URL |
| `ENV_GROUP_HOSTNAME` | Hostname of the environment group where the proxy is deployed (with the provisioning script, the host of the test URL it prints) |

## Notes

- Adapted from the official docs: the source lists the VM with `gcloud compute instances list --filter=name=httpbin`, which reads the gcloud default project; `--project="${BACKEND_SERVICE_PROJECT}"` is added because the VM is created with `gcloud compute --project="${BACKEND_SERVICE_PROJECT}"`.
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Deprecated (quoted from the gcloud 593.0.0 help for `gcloud compute instances create-with-container`): "The option to deploy a container during VM creation using the container startup agent is deprecated. Use alternative services to run containers on your VMs. Learn more at https://cloud.google.com/compute/docs/containers/migrate-containers." The example is kept as the source writes it; the command is covered by `gcp-compute`.
- The provisioning script is cloned from the `apigee/devrel` GitHub repository; review it before running it. It configures Apigee VPC peering and a firewall and deploys a sample proxy, and the example creates a test VM, which can be billed: try them in a disposable project first.
- Corrected from the official docs: the source's last test command is `curl -v https://INTERNAL_IP/myproxy`, where `INTERNAL_IP` is "the internal IP address of the virtual machine (VM) where the target service is running" (the `httpbin` VM). That request goes to the target VM directly, not through Apigee, so it does not show that Apigee reaches the backend over the Shared VPC. The page uses the VM's address as the proxy's target URL, as the source's "use its private RFC1918 IP address as the target URL for your Apigee API proxies" says, and calls the environment group hostname, the endpoint that the provisioning script's test call (`https://10-111-111-111.nip.io/hello-world`) reaches. The source says the call returns `Hello, Guest!`; that response was not confirmed for an `httpbin` target and is not repeated here.
- Adapted from the official docs: the source creates the proxy (its step 4) before it looks up the VM's internal IP (step 5). The page looks up the IP first, because the proxy's target URL uses it. The target URL field wording is quoted from https://docs.cloud.google.com/apigee/docs/api-platform/develop/ui-create-proxy (retrieved 2026-11-30), and the `http://` scheme in `http://INTERNAL_IP` is an example; the source gives no scheme.
- The test `httpbin` image and the `nip.io` hostname are test fixtures from the source, not production settings.
- The source also shows the architecture diagrams and example `list-usable` output.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/shared-vpcs (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Shared VPC and VPC peering are owned by `gcp-networking`; Compute Engine by `gcp-compute`.

## Related

- [northbound-networking-psc.md](./northbound-networking-psc.md)
- [vpc-sc.md](./vpc-sc.md)
