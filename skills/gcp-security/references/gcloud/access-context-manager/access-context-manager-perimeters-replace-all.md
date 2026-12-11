---
source: https://docs.cloud.google.com/sdk/gcloud/reference/access-context-manager/perimeters/replace-all
---

# gcloud access-context-manager perimeters replace-all

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud access-context-manager perimeters replace-all

Adapted (not in the official docs): in this help text, the `replace-all` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud access-context-manager perimeters replace-all - replace all existing
        service perimeters

SYNOPSIS
    gcloud access-context-manager perimeters replace-all [POLICY]
        --source-file=SOURCE_FILE [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Replace all existing service perimeter in specified access policy with
    service perimeters specified in a file.

EXAMPLES
    To replace all perimeters within a policy, using etag:

        $ gcloud access-context-manager perimeters replace-all \
            my-policy-number \
            --source-file=path-to-file-containing-all-replacement-service-perimeters.yaml --etag=optional-latest-etag-of-policy \
            --project=PROJECT_ID

    To replace all perimeters within a policy, without using etag:

        $ gcloud access-context-manager perimeters replace-all \
            my-policy-number \
            --source-file=path-to-file-containing-all-replacement-service-perimeters.yaml \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Policy resource - The access policy that contains the perimeters you want
     to replace. This represents a Cloud resource.

     [POLICY]
        ID of the policy or fully qualified identifier for the policy.

        To set the policy attribute:
        * provide the argument policy on the command line;
        * set the property access_context_manager/policy;
        * automatically, if the current account belongs to an organization
          with exactly one access policy..

REQUIRED FLAGS
     --source-file=SOURCE_FILE
        Path to a file containing a list of service perimeters.

        An service perimeter file is a YAML-formatted list of service
        perimeters, which are YAML objects representing a Condition as
        described in the API reference. For example:

            - name: my_perimeter
              title: My Perimeter
              description: Perimeter for foo.
              perimeterType: PERIMETER_TYPE_REGULAR
              status:
                resources:
                - projects/0123456789
                accessLevels:
                - accessPolicies/my_policy/accessLevels/my_level
                restrictedServices:
                - storage.googleapis.com

        For more information about the alpha version, see:
        https://cloud.google.com/access-context-manager/docs/reference/rest/v1alpha/accessPolicies.servicePerimeters
        For other versions, see:
        https://cloud.google.com/access-context-manager/docs/reference/rest/v1/accessPolicies.servicePerimeters

OPTIONAL FLAGS
     --etag=ETAG
        An etag which specifies the version of the Access Policy. Only etags
        that represent the latest version of the Access Policy will be
        accepted.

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

        $ gcloud alpha access-context-manager perimeters replace-all

        $ gcloud beta access-context-manager perimeters replace-all
```

### gcloud beta access-context-manager perimeters replace-all

```text
NAME
    gcloud beta access-context-manager perimeters replace-all - replace all
        existing service perimeters

SYNOPSIS
    gcloud beta access-context-manager perimeters replace-all [POLICY]
        --source-file=SOURCE_FILE [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-context-manager perimeters replace-all

```text
NAME
    gcloud alpha access-context-manager perimeters replace-all - replace all
        existing service perimeters

SYNOPSIS
    gcloud alpha access-context-manager perimeters replace-all [POLICY]
        --source-file=SOURCE_FILE [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud access-context-manager perimeters replace-all` | `[POLICY]` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud access-context-manager perimeters replace-all` | `--source-file=SOURCE_FILE` | REQUIRED FLAGS | Path to a file containing a list of service perimeters. |
| `gcloud access-context-manager perimeters replace-all` | `--etag=ETAG` | OPTIONAL FLAGS | An etag which specifies the version of the Access Policy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `replace-all` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/access-context-manager/perimeters/replace-all (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
