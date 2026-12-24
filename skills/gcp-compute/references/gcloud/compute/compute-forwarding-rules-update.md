---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/forwarding-rules/update
---

# gcloud compute forwarding-rules update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute forwarding-rules update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`NAME --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute forwarding-rules update - update a Compute Engine forwarding
        rule

SYNOPSIS
    gcloud compute forwarding-rules update NAME [--allow-global-access]
        [--allow-psc-global-access]
        [--external-managed-backend-bucket-migration-testing-percentage=EXTERNAL_MANAGED_BACKEND_BUCKET_MIGRATION_TESTING_PERCENTAGE]
        [--load-balancing-scheme=LOAD_BALANCING_SCHEME]
        [--metadata-filter=[filter-labels=FILTER-LABELS],
          [filter-match-criteria=FILTER-MATCH-CRITERIA]]
        [--source-ip-ranges=SOURCE_IP_RANGE,[...]]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-external-managed-backend-bucket-migration-state
          | --external-managed-backend-bucket-migration-state=EXTERNAL_MANAGED_BACKEND_BUCKET_MIGRATION_STATE]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute forwarding-rules update updates global access for a Compute
    Engine forwarding rule.

EXAMPLES
    To update the forwarding rule to allow global access, run:

        $ gcloud compute forwarding-rules update example-fr \
            --allow-global-access --region=us-central1 \
            --project=PROJECT_ID

    To add/update labels k0 and k1 and remove labels with key k3, run:

        $ gcloud compute forwarding-rules update example-fr \
            --region=us-central1 --update-labels=k0=value1,k1=value2 \
            --remove-labels=k3 \
            --project=PROJECT_ID

    Labels can be used to identify the forwarding rule and to filter them as in

        $ gcloud compute forwarding-rules list --filter='labels.k1:value2' \
            --project=PROJECT_ID

    To list existing labels, run:

        $ gcloud compute forwarding-rules describe example-fr \
            --format="default(labels)" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the forwarding rule to operate on.

FLAGS
     --allow-global-access
        If True, then clients from all regions can access this internal
        forwarding rule. This can only be specified for forwarding rules with
        the LOAD_BALANCING_SCHEME set to INTERNAL or INTERNAL_MANAGED. For
        forwarding rules of type INTERNAL, the target must be either a backend
        service or a target instance.

     --allow-psc-global-access
        If specified, clients from all regions can access this Private Service
        Connect forwarding rule. This can only be specified if the forwarding
        rule's target is a service attachment (--target-service-attachment).

     --external-managed-backend-bucket-migration-testing-percentage=EXTERNAL_MANAGED_BACKEND_BUCKET_MIGRATION_TESTING_PERCENTAGE
        Determines the fraction of requests that should be processed by the
        Global external Application Load Balancer.

        The value of this field must be in the range [0, 100].

     --load-balancing-scheme=LOAD_BALANCING_SCHEME
        Only for the Global external Application Load Balancer migration.

        The value of this field must be EXTERNAL or EXTERNAL_MANAGED.

        LOAD_BALANCING_SCHEME must be one of: EXTERNAL, EXTERNAL_MANAGED.

     --metadata-filter=[filter-labels=FILTER-LABELS],[filter-match-criteria=FILTER-MATCH-CRITERIA]
        Opaque filter criteria used by load balancer to restrict routing
        configuration to a limited set of xDS compliant clients.

         filter-match-criteria
            Specifies how individual filter label matches contribute toward the
            overall metadata filter match. Supported values are MATCH_ANY and
            MATCH_ALL.

         filter-labels
            A list of label/value pairs that must match labels in the provided
            metadata based on filter-match-criteria, e.g.,
            {'key1':'val1','key2':'val2'}.

            Can be specified multiple times for multiple metadata filters.

     --source-ip-ranges=SOURCE_IP_RANGE,[...]
        List of comma-separated IP addresses or IP ranges. If set, this
        forwarding rule only forwards traffic when the packet's source IP
        address matches one of the IP ranges set here.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --clear-external-managed-backend-bucket-migration-state
          Clear current state of an external managed backend bucket migration
          for the forwarding rule. When specified, this parameter takes no
          additional value and resets any ongoing migration progress, allowing
          the transition to an external managed backend bucket to be safely
          aborted or restarted.

          Example: $ gcloud compute forwarding-rules update FORWARDING_RULE_NAME
          --global --clear-external-managed-backend-bucket-migration-state
          --project=PROJECT_ID

       --external-managed-backend-bucket-migration-state=EXTERNAL_MANAGED_BACKEND_BUCKET_MIGRATION_STATE
          Specifies the migration state. Possible values are PREPARE,
          TEST_BY_PERCENTAGE, and TEST_ALL_TRAFFIC.

          To begin the migration from EXTERNAL to EXTERNAL_MANAGED, the state
          must be changed to PREPARE. The state must be changed to
          TEST_ALL_TRAFFIC before the loadBalancingScheme can be changed to
          EXTERNAL_MANAGED. Optionally, the TEST_BY_PERCENTAGE state can be
          used to migrate traffic to backend buckets attached to this
          forwarding rule by percentage using the
          --external-managed-backend-bucket-migration-testing-percentage flag.

          EXTERNAL_MANAGED_BACKEND_BUCKET_MIGRATION_STATE must be one of:
          PREPARE, TEST_BY_PERCENTAGE, TEST_ALL_TRAFFIC.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud compute forwarding-rules update NAME --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud compute forwarding-rules update NAME --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

     At most one of these can be specified:

       --global
          If set, the forwarding rule is global.

       --region=REGION
          Region of the forwarding rule to operate on. If not specified, you
          might be prompted to select a region (interactive mode only).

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

        $ gcloud alpha compute forwarding-rules update

        $ gcloud beta compute forwarding-rules update
```

### gcloud beta compute forwarding-rules update

```text
NAME
    gcloud beta compute forwarding-rules update - update a Compute Engine
        forwarding rule

SYNOPSIS
    gcloud beta compute forwarding-rules update NAME [--allow-global-access]
        [--allow-psc-global-access]
        [--external-managed-backend-bucket-migration-testing-percentage=EXTERNAL_MANAGED_BACKEND_BUCKET_MIGRATION_TESTING_PERCENTAGE]
        [--load-balancing-scheme=LOAD_BALANCING_SCHEME]
        [--metadata-filter=[filter-labels=FILTER-LABELS],
          [filter-match-criteria=FILTER-MATCH-CRITERIA]]
        [--source-ip-ranges=SOURCE_IP_RANGE,[...]]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-external-managed-backend-bucket-migration-state
          | --external-managed-backend-bucket-migration-state=EXTERNAL_MANAGED_BACKEND_BUCKET_MIGRATION_STATE]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute forwarding-rules update

```text
NAME
    gcloud alpha compute forwarding-rules update - update a Compute Engine
        forwarding rule

SYNOPSIS
    gcloud alpha compute forwarding-rules update NAME [--allow-global-access]
        [--allow-psc-global-access]
        [--external-managed-backend-bucket-migration-testing-percentage=EXTERNAL_MANAGED_BACKEND_BUCKET_MIGRATION_TESTING_PERCENTAGE]
        [--load-balancing-scheme=LOAD_BALANCING_SCHEME]
        [--metadata-filter=[filter-labels=FILTER-LABELS],
          [filter-match-criteria=FILTER-MATCH-CRITERIA]]
        [--network-tier=NETWORK_TIER]
        [--source-ip-ranges=SOURCE_IP_RANGE,[...]]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-external-managed-backend-bucket-migration-state
          | --external-managed-backend-bucket-migration-state=EXTERNAL_MANAGED_BACKEND_BUCKET_MIGRATION_STATE]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute forwarding-rules update` | `NAME` | POSITIONAL ARGUMENTS | Name of the forwarding rule to operate on. |
| `gcloud compute forwarding-rules update` | `--allow-global-access` | FLAGS | If True, then clients from all regions can access this internal forwarding rule. |
| `gcloud compute forwarding-rules update` | `--allow-psc-global-access` | FLAGS | If specified, clients from all regions can access this Private Service Connect forwarding rule. |
| `gcloud compute forwarding-rules update` | `--external-managed-backend-bucket-migration-testing-percentage=EXTERNAL_MANAGED_BACKEND_BUCKET_MIGRATION_TESTING_PERCENTAGE` | FLAGS | Determines the fraction of requests that should be processed by the Global external Application Load Balancer. |
| `gcloud compute forwarding-rules update` | `--load-balancing-scheme=LOAD_BALANCING_SCHEME` | FLAGS | Only for the Global external Application Load Balancer migration. |
| `gcloud compute forwarding-rules update` | `--metadata-filter=[filter-labels=FILTER-LABELS],[filter-match-criteria=FILTER-MATCH-CRITERIA]` | FLAGS | Opaque filter criteria used by load balancer to restrict routing configuration to a limited set of xDS compliant clients. |
| `gcloud compute forwarding-rules update` | `--source-ip-ranges=SOURCE_IP_RANGE,[...]` | FLAGS | List of comma-separated IP addresses or IP ranges. |
| `gcloud compute forwarding-rules update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud compute forwarding-rules update` | `--clear-external-managed-backend-bucket-migration-state` | FLAGS | Clear current state of an external managed backend bucket migration for the forwarding rule. |
| `gcloud compute forwarding-rules update` | `--external-managed-backend-bucket-migration-state=EXTERNAL_MANAGED_BACKEND_BUCKET_MIGRATION_STATE` | FLAGS | Specifies the migration state. |
| `gcloud compute forwarding-rules update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud compute forwarding-rules update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud compute forwarding-rules update` | `--global` | FLAGS | If set, the forwarding rule is global. |
| `gcloud compute forwarding-rules update` | `--region=REGION` | FLAGS | Region of the forwarding rule to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud compute forwarding-rules update` (added: `NAME --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Adapted (not in the official docs): the examples inside the flag descriptions that change resources also use `--project=PROJECT_ID`, and placeholders for existing resources; replace them with your values.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/forwarding-rules/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
