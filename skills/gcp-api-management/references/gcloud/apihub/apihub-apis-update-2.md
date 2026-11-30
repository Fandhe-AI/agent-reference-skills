---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/apis/update
---

# gcloud apihub apis update (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha apihub apis update

```text
NAME
    gcloud alpha apihub apis update - update apis

SYNOPSIS
    gcloud alpha apihub apis update [--api=API] [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--fingerprint=FINGERPRINT]
        [--location=LOCATION]
        [--attributes=[ATTRIBUTES,...]
          | --update-attributes=[UPDATE_ATTRIBUTES,...] --clear-attributes
          | --remove-attributes=REMOVE_ATTRIBUTES]
        [--clear-api-functional-requirements
          --api-functional-requirements-json-values=[API_FUNCTIONAL_REQUIREMENTS_JSON_VALUES,
          ...]
          | --api-functional-requirements-string-values=[API_FUNCTIONAL_REQUIREMENTS_STRING_VALUES,
          ...]
          | --api-functional-requirements-uri-values=[API_FUNCTIONAL_REQUIREMENTS_URI_VALUES,
          ...]
          | --api-functional-requirements-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-api-functional-requirements-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-api-functional-requirements-enum-values
          | --remove-api-functional-requirements-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--clear-api-requirements
          --api-requirements-json-values=[API_REQUIREMENTS_JSON_VALUES,...]
          | --api-requirements-string-values=[API_REQUIREMENTS_STRING_VALUES,
          ...]
          | --api-requirements-uri-values=[API_REQUIREMENTS_URI_VALUES,...]
          | --api-requirements-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-api-requirements-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-api-requirements-enum-values
          | --remove-api-requirements-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--clear-api-style --api-style-json-values=[API_STYLE_JSON_VALUES,...]
          | --api-style-string-values=[API_STYLE_STRING_VALUES,...]
          | --api-style-uri-values=[API_STYLE_URI_VALUES,...]
          | --api-style-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-api-style-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-api-style-enum-values
          | --remove-api-style-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--clear-api-technical-requirements
          --api-technical-requirements-json-values=[API_TECHNICAL_REQUIREMENTS_JSON_VALUES,
          ...]
          | --api-technical-requirements-string-values=[API_TECHNICAL_REQUIREMENTS_STRING_VALUES,
          ...]
          | --api-technical-requirements-uri-values=[API_TECHNICAL_REQUIREMENTS_URI_VALUES,
          ...]
          | --api-technical-requirements-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-api-technical-requirements-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-api-technical-requirements-enum-values
          | --remove-api-technical-requirements-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--clear-business-unit
          --business-unit-json-values=[BUSINESS_UNIT_JSON_VALUES,...]
          | --business-unit-string-values=[BUSINESS_UNIT_STRING_VALUES,...]
          | --business-unit-uri-values=[BUSINESS_UNIT_URI_VALUES,...]
          | --business-unit-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-business-unit-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-business-unit-enum-values
          | --remove-business-unit-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--clear-documentation
          --documentation-external-uri=DOCUMENTATION_EXTERNAL_URI]
        [--clear-maturity-level
          --maturity-level-json-values=[MATURITY_LEVEL_JSON_VALUES,...]
          | --maturity-level-string-values=[MATURITY_LEVEL_STRING_VALUES,...]
          | --maturity-level-uri-values=[MATURITY_LEVEL_URI_VALUES,...]
          | --maturity-level-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-maturity-level-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-maturity-level-enum-values
          | --remove-maturity-level-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--clear-owner
          --owner-display-name=OWNER_DISPLAY_NAME --owner-email=OWNER_EMAIL]
        [--clear-selected-version | --selected-version=SELECTED_VERSION]
        [--clear-service-type
          --service-type-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-service-type-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-service-type-enum-values
          | --remove-service-type-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--clear-target-user
          --target-user-json-values=[TARGET_USER_JSON_VALUES,...]
          | --target-user-string-values=[TARGET_USER_STRING_VALUES,...]
          | --target-user-uri-values=[TARGET_USER_URI_VALUES,...]
          | --target-user-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-target-user-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-target-user-enum-values
          | --remove-target-user-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--clear-team --team-json-values=[TEAM_JSON_VALUES,...]
          | --team-string-values=[TEAM_STRING_VALUES,...]
          | --team-uri-values=[TEAM_URI_VALUES,...]
          | --team-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-team-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-team-enum-values
          | --remove-team-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha apihub apis update \
    --project=PROJECT_ID
```

## Notes

- Adapted from the official docs: the help of `gcloud alpha apihub apis update` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud alpha apihub apis update`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- The alpha / beta commands on this page have GA versions; the help text and EXAMPLES of the GA commands are on [apihub-apis-update-1.md](./apihub-apis-update-1.md).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/apis/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
