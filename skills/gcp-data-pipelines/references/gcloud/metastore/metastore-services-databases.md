---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/metastore/services/databases
---

# gcloud metastore services databases

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta metastore services databases add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, name the existing resources with placeholders (`DATABASE_ID`), also in their descriptions and add `--location=LOCATION`, `--service=SERVICE`, which the SYNOPSIS requires with the short ID (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta metastore services databases add-iam-policy-binding - add an
        IAM policy binding to a database

SYNOPSIS
    gcloud beta metastore services databases add-iam-policy-binding
        (DATABASE : --location=LOCATION --service=SERVICE) --member=PRINCIPAL
        --role=ROLE [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To add an IAM policy binding for the role of
    'roles/metastore.metadataOwner' for the user 'PRINCIPAL_EMAIL', run:

        $ gcloud beta metastore services databases add-iam-policy-binding \
            DATABASE_ID --member='user:PRINCIPAL_EMAIL' \
            --role='roles/metastore.metadataOwner' \
            --project=PROJECT_ID \
            --location=LOCATION \
            --service=SERVICE

    See https://cloud.google.com/dataproc-metastore/docs/iam-and-access-control
    for details of policy role and member types.
```

### gcloud beta metastore services databases get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and add `--location=LOCATION`, `--service=SERVICE`, which the SYNOPSIS requires with the short ID (Notes); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATABASE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta metastore services databases get-iam-policy - get the IAM
        policy for the database

SYNOPSIS
    gcloud beta metastore services databases get-iam-policy
        (DATABASE : --location=LOCATION --service=SERVICE)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To print the IAM policy for a given database, run:

        $ gcloud beta metastore services databases get-iam-policy DATABASE_ID \
            --project=PROJECT_ID \
            --location=LOCATION \
            --service=SERVICE
```

### gcloud beta metastore services databases remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, name the existing resources with placeholders (`DATABASE_ID`), also in their descriptions and add `--location=LOCATION`, `--service=SERVICE`, which the SYNOPSIS requires with the short ID (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta metastore services databases remove-iam-policy-binding - remove
        an IAM policy binding from a database

SYNOPSIS
    gcloud beta metastore services databases remove-iam-policy-binding
        (DATABASE : --location=LOCATION --service=SERVICE) --member=PRINCIPAL
        --role=ROLE [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To remove an IAM policy binding for the role of
    'roles/metastore.metadataOwner' for the user 'PRINCIPAL_EMAIL', run:

        $ gcloud beta metastore services databases \
            remove-iam-policy-binding DATABASE_ID \
            --member='user:PRINCIPAL_EMAIL' \
            --role='roles/metastore.metadataOwner' \
            --project=PROJECT_ID \
            --location=LOCATION \
            --service=SERVICE

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.
```

### gcloud beta metastore services databases set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta metastore services databases set-iam-policy - set the IAM
        policy for a database

SYNOPSIS
    gcloud beta metastore services databases set-iam-policy
        (DATABASE : --location=LOCATION --service=SERVICE) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud beta metastore services databases get-iam-policy DATABASE_ID \
    --project=PROJECT_ID \
    --location=LOCATION \
    --service=SERVICE
```

### gcloud beta metastore services databases tables add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, name the existing resources with placeholders (`TABLE_ID`), also in their descriptions and add `--database=DATABASE`, `--location=LOCATION`, `--service=SERVICE`, which the SYNOPSIS requires with the short ID (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta metastore services databases tables add-iam-policy-binding -
        add an IAM policy binding to a table

SYNOPSIS
    gcloud beta metastore services databases tables add-iam-policy-binding
        (TABLE : --database=DATABASE --location=LOCATION --service=SERVICE)
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To add an IAM policy binding for the role of
    'roles/metastore.metadataOwner' for the user 'PRINCIPAL_EMAIL', run:

        $ gcloud beta metastore services databases tables \
            add-iam-policy-binding TABLE_ID \
            --member='user:PRINCIPAL_EMAIL' \
            --role='roles/metastore.metadataOwner' \
            --project=PROJECT_ID \
            --database=DATABASE \
            --location=LOCATION \
            --service=SERVICE

    See https://cloud.google.com/dataproc-metastore/docs/iam-and-access-control
    for details of policy role and member types.
```

### gcloud beta metastore services databases tables get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and add `--database=DATABASE`, `--location=LOCATION`, `--service=SERVICE`, which the SYNOPSIS requires with the short ID (Notes); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TABLE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta metastore services databases tables get-iam-policy - get the
        IAM policy for the table

SYNOPSIS
    gcloud beta metastore services databases tables get-iam-policy
        (TABLE : --database=DATABASE --location=LOCATION --service=SERVICE)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To print the IAM policy for a given table, run:

        $ gcloud beta metastore services databases tables get-iam-policy \
            TABLE_ID \
            --project=PROJECT_ID \
            --database=DATABASE \
            --location=LOCATION \
            --service=SERVICE
```

### gcloud beta metastore services databases tables remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, name the existing resources with placeholders (`TABLE_ID`), also in their descriptions and add `--database=DATABASE`, `--location=LOCATION`, `--service=SERVICE`, which the SYNOPSIS requires with the short ID (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta metastore services databases tables remove-iam-policy-binding -
        remove an IAM policy binding from a table

SYNOPSIS
    gcloud beta metastore services databases tables remove-iam-policy-binding
        (TABLE : --database=DATABASE --location=LOCATION --service=SERVICE)
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To remove an IAM policy binding for the role of
    'roles/metastore.metadataOwner' for the user 'PRINCIPAL_EMAIL', run:

        $ gcloud beta metastore services databases tables \
            remove-iam-policy-binding TABLE_ID \
            --member='user:PRINCIPAL_EMAIL' \
            --role='roles/metastore.metadataOwner' \
            --project=PROJECT_ID \
            --database=DATABASE \
            --location=LOCATION \
            --service=SERVICE

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.
```

### gcloud beta metastore services databases tables set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta metastore services databases tables set-iam-policy - set the
        IAM policy for a table

SYNOPSIS
    gcloud beta metastore services databases tables set-iam-policy
        (TABLE : --database=DATABASE --location=LOCATION --service=SERVICE)
        POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud beta metastore services databases tables get-iam-policy TABLE_ID \
    --project=PROJECT_ID \
    --database=DATABASE \
    --location=LOCATION \
    --service=SERVICE
```

### gcloud alpha metastore services databases add-iam-policy-binding

```text
NAME
    gcloud alpha metastore services databases add-iam-policy-binding - add an
        IAM policy binding to a database

SYNOPSIS
    gcloud alpha metastore services databases add-iam-policy-binding
        (DATABASE : --location=LOCATION --service=SERVICE) --member=PRINCIPAL
        --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services databases get-iam-policy

```text
NAME
    gcloud alpha metastore services databases get-iam-policy - get the IAM
        policy for the database

SYNOPSIS
    gcloud alpha metastore services databases get-iam-policy
        (DATABASE : --location=LOCATION --service=SERVICE)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services databases remove-iam-policy-binding

```text
NAME
    gcloud alpha metastore services databases remove-iam-policy-binding -
        remove an IAM policy binding from a database

SYNOPSIS
    gcloud alpha metastore services databases remove-iam-policy-binding
        (DATABASE : --location=LOCATION --service=SERVICE) --member=PRINCIPAL
        --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services databases set-iam-policy

```text
NAME
    gcloud alpha metastore services databases set-iam-policy - set the IAM
        policy for a database

SYNOPSIS
    gcloud alpha metastore services databases set-iam-policy
        (DATABASE : --location=LOCATION --service=SERVICE) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services databases tables add-iam-policy-binding

```text
NAME
    gcloud alpha metastore services databases tables add-iam-policy-binding -
        add an IAM policy binding to a table

SYNOPSIS
    gcloud alpha metastore services databases tables add-iam-policy-binding
        (TABLE : --database=DATABASE --location=LOCATION --service=SERVICE)
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services databases tables get-iam-policy

```text
NAME
    gcloud alpha metastore services databases tables get-iam-policy - get the
        IAM policy for the table

SYNOPSIS
    gcloud alpha metastore services databases tables get-iam-policy
        (TABLE : --database=DATABASE --location=LOCATION --service=SERVICE)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services databases tables remove-iam-policy-binding

```text
NAME
    gcloud alpha metastore services databases tables remove-iam-policy-binding
        - remove an IAM policy binding from a table

SYNOPSIS
    gcloud alpha metastore services databases tables remove-iam-policy-binding
        (TABLE : --database=DATABASE --location=LOCATION --service=SERVICE)
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services databases tables set-iam-policy

```text
NAME
    gcloud alpha metastore services databases tables set-iam-policy - set the
        IAM policy for a table

SYNOPSIS
    gcloud alpha metastore services databases tables set-iam-policy
        (TABLE : --database=DATABASE --location=LOCATION --service=SERVICE)
        POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta metastore services databases add-iam-policy-binding` | `DATABASE` | POSITIONAL ARGUMENTS | ID of the database or fully qualified identifier for the database. |
| `gcloud beta metastore services databases add-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud beta metastore services databases add-iam-policy-binding` | `--service=SERVICE` | POSITIONAL ARGUMENTS | The identifier of the Dataproc Metastore service |
| `gcloud beta metastore services databases add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud beta metastore services databases add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud beta metastore services databases get-iam-policy` | `DATABASE` | POSITIONAL ARGUMENTS | ID of the database or fully qualified identifier for the database. |
| `gcloud beta metastore services databases get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud beta metastore services databases get-iam-policy` | `--service=SERVICE` | POSITIONAL ARGUMENTS | The identifier of the Dataproc Metastore service |
| `gcloud beta metastore services databases get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta metastore services databases get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta metastore services databases get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta metastore services databases get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta metastore services databases remove-iam-policy-binding` | `DATABASE` | POSITIONAL ARGUMENTS | ID of the database or fully qualified identifier for the database. |
| `gcloud beta metastore services databases remove-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud beta metastore services databases remove-iam-policy-binding` | `--service=SERVICE` | POSITIONAL ARGUMENTS | The identifier of the Dataproc Metastore service |
| `gcloud beta metastore services databases remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud beta metastore services databases remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud beta metastore services databases set-iam-policy` | `DATABASE` | POSITIONAL ARGUMENTS | ID of the database or fully qualified identifier for the database. |
| `gcloud beta metastore services databases set-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud beta metastore services databases set-iam-policy` | `--service=SERVICE` | POSITIONAL ARGUMENTS | The identifier of the Dataproc Metastore service |
| `gcloud beta metastore services databases set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud beta metastore services databases tables add-iam-policy-binding` | `TABLE` | POSITIONAL ARGUMENTS | ID of the table or fully qualified identifier for the table. |
| `gcloud beta metastore services databases tables add-iam-policy-binding` | `--database=DATABASE` | POSITIONAL ARGUMENTS | The identifier of the database under Dataproc Metastore services. |
| `gcloud beta metastore services databases tables add-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud beta metastore services databases tables add-iam-policy-binding` | `--service=SERVICE` | POSITIONAL ARGUMENTS | The identifier of the Dataproc Metastore service |
| `gcloud beta metastore services databases tables add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud beta metastore services databases tables add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud beta metastore services databases tables get-iam-policy` | `TABLE` | POSITIONAL ARGUMENTS | ID of the table or fully qualified identifier for the table. |
| `gcloud beta metastore services databases tables get-iam-policy` | `--database=DATABASE` | POSITIONAL ARGUMENTS | The identifier of the database under Dataproc Metastore services. |
| `gcloud beta metastore services databases tables get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud beta metastore services databases tables get-iam-policy` | `--service=SERVICE` | POSITIONAL ARGUMENTS | The identifier of the Dataproc Metastore service |
| `gcloud beta metastore services databases tables get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta metastore services databases tables get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta metastore services databases tables get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta metastore services databases tables get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta metastore services databases tables remove-iam-policy-binding` | `TABLE` | POSITIONAL ARGUMENTS | ID of the table or fully qualified identifier for the table. |
| `gcloud beta metastore services databases tables remove-iam-policy-binding` | `--database=DATABASE` | POSITIONAL ARGUMENTS | The identifier of the database under Dataproc Metastore services. |
| `gcloud beta metastore services databases tables remove-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud beta metastore services databases tables remove-iam-policy-binding` | `--service=SERVICE` | POSITIONAL ARGUMENTS | The identifier of the Dataproc Metastore service |
| `gcloud beta metastore services databases tables remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud beta metastore services databases tables remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud beta metastore services databases tables set-iam-policy` | `TABLE` | POSITIONAL ARGUMENTS | ID of the table or fully qualified identifier for the table. |
| `gcloud beta metastore services databases tables set-iam-policy` | `--database=DATABASE` | POSITIONAL ARGUMENTS | The identifier of the database under Dataproc Metastore services. |
| `gcloud beta metastore services databases tables set-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud beta metastore services databases tables set-iam-policy` | `--service=SERVICE` | POSITIONAL ARGUMENTS | The identifier of the Dataproc Metastore service |
| `gcloud beta metastore services databases tables set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`DATABASE_ID`, `TABLE_ID`), also in their descriptions.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs (IAM policy examples): the `gcloud beta metastore services databases add-iam-policy-binding` / `gcloud beta metastore services databases get-iam-policy` / `gcloud beta metastore services databases remove-iam-policy-binding` / `gcloud beta metastore services databases tables add-iam-policy-binding` / `gcloud beta metastore services databases tables get-iam-policy` / `gcloud beta metastore services databases tables remove-iam-policy-binding` examples name the resource by a short ID and omit `--database` / `--location` / `--service`, which the SYNOPSIS requires with it (the "To set the ... attribute" list of the help gives only a fully specified name, the flag or a property, and no default); these examples here add `--database=DATABASE`, `--location=LOCATION`, `--service=SERVICE` (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28), except the examples marked Adapted (see the Corrected and Removed lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/metastore/services/databases (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
