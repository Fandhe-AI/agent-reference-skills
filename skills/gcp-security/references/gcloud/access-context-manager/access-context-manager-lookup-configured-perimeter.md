---
source: https://docs.cloud.google.com/sdk/gcloud/reference/access-context-manager/lookup-configured-perimeter
---

# gcloud access-context-manager lookup-configured-perimeter

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud access-context-manager lookup-configured-perimeter

Adapted (not in the official docs): in this help text, the `lookup-configured-perimeter` example does not add `--project`, because the target of an Access Context Manager command is set by the access policy or organization, not by the project; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud access-context-manager lookup-configured-perimeter - look up the
        configured VPC Service Controls service perimeter for a resource

SYNOPSIS
    gcloud access-context-manager lookup-configured-perimeter
        --resource=RESOURCE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Looks up the configured VPC Service Controls service perimeter (both
    enforced and dry-run) that applies to the specified project or folder based
    on resource hierarchy ancestry.

EXAMPLES
    To look up the configured perimeter for a project with number 1234567890:

        $ gcloud access-context-manager lookup-configured-perimeter \
            --resource=projects/1234567890

    To look up the configured perimeter for a folder with number 9876543210:

        $ gcloud access-context-manager lookup-configured-perimeter \
            --resource=folders/9876543210

REQUIRED FLAGS
     --resource=RESOURCE
        The resource to look up effective service perimeters for. Format:
        projects/{project_number} or folders/{folder_number}.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha access-context-manager lookup-configured-perimeter

        $ gcloud beta access-context-manager lookup-configured-perimeter
```

### gcloud beta access-context-manager lookup-configured-perimeter

```text
NAME
    gcloud beta access-context-manager lookup-configured-perimeter - look up
        the configured VPC Service Controls service perimeter for a resource

SYNOPSIS
    gcloud beta access-context-manager lookup-configured-perimeter
        --resource=RESOURCE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-context-manager lookup-configured-perimeter

```text
NAME
    gcloud alpha access-context-manager lookup-configured-perimeter - look up
        the configured VPC Service Controls service perimeter for a resource

SYNOPSIS
    gcloud alpha access-context-manager lookup-configured-perimeter
        --resource=RESOURCE [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud access-context-manager lookup-configured-perimeter` | `--resource=RESOURCE` | REQUIRED FLAGS | The resource to look up effective service perimeters for. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `lookup-configured-perimeter` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here do not add `--project`: an Access Context Manager resource belongs to an access policy or an organization, so `--project` does not select the target (a short ID resolves through `--policy`, `--organization`, or the `access_context_manager/policy` / `access_context_manager/organization` property, which can name a different organization than the one you mean; pass the policy or organization explicitly, or a full resource name). Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same access policy, organization and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/access-context-manager/lookup-configured-perimeter (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
