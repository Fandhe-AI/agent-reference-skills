---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/networks/subnets/expand-ip-range
---

# gcloud compute networks subnets expand-ip-range

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute networks subnets expand-ip-range

Adapted (not in the official docs): in this help text, the `expand-ip-range` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute networks subnets expand-ip-range - expand the IP range of a
        Compute Engine subnetwork

SYNOPSIS
    gcloud compute networks subnets expand-ip-range NAME
        --prefix-length=PREFIX_LENGTH [--region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute networks subnets expand-ip-range expands the IP range of a
    VPC subnetwork.

    For more information about expanding a subnet, see Expanding a primary IP
    range (https://cloud.google.com/vpc/docs/using-vpc#expand-subnet).

    This command doesn't work for secondary subnets or for subnets that are
    used exclusively for load balancer proxies. For more information, see
    Proxy-only subnets for load balancers
    (https://cloud.google.com/load-balancing/docs/l7-internal/proxy-only-subnets).

EXAMPLES
    To expand the IP range of SUBNET to /16, run:

        $ gcloud compute networks subnets expand-ip-range SUBNET \
            --region=us-central1 --prefix-length=16 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the subnetwork to operate on.

REQUIRED FLAGS
     --prefix-length=PREFIX_LENGTH
        The new prefix length of the subnet. It must be smaller than the
        original and in the private address space 10.0.0.0/8, 172.16.0.0/12 or
        192.168.0.0/16 defined in RFC 1918.

OPTIONAL FLAGS
     --region=REGION
        Region of the subnetwork to operate on. If not specified, you might be
        prompted to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute networks subnets expand-ip-range

        $ gcloud beta compute networks subnets expand-ip-range
```

### gcloud beta compute networks subnets expand-ip-range

```text
NAME
    gcloud beta compute networks subnets expand-ip-range - expand the IP range
        of a Compute Engine subnetwork

SYNOPSIS
    gcloud beta compute networks subnets expand-ip-range NAME
        --prefix-length=PREFIX_LENGTH [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute networks subnets expand-ip-range

```text
NAME
    gcloud alpha compute networks subnets expand-ip-range - expand the IP range
        of a Compute Engine subnetwork

SYNOPSIS
    gcloud alpha compute networks subnets expand-ip-range NAME
        --prefix-length=PREFIX_LENGTH [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `expand-ip-range` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/networks/subnets/expand-ip-range (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
