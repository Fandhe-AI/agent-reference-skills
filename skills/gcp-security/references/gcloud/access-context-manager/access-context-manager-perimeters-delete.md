---
source: https://docs.cloud.google.com/sdk/gcloud/reference/access-context-manager/perimeters/delete
---

# gcloud access-context-manager perimeters delete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud access-context-manager perimeters delete

```text
NAME
    gcloud access-context-manager perimeters delete - delete a service
        perimeter

SYNOPSIS
    gcloud access-context-manager perimeters delete
        (PERIMETER : --policy=POLICY) [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a service perimeter in a given access policy.

POSITIONAL ARGUMENTS
     Perimeter resource - The service perimeter you want to delete. The
     arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       PERIMETER
          ID of the perimeter or fully qualified identifier for the perimeter.

          To set the perimeter attribute:
          + provide the argument perimeter on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --policy=POLICY
          The ID of the access policy.

          To set the policy attribute:
          + provide the argument perimeter on the command line with a fully
            specified name;
          + provide the argument --policy on the command line;
          + set the property access_context_manager/policy;
          + automatically, if the current account belongs to an organization
            with exactly one access policy..

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the accesscontextmanager/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/access-context-manager/docs/reference/rest/

NOTES
    These variants are also available:

        $ gcloud alpha access-context-manager perimeters delete

        $ gcloud beta access-context-manager perimeters delete
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID` (a placeholder; `--project` does not select the target, see Notes); check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud access-context-manager perimeters delete PERIMETER_ID \
    --policy=POLICY \
    --project=PROJECT_ID
```

### gcloud beta access-context-manager perimeters delete

```text
NAME
    gcloud beta access-context-manager perimeters delete - delete a service
        perimeter

SYNOPSIS
    gcloud beta access-context-manager perimeters delete
        (PERIMETER : --policy=POLICY) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-context-manager perimeters delete

```text
NAME
    gcloud alpha access-context-manager perimeters delete - delete a service
        perimeter

SYNOPSIS
    gcloud alpha access-context-manager perimeters delete
        (PERIMETER : --policy=POLICY) [--async] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud access-context-manager perimeters delete` | `PERIMETER` | POSITIONAL ARGUMENTS | ID of the perimeter or fully qualified identifier for the perimeter. |
| `gcloud access-context-manager perimeters delete` | `--policy=POLICY` | POSITIONAL ARGUMENTS | The ID of the access policy. |
| `gcloud access-context-manager perimeters delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud access-context-manager perimeters delete` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. In Access Context Manager `--project` does not select the target: the target is set by the access policy (`--policy`, or the `access_context_manager/policy` property) and the perimeter ID, so give the full resource name (`accessPolicies/POLICY_ID/servicePerimeters/PERIMETER_ID`) or the explicit `--policy`. Before running `gcloud access-context-manager perimeters delete`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same policy or organization and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/access-context-manager/perimeters/delete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
