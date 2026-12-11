---
source: https://docs.cloud.google.com/sdk/gcloud/reference/active-directory/domains/update
---

# gcloud active-directory domains update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud active-directory domains update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`DOMAIN --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud active-directory domains update - update a Managed Microsoft AD
        domain

SYNOPSIS
    gcloud active-directory domains update DOMAIN [--async]
        [--enable-audit-logs] [--update-labels=[KEY=VALUE,...]]
        [--add-authorized-networks=[AUTH_NET1, AUTH_NET2, ...,...]
          | --remove-authorized-networks=[AUTH_NET1, AUTH_NET2, ...,...]]
        [--add-region=ADD_REGION | --remove-region=REMOVE_REGION]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the metadata and/or configuration parameters of a managed Microsoft
    AD domain.

    This command can fail for the following reasons:
      o The AD domain specified does not exist.
      o The active account does not have permission to update the given AD
        domain.

EXAMPLES
    The following command updates an AD domain with the name my-domain.com to
    add the two labels, env and service and to add a provisioned region
    us-west1:

        $ gcloud active-directory domains update my-domain.com \
            --update-labels=env=test,service=foo --add-region=us-west1 \
            --project=PROJECT_ID

    This peers the domain my-domain.com to the network NETWORK_ID.

        $ gcloud active-directory domains update my-domain.com \
            --add-authorized-networks=projects/PROJECT_ID/global/networks/NETWORK_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Domain resource - Name of the Managed Microsoft AD domain you want to
     update. This represents a Cloud resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument domain on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DOMAIN
          ID of the domain or fully qualified identifier for the domain.

          To set the domain attribute:
          + provide the argument domain on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --enable-audit-logs
        If specified, Active Directory data audit logs are enabled for the
        domain.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --add-authorized-networks=[AUTH_NET1, AUTH_NET2, ...,...]
          A list of URLs of additional networks to peer this domain to in the
          form projects/{project}/global/networks/{network}. Networks must
          belong to the project.

       --remove-authorized-networks=[AUTH_NET1, AUTH_NET2, ...,...]
          A list of URLs of additional networks to unpeer this domain from in
          the form projects/{project}/global/networks/{network}. Networks must
          belong to the project.

     At most one of these can be specified:

       --add-region=ADD_REGION
          An additional region to provision this domain in. If domain is
          already provisioned in region, nothing will be done in that region.
          Supported regions are: asia-east1, asia-northeast1, asia-south1,
          asia-southeast1, australia-southeast1, europe-north1, europe-west1,
          europe-west2, europe-west3, europe-west4, northamerica-northeast1,
          southamerica-east1, us-central1, us-east1, us-east4, us-west1,
          us-west2.

       --remove-region=REMOVE_REGION
          A region to de-provision this domain from. If domain is already not
          provisioned in a region, nothing will be done in that region. Domains
          must be left provisioned in at least one region. Supported regions
          are: asia-east1, asia-northeast1, asia-south1, asia-southeast1,
          australia-southeast1, europe-north1, europe-west1, europe-west2,
          europe-west3, europe-west4, northamerica-northeast1,
          southamerica-east1, us-central1, us-east1, us-east4, us-west1,
          us-west2.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud active-directory domains update DOMAIN --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud active-directory domains update DOMAIN --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the managedidentities/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/managed-microsoft-ad/

NOTES
    These variants are also available:

        $ gcloud alpha active-directory domains update

        $ gcloud beta active-directory domains update
```

### gcloud beta active-directory domains update

```text
NAME
    gcloud beta active-directory domains update - update a Managed Microsoft AD
        domain

SYNOPSIS
    gcloud beta active-directory domains update DOMAIN [--async]
        [--enable-audit-logs] [--update-labels=[KEY=VALUE,...]]
        [--add-authorized-networks=[AUTH_NET1, AUTH_NET2, ...,...]
          | --remove-authorized-networks=[AUTH_NET1, AUTH_NET2, ...,...]]
        [--add-region=ADD_REGION | --remove-region=REMOVE_REGION]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha active-directory domains update

```text
NAME
    gcloud alpha active-directory domains update - update a Managed Microsoft
        AD domain

SYNOPSIS
    gcloud alpha active-directory domains update DOMAIN [--async]
        [--enable-audit-logs] [--update-labels=[KEY=VALUE,...]]
        [--add-authorized-networks=[AUTH_NET1, AUTH_NET2, ...,...]
          | --remove-authorized-networks=[AUTH_NET1, AUTH_NET2, ...,...]]
        [--add-region=ADD_REGION | --remove-region=REMOVE_REGION]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud active-directory domains update` | `DOMAIN` | POSITIONAL ARGUMENTS | ID of the domain or fully qualified identifier for the domain. |
| `gcloud active-directory domains update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud active-directory domains update` | `--enable-audit-logs` | FLAGS | If specified, Active Directory data audit logs are enabled for the domain. |
| `gcloud active-directory domains update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud active-directory domains update` | `--add-authorized-networks=[AUTH_NET1, AUTH_NET2, ...,...]` | FLAGS | A list of URLs of additional networks to peer this domain to in the form projects/{project}/global/networks/{network}. |
| `gcloud active-directory domains update` | `--remove-authorized-networks=[AUTH_NET1, AUTH_NET2, ...,...]` | FLAGS | A list of URLs of additional networks to unpeer this domain from in the form projects/{project}/global/networks/{network}. |
| `gcloud active-directory domains update` | `--add-region=ADD_REGION` | FLAGS | An additional region to provision this domain in. |
| `gcloud active-directory domains update` | `--remove-region=REMOVE_REGION` | FLAGS | A region to de-provision this domain from. |
| `gcloud active-directory domains update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud active-directory domains update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NETWORK_ID`), also in their descriptions.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud active-directory domains update` (added: `DOMAIN --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/active-directory/domains/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
