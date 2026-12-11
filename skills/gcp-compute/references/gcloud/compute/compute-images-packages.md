---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/images/packages
---

# gcloud compute images packages

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha compute images packages diff

```text
NAME
    gcloud alpha compute images packages diff - displays the version
        differences of packages between two images

SYNOPSIS
    gcloud alpha compute images packages diff
        (--base-image=BASE_IMAGE : --base-project=BASE_PROJECT)
        (--diff-image=DIFF_IMAGE : --diff-project=DIFF_PROJECT)
        [--show-added-packages] [--show-removed-packages]
        [--show-updated-packages] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha compute images packages diff \
    --base-image=BASE_IMAGE \
    --base-project=BASE_PROJECT \
    --diff-image=DIFF_IMAGE \
    --diff-project=DIFF_PROJECT
```

### gcloud alpha compute images packages list

```text
NAME
    gcloud alpha compute images packages list - list the packages in an image

SYNOPSIS
    gcloud alpha compute images packages list --image=IMAGE
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders.

```bash
gcloud alpha compute images packages list \
    --image=IMAGE
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha compute images packages diff` | `--base-image=BASE_IMAGE` | REQUIRED FLAGS | ID of the image or fully qualified identifier for the image. |
| `gcloud alpha compute images packages diff` | `--base-project=BASE_PROJECT` | REQUIRED FLAGS | Project ID of the Google Cloud project for the image. |
| `gcloud alpha compute images packages diff` | `--diff-image=DIFF_IMAGE` | REQUIRED FLAGS | ID of the image or fully qualified identifier for the image. |
| `gcloud alpha compute images packages diff` | `--diff-project=DIFF_PROJECT` | REQUIRED FLAGS | Project ID of the Google Cloud project for the image. |
| `gcloud alpha compute images packages diff` | `--show-added-packages` | FLAGS | Show only the packages added to the diff image. |
| `gcloud alpha compute images packages diff` | `--show-removed-packages` | FLAGS | Show only the packages removed from the base image. |
| `gcloud alpha compute images packages diff` | `--show-updated-packages` | FLAGS | Show only the packages updated between two images. |
| `gcloud alpha compute images packages diff` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha compute images packages diff` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha compute images packages diff` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha compute images packages diff` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha compute images packages diff` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha compute images packages list` | `--image=IMAGE` | REQUIRED FLAGS | ID of the image or fully qualified identifier for the image. |
| `gcloud alpha compute images packages list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha compute images packages list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha compute images packages list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha compute images packages list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha compute images packages list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud alpha compute images packages diff` / `gcloud alpha compute images packages list` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud alpha compute images packages diff`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/images/packages (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
