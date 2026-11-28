---
source: https://docs.cloud.google.com/livestream/docs/how-to/vpc/configure-private-services-access
---

# Configure private services access for the Live Stream API

Private services access is a private connection between your Google Cloud VPC network and Google-managed or third-party services, letting VM instances in the VPC use internal IP addresses without exposing traffic to the public internet. This page adapts the general process (https://docs.cloud.google.com/vpc/docs/configure-private-services-access) to the Live Stream API: enable Service Networking, allocate a named IP range, create the private connection, and optionally enable VPC Service Controls and on-premises access.

## Signature / Usage

Prerequisites: an existing VPC network, and a properly configured project per the Live Stream API Before you begin page (https://docs.cloud.google.com/livestream/docs/how-to/before-you-begin). Install the Google Cloud CLI and run `gcloud components update` if it was installed previously.

### Enable the Service Networking API

```bash
gcloud services enable servicenetworking.googleapis.com
```

### Allocate a named IP range (address and prefix length)

Replace `RESERVED_RANGE_NAME` (such as `my-allocated-range`), `DESCRIPTION` (such as `allocated for my-service`) and `VPC_NETWORK` (such as `my-vpc-network`).

Adapted (not in the official docs): `--prefix-length=13` is changed to `--prefix-length=17`, because the same source page says that to allocate the CIDR block 192.168.0.0/17 you specify `192.168.0.0` for the address and `17` for the prefix length.

```bash
gcloud compute addresses create RESERVED_RANGE_NAME \
    --global \
    --purpose=VPC_PEERING \
    --addresses=192.168.0.0 \
    --prefix-length=17 \
    --description="DESCRIPTION" \
    --network=VPC_NETWORK
```

### Allocate a range with only a prefix length

Google Cloud picks an unused range in the VPC network.

```bash
gcloud compute addresses create RESERVED_RANGE_NAME \
    --global \
    --purpose=VPC_PEERING \
    --prefix-length=13 \
    --description="DESCRIPTION" \
    --network=VPC_NETWORK
```

Expected output:

```text
Created [https://www.googleapis.com/compute/v1/projects/PROJECT_ID/global/addresses/RESERVED_RANGE_NAME].
```

### Create the private connection

`PROJECT_ID` is the project that contains the VPC network. This creates a long-running operation.

```bash
gcloud services vpc-peerings connect \
    --service=servicenetworking.googleapis.com \
    --ranges=RESERVED_RANGE_NAME \
    --network=VPC_NETWORK \
    --project=PROJECT_ID
```

If the command does not succeed, check the operation status with the `OPERATION_ID` it returned:

```bash
gcloud services vpc-peerings operations describe \
  --name=operations/OPERATION_ID
```

### (Optional) Enable VPC Service Controls

```bash
gcloud services vpc-peerings enable-vpc-service-controls \
    --service=servicenetworking.googleapis.com \
    --network=VPC_NETWORK
```

### (Optional) On-premises access

Add the SRT / RTMP IP address as a custom route advertisement on your Cloud Router, then update the Service Networking VPC peering to export custom routes (see https://docs.cloud.google.com/vpc/docs/configure-private-services-access#on-prem).

## Options / Props

### Recommended allocated block size

| Number of regions | Value for the `prefix-length` flag |
|---|---|
| 1 | 17 |
| 2 | 16 |
| 3-4 | 15 |
| 5-8 | 14 |
| 9-16 | 13 |

## Notes

- The Live Stream API requires the allocation of a CIDR/17 block per region; if you are planning to use the Live Stream API in multiple regions, allocate a larger block (see the block-size table).
- Corrected from the official docs: the address-and-prefix example writes `--addresses=192.168.0.0 \` followed by `--prefix-length=13 \`, while the prose of the same page says "to allocate the CIDR block 192.168.0.0/17, specify `192.168.0.0` for the address and `17` for the prefix length". With prefix length 13 the block 192.168.0.0/13 spans 192.168.0.0 to 192.175.255.255, beyond 192.168.0.0/16 (the RFC 1918 private block).
- Source inconsistency: the prefix-length-only example says it selects an unused IP address range with a 17-bit prefix length, but the command uses `--prefix-length=13`. It is copied as the source writes it; 13 is the block-size table's value for 9-16 regions.
- Required role: Compute Engine Network Admin (`roles/compute.networkAdmin`) on the Google Cloud project in which the VPC network resides; the required permissions are also available through custom roles or other predefined roles.
- You can specify more than one allocated range when you create a private connection (for example if a range has been exhausted); the service uses IP addresses from all provided ranges in the order specified.
- Once the connection exists, set the pool's peered network as described in [configure-private-pool.md](./configure-private-pool.md).
- Creating the private connection and allocating address ranges changes your VPC network; try it in a disposable project first.
- VPC Service Controls is covered by `gcp-security`.
- The source also shows PowerShell and cmd.exe variants (line continuation with backtick or `^`), omitted here.
- Source: https://docs.cloud.google.com/livestream/docs/how-to/vpc/configure-private-services-access (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [configure-private-pool.md](./configure-private-pool.md)
