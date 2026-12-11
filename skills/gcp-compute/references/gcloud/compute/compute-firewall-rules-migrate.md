---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/firewall-rules/migrate
---

# gcloud compute firewall-rules migrate

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta compute firewall-rules migrate

Adapted (not in the official docs): in this help text, the `migrate` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute firewall-rules migrate - create a new Network Firewall
        Policy and move all customer defined firewall rules there

SYNOPSIS
    gcloud beta compute firewall-rules migrate --source-network=SOURCE_NETWORK
        (--bind-tags-to-instances | --export-exclusion-patterns
          | --export-tag-mapping
          | --target-firewall-policy=TARGET_FIREWALL_POLICY)
        [--exclusion-patterns-file=EXCLUSION_PATTERNS_FILE]
        [--export-terraform-script] [--force]
        [--skip-migrate-target-service-accounts-to-tags]
        [--tag-mapping-file=TAG_MAPPING_FILE]
        [--terraform-script-output-file=TERRAFORM_SCRIPT_OUTPUT_FILE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To execute the migration for VPC Network 'my-network' which stores the
    result in 'my-policy' Network Firewall Policy, run:

        $ gcloud beta compute firewall-rules migrate \
            --source-network=my-network --target-firewall-policy=my-policy \
            --project=PROJECT_ID
```

### gcloud alpha compute firewall-rules migrate

```text
NAME
    gcloud alpha compute firewall-rules migrate - create a new Network Firewall
        Policy and move all customer defined firewall rules there

SYNOPSIS
    gcloud alpha compute firewall-rules migrate --source-network=SOURCE_NETWORK
        (--bind-tags-to-instances | --export-exclusion-patterns
          | --export-tag-mapping
          | --target-firewall-policy=TARGET_FIREWALL_POLICY)
        [--exclusion-patterns-file=EXCLUSION_PATTERNS_FILE]
        [--export-terraform-script] [--force]
        [--skip-migrate-target-service-accounts-to-tags]
        [--tag-mapping-file=TAG_MAPPING_FILE]
        [--terraform-script-output-file=TERRAFORM_SCRIPT_OUTPUT_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta compute firewall-rules migrate` | `--source-network=SOURCE_NETWORK` | REQUIRED FLAGS | The VPC Network for which the migration should be performed. |
| `gcloud beta compute firewall-rules migrate` | `--bind-tags-to-instances` | REQUIRED FLAGS | If set, migration tool will bind secure tags to the instances with the network tags which match secure tags from the tag mapping file. |
| `gcloud beta compute firewall-rules migrate` | `--export-exclusion-patterns` | REQUIRED FLAGS | If set, migration tool will dump list of regexes used to filter VPC Firewall out of migration. |
| `gcloud beta compute firewall-rules migrate` | `--export-tag-mapping` | REQUIRED FLAGS | If set, migration tool will inspect all VPC Firewalls attached to SOURCE\_NETWORK, collect all source and target tags, and store them in TAG\_MAPPING\_FILE. |
| `gcloud beta compute firewall-rules migrate` | `--target-firewall-policy=TARGET_FIREWALL_POLICY` | REQUIRED FLAGS | Name of the new Network Firewall Policy used to store the migration result. |
| `gcloud beta compute firewall-rules migrate` | `--exclusion-patterns-file=EXCLUSION_PATTERNS_FILE` | OPTIONAL FLAGS | Path to a file with exclusion patterns used for VPC Firewall filtering. |
| `gcloud beta compute firewall-rules migrate` | `--export-terraform-script` | OPTIONAL FLAGS | If set, migration tool will output a terraform script to create a Firewall Policy with migrated rules. |
| `gcloud beta compute firewall-rules migrate` | `--force` | OPTIONAL FLAGS | If set, migration will succeed even if the tool detects that original rule evaluation order cannot be preserved. |
| `gcloud beta compute firewall-rules migrate` | `--skip-migrate-target-service-accounts-to-tags` | OPTIONAL FLAGS | If set, migration will keep target service accounts as they are and will not try to replace them with secure tags. |
| `gcloud beta compute firewall-rules migrate` | `--tag-mapping-file=TAG_MAPPING_FILE` | OPTIONAL FLAGS | Path to a JSON file with legacy tags and service accounts to secure tags mapping. |
| `gcloud beta compute firewall-rules migrate` | `--terraform-script-output-file=TERRAFORM_SCRIPT_OUTPUT_FILE` | OPTIONAL FLAGS | Path to a file where to store generated Terraform script. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `migrate` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/firewall-rules/migrate (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
