---
source: https://docs.cloud.google.com/sdk/gcloud/reference/bigtable/instances/tables/remove-iam-policy-binding
---

# gcloud bigtable instances tables remove-iam-policy-binding

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud bigtable instances tables remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes) and name the existing resources with placeholders (`TABLE_ID`, `INSTANCE_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable instances tables remove-iam-policy-binding - remove an IAM
        policy binding from a Cloud Bigtable table

SYNOPSIS
    gcloud bigtable instances tables remove-iam-policy-binding
        (TABLE : --instance=INSTANCE) --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove an IAM policy binding from a Cloud Bigtable table. One binding
    consists of a member, a role, and an optional condition.

EXAMPLES
    To remove an IAM policy binding for the role of ROLE_ID for the user
    PRINCIPAL_EMAIL with table TABLE_ID in instance INSTANCE_ID, run:

        $ gcloud bigtable instances tables remove-iam-policy-binding \
            TABLE_ID --instance=INSTANCE_ID \
            --member=`user:PRINCIPAL_EMAIL` --role=`ROLE_ID` \
            --project=PROJECT_ID

    To remove an IAM policy binding which expires at the end of the year 2019
    for the role of roles/bigtable.admin and the user PRINCIPAL_EMAIL with
    table TABLE_ID in instance INSTANCE_ID, run:

        $ gcloud bigtable instances tables remove-iam-policy-binding \
            TABLE_ID --instance=INSTANCE_ID \
            --member=`user:PRINCIPAL_EMAIL` \
            --role=`roles/bigtable.admin` \
            --condition=`expression=request.time < \
            timestamp("2020-01-01T00:00:00Z"),title=expires_end_of_2019,description=Expires at midnight on 2019-12-31` \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Table resource - Cloud Bigtable table to remove the IAM policy binding
     from. The arguments in this group can be used to specify the attributes of
     this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument table on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TABLE
          ID of the table or fully qualified identifier for the table.

          To set the table attribute:
          + provide the argument table on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          Name of the Bigtable instance.

          To set the instance attribute:
          + provide the argument table on the command line with a fully
            specified name;
          + provide the argument --instance on the command line.

REQUIRED FLAGS
     --member=PRINCIPAL
        The principal to remove the binding for. Should be of the form
        user|group|serviceAccount:email or domain:domain.

        Examples: user:test-user@example.com, group:admins@example.com,
        serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com, or
        domain:example.com.

        Deleted principals have an additional deleted: prefix and a ?uid=UID
        suffix, where UID is a unique identifier for the principal. Example:
        deleted:user:test-user@example.com?uid=123456789012345678901.

        Some resources also accept the following special values:
        * allUsers - Special identifier that represents anyone who is on the
          internet, with or without a Google account.
        * allAuthenticatedUsers - Special identifier that represents anyone
          who is authenticated with a Google account or a service account.

     --role=ROLE
        The role to remove the principal from.

OPTIONAL FLAGS
     At most one of these can be specified:

       --all
          Remove all bindings with this role and principal, irrespective of any
          conditions.

       --condition=[KEY=VALUE,...]
          The condition of the binding that you want to remove. When the
          condition is explicitly specified as None (--condition=None), a
          binding without a condition is removed. Otherwise, only a binding
          with a condition that exactly matches the specified condition
          (including the optional description) is removed. For more on
          conditions, refer to the conditions overview guide:
          https://cloud.google.com/iam/docs/conditions-overview

          When using the --condition flag, include the following key-value
          pairs:

           expression
              (Required) Condition expression that evaluates to True or False.
              This uses a subset of Common Expression Language syntax.

              If the condition expression includes a comma, use a different
              delimiter to separate the key-value pairs. Specify the delimiter
              before listing the key-value pairs. For example, to specify a
              colon (:) as the delimiter, do the following:
              --condition=^:^title=TITLE:expression=EXPRESSION. For more
              information, see
              https://cloud.google.com/sdk/gcloud/reference/topic/escaping.

           title
              (Required) A short string describing the purpose of the
              expression.

           description
              (Optional) Additional description for the expression.

       --condition-from-file=PATH_TO_FILE
          Path to a local JSON or YAML file that defines the condition. To see
          available fields, see the help for --condition. Use a full or
          relative path to a local file containing the value of condition.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the bigtableadmin/v2 API. The full documentation for this
    API can be found at: https://cloud.google.com/bigtable/

NOTES
    These variants are also available:

        $ gcloud alpha bigtable instances tables remove-iam-policy-binding

        $ gcloud beta bigtable instances tables remove-iam-policy-binding
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud bigtable instances tables remove-iam-policy-binding TABLE_ID \
    --instance='INSTANCE_ID' \
    --member='user:PRINCIPAL_EMAIL' \
    --role='ROLE_ID' \
    --project=PROJECT_ID

gcloud bigtable instances tables remove-iam-policy-binding TABLE_ID \
    --instance='INSTANCE_ID' \
    --member='user:PRINCIPAL_EMAIL' \
    --role='roles/bigtable.admin' \
    --condition='expression=request.time < timestamp("2020-01-01T00:00:00Z"),title=expires_end_of_2019,description=Expires at midnight on 2019-12-31' \
    --project=PROJECT_ID
```

### gcloud beta bigtable instances tables remove-iam-policy-binding

```text
NAME
    gcloud beta bigtable instances tables remove-iam-policy-binding - remove an
        IAM policy binding from a Cloud Bigtable table

SYNOPSIS
    gcloud beta bigtable instances tables remove-iam-policy-binding
        (TABLE : --instance=INSTANCE) --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable instances tables remove-iam-policy-binding

```text
NAME
    gcloud alpha bigtable instances tables remove-iam-policy-binding - remove
        an IAM policy binding from a Cloud Bigtable table

SYNOPSIS
    gcloud alpha bigtable instances tables remove-iam-policy-binding
        (TABLE : --instance=INSTANCE) --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud bigtable instances tables remove-iam-policy-binding` | `TABLE` | POSITIONAL ARGUMENTS | ID of the table or fully qualified identifier for the table. |
| `gcloud bigtable instances tables remove-iam-policy-binding` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | Name of the Bigtable instance. |
| `gcloud bigtable instances tables remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud bigtable instances tables remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud bigtable instances tables remove-iam-policy-binding` | `--all` | OPTIONAL FLAGS | Remove all bindings with this role and principal, irrespective of any conditions. |
| `gcloud bigtable instances tables remove-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | The condition of the binding that you want to remove. |
| `gcloud bigtable instances tables remove-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`TABLE_ID`, `INSTANCE_ID`), also in their descriptions.
- Role ID: `gcloud help` writes `roles/editor` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example wraps flag values in backticks (for example `` --instance=`my-instance` ``), which the shell runs as command substitutions; the runnable form passes the values in single quotes.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/bigtable/instances/tables/remove-iam-policy-binding (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
