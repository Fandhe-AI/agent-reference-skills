---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/network-firewall-policies/create
---

# gcloud compute network-firewall-policies create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute network-firewall-policies create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute network-firewall-policies create - create a Compute Engine
        Network firewall policy

SYNOPSIS
    gcloud compute network-firewall-policies create FIREWALL_POLICY
        [--description=DESCRIPTION] [--policy-type=POLICY_TYPE]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute network-firewall-policies create is used to create network
    firewall policies. A network firewall policy is a set of rules that
    controls access to various resources.

EXAMPLES
    To create a global network firewall policy named my-policy under project
    with ID PROJECT_ID, run:

        $ gcloud compute network-firewall-policies create my-policy \
            --project=PROJECT_ID --global

    To create a regional network firewall policy named my-region-policy under
    project with ID PROJECT_ID, in region my-region, run:

        $ gcloud compute network-firewall-policies create my-region-policy \
            --project=PROJECT_ID --region=my-region

POSITIONAL ARGUMENTS
     FIREWALL_POLICY
        Name or fully qualified URI of the network firewall policy to create.
        This identifier must be a single string referencing the policy
        resource, rather than a file path or serialized configuration object.

FLAGS
     --description=DESCRIPTION
        An optional, textual description for the network firewall policy.

     --policy-type=POLICY_TYPE
        Classification type of the network firewall policy, specified as a
        string enum (such as VPC_POLICY for standard Virtual Private Cloud
        environments or RDMA_ROCE_POLICY for RDMA over Converged Ethernet
        workloads). This flag requires a single keyword and does not accept
        lists, maps, or configuration files. POLICY_TYPE must be one of:
        VPC_POLICY, RDMA_ROCE_POLICY, ULL_POLICY.

     At most one of these can be specified:

       --global
          If set, the firewall policy is global.

       --region=REGION
          Region of the firewall policy to create. Overrides the default
          compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute network-firewall-policies create

        $ gcloud beta compute network-firewall-policies create
```

### gcloud beta compute network-firewall-policies create

```text
NAME
    gcloud beta compute network-firewall-policies create - create a Compute
        Engine Network firewall policy

SYNOPSIS
    gcloud beta compute network-firewall-policies create FIREWALL_POLICY
        [--description=DESCRIPTION] [--policy-type=POLICY_TYPE]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-firewall-policies create

```text
NAME
    gcloud alpha compute network-firewall-policies create - create a Compute
        Engine Network firewall policy

SYNOPSIS
    gcloud alpha compute network-firewall-policies create FIREWALL_POLICY
        [--description=DESCRIPTION] [--policy-type=POLICY_TYPE]
        [--security-profile-fallback-action=SECURITY_PROFILE_FALLBACK_ACTION]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute network-firewall-policies create` | `FIREWALL_POLICY` | POSITIONAL ARGUMENTS | Name or fully qualified URI of the network firewall policy to create. |
| `gcloud compute network-firewall-policies create` | `--description=DESCRIPTION` | FLAGS | An optional, textual description for the network firewall policy. |
| `gcloud compute network-firewall-policies create` | `--policy-type=POLICY_TYPE` | FLAGS | Classification type of the network firewall policy, specified as a string enum (such as VPC\_POLICY for standard Virtual Private Cloud environments or RDMA\_ROCE\_POLICY for RDMA over Converged Ethernet workloads). |
| `gcloud compute network-firewall-policies create` | `--global` | FLAGS | If set, the firewall policy is global. |
| `gcloud compute network-firewall-policies create` | `--region=REGION` | FLAGS | Region of the firewall policy to create. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/network-firewall-policies/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
