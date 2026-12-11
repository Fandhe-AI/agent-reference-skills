---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/add-iam-policy-binding
---

# gcloud iam service-accounts add-iam-policy-binding

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam service-accounts add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples add `--project=PROJECT_ID`, the project that owns the account (Notes), use placeholders for principals on real email domains and use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam service-accounts add-iam-policy-binding - add an IAM policy
        binding to an IAM service account

SYNOPSIS
    gcloud iam service-accounts add-iam-policy-binding SERVICE_ACCOUNT
        --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add an IAM policy binding to an IAM service account. A binding consists of
    at least one member, a role, and an optional condition. Adding a binding to
    a service account grants the specified member the specified role on the
    service account.

    When managing IAM roles, you can treat a service account either as a
    resource or as an identity. This command adds an IAM policy binding to a
    service account resource. There are other gcloud commands to manage IAM
    policies for other types of resources. For example, to manage IAM policies
    on a project, use the $ gcloud projects commands.

    If the service account does not exist, this command returns a
    PERMISSION_DENIED error.

EXAMPLES
    To add an IAM policy binding for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' on a service account with identifier
    'my-iam-account@my-project.iam.gserviceaccount.com', run:

        $ gcloud iam service-accounts add-iam-policy-binding \
            my-iam-account@my-project.iam.gserviceaccount.com \
            --member='user:PRINCIPAL_EMAIL' --role='ROLE_ID' \
            --project=PROJECT_ID

    To add an IAM policy binding for the role of 'ROLE_ID' to the service
    account 'SERVICE_ACCOUNT_EMAIL', run:

        $ gcloud iam service-accounts add-iam-policy-binding \
            SERVICE_ACCOUNT_EMAIL \
            --member='serviceAccount:SERVICE_ACCOUNT_EMAIL' \
            --role='ROLE_ID' \
            --project=PROJECT_ID

    To add an IAM policy binding for the role of 'ROLE_ID' for all
    authenticated users on a service account with identifier
    'my-iam-account@my-project.iam.gserviceaccount.com', run:

        $ gcloud iam service-accounts add-iam-policy-binding \
            my-iam-account@my-project.iam.gserviceaccount.com \
            --member='allAuthenticatedUsers' --role='ROLE_ID' \
            --project=PROJECT_ID

    To add an IAM policy binding which expires at the end of the year 2018 for
    the role of 'roles/iam.serviceAccountAdmin' and the user
    'PRINCIPAL_EMAIL' on a service account with identifier
    'my-iam-account@my-project.iam.gserviceaccount.com', run:

        $ gcloud iam service-accounts add-iam-policy-binding \
            my-iam-account@my-project.iam.gserviceaccount.com \
            --member='user:PRINCIPAL_EMAIL' \
            --role='roles/iam.serviceAccountAdmin' \
            --condition='expression=request.time <
         timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31' \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     ServiceAccount resource - The service account to which the IAM policy
     binding is being added. Note that the user, group or service account in
     the --member flag is being granted access to this service account. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument service_account on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE_ACCOUNT
          ID of the serviceAccount or fully qualified identifier for the
          serviceAccount.

          To set the service_account attribute:
          + provide the argument service_account on the command line.

REQUIRED FLAGS
     --member=PRINCIPAL
        The principal to add the binding for. Should be of the form
        user|group|serviceAccount:email or domain:domain.

        Examples: user:test-user@example.com, group:admins@example.com,
        serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com, or
        domain:example.com.

        Some resources also accept the following special values:
        * allUsers - Special identifier that represents anyone who is on the
          internet, with or without a Google account.
        * allAuthenticatedUsers - Special identifier that represents anyone
          who is authenticated with a Google account or a service account.

     --role=ROLE
        Role name to assign to the principal. The role name is the complete
        path of a predefined role, such as roles/logging.viewer, or the role ID
        for a custom role, such as
        organizations/{ORGANIZATION_ID}/roles/logging.viewer.

OPTIONAL FLAGS
     At most one of these can be specified:

       --condition=[KEY=VALUE,...]
          A condition to include in the binding. When the condition is
          explicitly specified as None (--condition=None), a binding without a
          condition is added. When the condition is specified and is not None,
          --role cannot be a basic role. Basic roles are roles/editor,
          roles/owner, and roles/viewer. For more on conditions, refer to the
          conditions overview guide:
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
    This command uses the iam/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    These variants are also available:

        $ gcloud alpha iam service-accounts add-iam-policy-binding

        $ gcloud beta iam service-accounts add-iam-policy-binding
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud iam service-accounts add-iam-policy-binding my-iam-account@my-project.iam.gserviceaccount.com \
    --member='user:PRINCIPAL_EMAIL' \
    --role='roles/iam.serviceAccountAdmin' \
    --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31' \
    --project=PROJECT_ID
```

### gcloud beta iam service-accounts add-iam-policy-binding

```text
NAME
    gcloud beta iam service-accounts add-iam-policy-binding - add an IAM policy
        binding to an IAM service account

SYNOPSIS
    gcloud beta iam service-accounts add-iam-policy-binding SERVICE_ACCOUNT
        --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam service-accounts add-iam-policy-binding

```text
NAME
    gcloud alpha iam service-accounts add-iam-policy-binding - add an IAM
        policy binding to an IAM service account

SYNOPSIS
    gcloud alpha iam service-accounts add-iam-policy-binding SERVICE_ACCOUNT
        --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam service-accounts add-iam-policy-binding` | `SERVICE_ACCOUNT` | POSITIONAL ARGUMENTS | ID of the serviceAccount or fully qualified identifier for the serviceAccount. |
| `gcloud iam service-accounts add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud iam service-accounts add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud iam service-accounts add-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | A condition to include in the binding. |
| `gcloud iam service-accounts add-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` examples in `gcloud help` pass the account without `--project`; the examples here add `--project=PROJECT_ID`. In the POSITIONAL ARGUMENTS above, the project attribute is set by `--project` (or the `core/project` property) when `SERVICE_ACCOUNT` is not a fully specified name, so `--project=PROJECT_ID` must be the project that owns the account. Check the account itself (for example with `describe`) before changing its policy.
- Role ID: `gcloud help` writes `roles/editor` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, `test-proj1@example.domain.com`, addresses on real email domains rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com`, `SERVICE_ACCOUNT_EMAIL` for `test-proj1@example.domain.com` (replace it with the principal you have approval to change).
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/add-iam-policy-binding (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
