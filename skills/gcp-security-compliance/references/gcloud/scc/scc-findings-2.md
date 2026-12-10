---
source: https://docs.cloud.google.com/sdk/gcloud/reference/scc/findings
---

# gcloud scc findings (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha scc findings update

```text
NAME
    gcloud alpha scc findings update - update a Security Command Center finding

SYNOPSIS
    gcloud alpha scc findings update FINDING [--event-time=EVENT_TIME]
        [--external-uri=EXTERNAL_URI] [--location=LOCATION; default="global"]
        [--source=SOURCE; default="-"] [--source-properties=[KEY=VALUE,...]]
        [--state=STATE] [--update-mask=UPDATE_MASK]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; it also passes `--event-time=EVENT_TIME`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha scc findings update FINDING_ID \
    --event-time=EVENT_TIME \
    --project=PROJECT_ID
```

### gcloud alpha scc findings update-marks

```text
NAME
    gcloud alpha scc findings update-marks - update Security Command Center
        finding's security marks

SYNOPSIS
    gcloud alpha scc findings update-marks FINDING
        [--location=LOCATION; default="global"]
        [--security-marks=[KEY=VALUE,...]] [--source=SOURCE; default="-"]
        [--start-time=START_TIME] [--update-mask=UPDATE_MASK]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; it also passes `--security-marks` and `--update-mask`, because the update replaces the marks selected by the mask and omitting both would clear all existing security marks; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha scc findings update-marks FINDING_ID \
    --security-marks="KEY=VALUE" \
    --update-mask="marks.KEY" \
    --project=PROJECT_ID
```

## Notes

- Adapted from the official docs: the help of `gcloud alpha scc findings update` / `gcloud alpha scc findings update-marks` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud alpha scc findings update` / `gcloud alpha scc findings update-marks`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change. The minimal example of `gcloud alpha scc findings update` also passes `--event-time=EVENT_TIME`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; use the update flags on this page for other fields. The minimal example of `gcloud alpha scc findings update-marks` also passes `--security-marks="KEY=VALUE"` and `--update-mask="marks.KEY"` so that only the mark `KEY` is changed; without them the command replaces the marks with an empty set and deletes all existing security marks of the finding (compare the `gcloud scc assets update-marks` examples in [scc-assets.md](./scc-assets.md)).
- The alpha / beta commands on this page have GA versions; the help text and EXAMPLES of the GA commands (including their runnable forms) are on [scc-findings-1.md](./scc-findings-1.md).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/scc/findings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
