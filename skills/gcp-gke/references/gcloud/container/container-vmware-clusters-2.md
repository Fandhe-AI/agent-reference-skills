---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/vmware/clusters
---

# gcloud container vmware clusters (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus the EXAMPLES of one read-only command on a split page that has no GA command (see Notes; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha container vmware clusters delete

```text
NAME
    gcloud alpha container vmware clusters delete - delete an Anthos cluster on
        VMware

SYNOPSIS
    gcloud alpha container vmware clusters delete
        (CLUSTER : --location=LOCATION) [--allow-missing] [--async] [--force]
        [--ignore-errors] [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha container vmware clusters delete CLUSTER_ID \
    --location=LOCATION \
    --project=PROJECT_ID
```

### gcloud alpha container vmware clusters describe

```text
NAME
    gcloud alpha container vmware clusters describe - describe an Anthos
        cluster on VMware

SYNOPSIS
    gcloud alpha container vmware clusters describe
        (CLUSTER : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud alpha container vmware clusters describe CLUSTER_ID \
    --location=LOCATION \
    --project=PROJECT_ID
```

### gcloud alpha container vmware clusters enroll

```text
NAME
    gcloud alpha container vmware clusters enroll - enroll an Anthos cluster on
        VMware

SYNOPSIS
    gcloud alpha container vmware clusters enroll
        (CLUSTER : --location=LOCATION)
        (--admin-cluster-membership=ADMIN_CLUSTER_MEMBERSHIP
          : --admin-cluster-membership-location=ADMIN_CLUSTER_MEMBERSHIP_LOCATION --admin-cluster-membership-project=ADMIN_CLUSTER_MEMBERSHIP_PROJECT)
        [--async] [--local-name=LOCAL_NAME] [--validate-only]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha container vmware clusters enroll CLUSTER_ID \
    --location=LOCATION \
    --admin-cluster-membership=ADMIN_CLUSTER_MEMBERSHIP \
    --admin-cluster-membership-location=ADMIN_CLUSTER_MEMBERSHIP_LOCATION \
    --admin-cluster-membership-project=ADMIN_CLUSTER_MEMBERSHIP_PROJECT \
    --project=PROJECT_ID
```

### gcloud alpha container vmware clusters list

```text
NAME
    gcloud alpha container vmware clusters list - list Anthos clusters on
        VMware

SYNOPSIS
    gcloud alpha container vmware clusters list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To lists all clusters managed in location us-west1, run:

        $ gcloud alpha container vmware clusters list --location=us-west1
```

### gcloud alpha container vmware clusters query-version-config

```text
NAME
    gcloud alpha container vmware clusters query-version-config - query
        versions for creating or upgrading an Anthos on VMware user cluster

SYNOPSIS
    gcloud alpha container vmware clusters query-version-config
        [--location=LOCATION]
        [--cluster=CLUSTER
          | [--admin-cluster-membership=ADMIN_CLUSTER_MEMBERSHIP
          : --admin-cluster-membership-location=ADMIN_CLUSTER_MEMBERSHIP_LOCATION; default="global" --admin-cluster-membership-project=ADMIN_CLUSTER_MEMBERSHIP_PROJECT]]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud alpha container vmware clusters query-version-config \
    --project=PROJECT_ID
```

### gcloud alpha container vmware clusters update

```text
NAME
    gcloud alpha container vmware clusters update - update an Anthos cluster on
        VMware

SYNOPSIS
    gcloud alpha container vmware clusters update
        (CLUSTER : --location=LOCATION) [--admin-users=ADMIN_USERS] [--async]
        [--description=DESCRIPTION]
        [--metal-lb-config-address-pools=[addresses=ADDRESSES],
          [avoid-buggy-ips=AVOID-BUGGY-IPS],
          [manual-assign=MANUAL-ASSIGN],[pool=POOL]]
        [--static-ip-config-ip-blocks=[gateway=GATEWAY],
          [ips=IPS],[netmask=NETMASK]]
        [--upgrade-policy=[control-plane-only=CONTROL-PLANE-ONLY]]
        [--validate-only] [--version=VERSION]
        [--add-annotations=[KEY1=VALUE1,KEY2=VALUE2,...]
          | --remove-annotations=[KEY1,KEY2,...]]
        [--cpus=CPUS --memory=MEMORY --disable-auto-resize
          | --enable-auto-resize] [--disable-aag-config | --enable-aag-config]
        [--disable-auto-repair | --enable-auto-repair]
        [--disable-vsphere-csi | --enable-vsphere-csi] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; it also passes `--admin-users=ADMIN_USERS`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha container vmware clusters update CLUSTER_ID \
    --location=LOCATION \
    --admin-users=ADMIN_USERS \
    --project=PROJECT_ID
```

### gcloud alpha container vmware clusters upgrade

```text
NAME
    gcloud alpha container vmware clusters upgrade - centrally upgrade an
        Anthos cluster on VMware

SYNOPSIS
    gcloud alpha container vmware clusters upgrade
        (CLUSTER : --location=LOCATION) --version=VERSION
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha container vmware clusters upgrade CLUSTER_ID \
    --location=LOCATION \
    --version=VERSION \
    --project=PROJECT_ID
```

## Notes

- Adapted from the official docs: the help of `gcloud alpha container vmware clusters delete` / `gcloud alpha container vmware clusters describe` / `gcloud alpha container vmware clusters enroll` / `gcloud alpha container vmware clusters query-version-config` / `gcloud alpha container vmware clusters update` / `gcloud alpha container vmware clusters upgrade` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud alpha container vmware clusters delete` / `gcloud alpha container vmware clusters enroll` / `gcloud alpha container vmware clusters update` / `gcloud alpha container vmware clusters upgrade`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change. The minimal example of `gcloud alpha container vmware clusters update` also passes `--admin-users=ADMIN_USERS`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; use the update flags on this page for other fields.
- The alpha / beta commands on this page have GA versions; the help text and EXAMPLES of the GA commands are on [container-vmware-clusters-1.md](./container-vmware-clusters-1.md).
- So that this split page has a code example, the EXAMPLES of `gcloud alpha container vmware clusters list` (a read-only command) are verbatim from `gcloud alpha container vmware clusters list --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01); the other alpha / beta commands on this page show NAME and SYNOPSIS only.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command on this page; the EXAMPLES of `gcloud alpha container vmware clusters list` come from its `--help` (see the line on the split page above). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/vmware/clusters (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
