---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/fault-testing/validations
---

# gcloud fault-testing validations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha fault-testing validations create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha fault-testing validations create - create a validation

SYNOPSIS
    gcloud alpha fault-testing validations create
        (VALIDATION : --location=LOCATION)
        (--cloud-sql-failover-instance=CLOUD_SQL_FAILOVER_INSTANCE
          | --gce-fail-compute-instances=[GCE_FAIL_COMPUTE_INSTANCES,...]
          | --gce-fail-compute-location=GCE_FAIL_COMPUTE_LOCATION
          | --gce-fail-compute-secure-tag-value=GCE_FAIL_COMPUTE_SECURE_TAG_VALUE | [--gce-fail-compute-mig-instance-group-manager=GCE_FAIL_COMPUTE_MIG_INSTANCE_GROUP_MANAGER : --gce-fail-compute-mig-location=GCE_FAIL_COMPUTE_MIG_LOCATION] | [--l7-lb-http-fault-forwarding-rule=L7_LB_HTTP_FAULT_FORWARDING_RULE : --l7-lb-http-fault-backend-service=L7_LB_HTTP_FAULT_BACKEND_SERVICE --l7-lb-http-fault-abort-percentage=L7_LB_HTTP_FAULT_ABORT_PERCENTAGE --l7-lb-http-fault-abort-status-code=L7_LB_HTTP_FAULT_ABORT_STATUS_CODE | --l7-lb-http-fault-delay=L7_LB_HTTP_FAULT_DELAY --l7-lb-http-fault-delay-percentage=L7_LB_HTTP_FAULT_DELAY_PERCENTAGE])
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a validation test-validation-id in location asia-east1 using
    Cloud SQL failover instance test-cloud-sql-instance in project PROJECT_ID
    run:

        $ gcloud alpha fault-testing validations create test-validation-id \
            --location=asia-east1 \
            --cloud-sql-failover-instance="projects/PROJECT_ID/instances/test-cloud-sql-instance" \
            --project=PROJECT_ID
```

### gcloud alpha fault-testing validations delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha fault-testing validations delete - delete a validation

SYNOPSIS
    gcloud alpha fault-testing validations delete
        (VALIDATION : --location=LOCATION) [--force] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a validation test-validation-id in location asia-east1 run:

        $ gcloud alpha fault-testing validations delete test-validation-id \
            --location=asia-east1 --force \
            --project=PROJECT_ID
```

### gcloud alpha fault-testing validations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha fault-testing validations describe - describe a validation

SYNOPSIS
    gcloud alpha fault-testing validations describe
        (VALIDATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a validation test-validation-id in location asia-east1 run:

        $ gcloud alpha fault-testing validations describe \
            test-validation-id --location=asia-east1 \
            --project=PROJECT_ID
```

### gcloud alpha fault-testing validations list

```text
NAME
    gcloud alpha fault-testing validations list - list validations

SYNOPSIS
    gcloud alpha fault-testing validations list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all validations in location asia-east1 run:

        $ gcloud alpha fault-testing validations list --location=asia-east1
```

### gcloud alpha fault-testing validations validation-resources describe

Adapted (not in the official docs): in the EXAMPLES of this help text, the `describe` example adds the arguments that the SYNOPSIS requires (`VALIDATION_RESOURCE --validation=VALIDATION --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha fault-testing validations validation-resources describe -
        describe validationResources

SYNOPSIS
    gcloud alpha fault-testing validations validation-resources describe
        (VALIDATION_RESOURCE : --location=LOCATION --validation=VALIDATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the validationResource, run:

        $ gcloud alpha fault-testing validations validation-resources describe VALIDATION_RESOURCE --validation=VALIDATION --location=LOCATION --project=PROJECT_ID
```

### gcloud alpha fault-testing validations validation-resources list

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha fault-testing validations validation-resources list` example adds the arguments that the SYNOPSIS requires (`--validation=VALIDATION --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha fault-testing validations validation-resources list - list
        validationResources

SYNOPSIS
    gcloud alpha fault-testing validations validation-resources list
        (--validation=VALIDATION : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all validationResources, run:

        $ gcloud alpha fault-testing validations validation-resources list --validation=VALIDATION --location=LOCATION --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha fault-testing validations create` | `VALIDATION` | POSITIONAL ARGUMENTS | ID of the validation or fully qualified identifier for the validation. |
| `gcloud alpha fault-testing validations create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the validation resource. |
| `gcloud alpha fault-testing validations create` | `--cloud-sql-failover-instance=CLOUD_SQL_FAILOVER_INSTANCE` | REQUIRED FLAGS | The identifying name of the Cloud SQL instance to fail over. |
| `gcloud alpha fault-testing validations create` | `--gce-fail-compute-instances=[GCE_FAIL_COMPUTE_INSTANCES,...]` | REQUIRED FLAGS | Specifies instances by name. |
| `gcloud alpha fault-testing validations create` | `--gce-fail-compute-location=GCE_FAIL_COMPUTE_LOCATION` | REQUIRED FLAGS | Specifies that an entire zone or region should be affected. |
| `gcloud alpha fault-testing validations create` | `--gce-fail-compute-secure-tag-value=GCE_FAIL_COMPUTE_SECURE_TAG_VALUE` | REQUIRED FLAGS | Specifies a group of non-MIG (Managed Instance Group) instances by secure tag. |
| `gcloud alpha fault-testing validations create` | `--gce-fail-compute-mig-instance-group-manager=GCE_FAIL_COMPUTE_MIG_INSTANCE_GROUP_MANAGER` | REQUIRED FLAGS | Specifies the manager of a managed instance group. |
| `gcloud alpha fault-testing validations create` | `--gce-fail-compute-mig-location=GCE_FAIL_COMPUTE_MIG_LOCATION` | REQUIRED FLAGS | Optionally specify a zone location to further restrict a regional MIG. |
| `gcloud alpha fault-testing validations create` | `--l7-lb-http-fault-forwarding-rule=L7_LB_HTTP_FAULT_FORWARDING_RULE` | REQUIRED FLAGS | The identifying name of the forwarding rule resource where the faults will be injected. |
| `gcloud alpha fault-testing validations create` | `--l7-lb-http-fault-backend-service=L7_LB_HTTP_FAULT_BACKEND_SERVICE` | REQUIRED FLAGS | Optional identifying name of the backend service to inject faults into. |
| `gcloud alpha fault-testing validations create` | `--l7-lb-http-fault-abort-percentage=L7_LB_HTTP_FAULT_ABORT_PERCENTAGE` | REQUIRED FLAGS | Percentage of requests to abort, in the range 0 to 100, inclusive. |
| `gcloud alpha fault-testing validations create` | `--l7-lb-http-fault-abort-status-code=L7_LB_HTTP_FAULT_ABORT_STATUS_CODE` | REQUIRED FLAGS | HTTP status code to return. |
| `gcloud alpha fault-testing validations create` | `--l7-lb-http-fault-delay=L7_LB_HTTP_FAULT_DELAY` | REQUIRED FLAGS | Delay duration. |
| `gcloud alpha fault-testing validations create` | `--l7-lb-http-fault-delay-percentage=L7_LB_HTTP_FAULT_DELAY_PERCENTAGE` | REQUIRED FLAGS | Percentage of requests to delay, in the range 0 to 100, inclusive. |
| `gcloud alpha fault-testing validations create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Notes or details about the Validation dry run. |
| `gcloud alpha fault-testing validations create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | A human-readable name of the Validation dry run. |
| `gcloud alpha fault-testing validations delete` | `VALIDATION` | POSITIONAL ARGUMENTS | ID of the validation or fully qualified identifier for the validation. |
| `gcloud alpha fault-testing validations delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the validation resource. |
| `gcloud alpha fault-testing validations delete` | `--force` | FLAGS | Should always be set to true. |
| `gcloud alpha fault-testing validations describe` | `VALIDATION` | POSITIONAL ARGUMENTS | ID of the validation or fully qualified identifier for the validation. |
| `gcloud alpha fault-testing validations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the validation resource. |
| `gcloud alpha fault-testing validations list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha fault-testing validations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha fault-testing validations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha fault-testing validations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha fault-testing validations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha fault-testing validations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha fault-testing validations validation-resources describe` | `VALIDATION_RESOURCE` | POSITIONAL ARGUMENTS | ID of the validationResource or fully qualified identifier for the validationResource. |
| `gcloud alpha fault-testing validations validation-resources describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the validationResource resource. |
| `gcloud alpha fault-testing validations validation-resources describe` | `--validation=VALIDATION` | POSITIONAL ARGUMENTS | The validation id of the validationResource resource. |
| `gcloud alpha fault-testing validations validation-resources list` | `--validation=VALIDATION` | REQUIRED FLAGS | ID of the validation or fully qualified identifier for the validation. |
| `gcloud alpha fault-testing validations validation-resources list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the validation resource. |
| `gcloud alpha fault-testing validations validation-resources list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha fault-testing validations validation-resources list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha fault-testing validations validation-resources list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha fault-testing validations validation-resources list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha fault-testing validations validation-resources list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Corrected from the official docs: the `gcloud alpha fault-testing validations validation-resources list` example in `gcloud alpha fault-testing validations validation-resources list --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`--validation=VALIDATION --location=LOCATION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs: the `gcloud alpha fault-testing validations validation-resources describe` example in `gcloud alpha fault-testing validations validation-resources describe --help` gives only the command name; the example adds the arguments the SYNOPSIS requires (`VALIDATION_RESOURCE`, `--validation`, `--location`) and `--project=PROJECT_ID` (retrieved 2026-11-14).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/fault-testing/validations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
