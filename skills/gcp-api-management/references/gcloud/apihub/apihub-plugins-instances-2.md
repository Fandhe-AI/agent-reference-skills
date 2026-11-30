---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/plugins/instances
---

# gcloud apihub plugins instances (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha apihub plugins instances update

```text
NAME
    gcloud alpha apihub plugins instances update - update a Plugin Instance

SYNOPSIS
    gcloud alpha apihub plugins instances update
        (INSTANCE : --location=LOCATION --plugin=PLUGIN)
        [--display-name=DISPLAY_NAME] [--source-project-id=SOURCE_PROJECT_ID]
        [--actions=[actionId=ACTIONID],[curationConfig=CURATIONCONFIG],
          [scheduleCronExpression=SCHEDULECRONEXPRESSION],
          [scheduleTimeZone=SCHEDULETIMEZONE],[serviceAccount=SERVICEACCOUNT]
          | --add-actions=[actionId=ACTIONID],[curationConfig=CURATIONCONFIG],
          [scheduleCronExpression=SCHEDULECRONEXPRESSION],
          [scheduleTimeZone=SCHEDULETIMEZONE],[serviceAccount=SERVICEACCOUNT]
          --clear-actions
          | --remove-actions=[actionId=ACTIONID],
          [curationConfig=CURATIONCONFIG],
          [scheduleCronExpression=SCHEDULECRONEXPRESSION],
          [scheduleTimeZone=SCHEDULETIMEZONE],[serviceAccount=SERVICEACCOUNT]]
        [--additional-config=[ADDITIONAL_CONFIG,...]
          | --update-additional-config=[UPDATE_ADDITIONAL_CONFIG,...]
          --clear-additional-config
          | --remove-additional-config=REMOVE_ADDITIONAL_CONFIG]
        [--auth-config-type=AUTH_CONFIG_TYPE --clear-auth-config
          --api-key-config-http-element-location=API_KEY_CONFIG_HTTP_ELEMENT_LOCATION --api-key-config-name=API_KEY_CONFIG_NAME --api-key-config-secret-version=API_KEY_CONFIG_SECRET_VERSION | --oauth2-client-credentials-config-id=OAUTH2_CLIENT_CREDENTIALS_CONFIG_ID --oauth2-client-credentials-config-secret-version=OAUTH2_CLIENT_CREDENTIALS_CONFIG_SECRET_VERSION | --user-password-config-secret-version=USER_PASSWORD_CONFIG_SECRET_VERSION --user-password-config-username=USER_PASSWORD_CONFIG_USERNAME]
        [--source-environments-config=[SOURCE_ENVIRONMENTS_CONFIG,...]
          | --update-source-environments-config=[UPDATE_SOURCE_ENVIRONMENTS_CONFIG,
          ...] --clear-source-environments-config
          | --remove-source-environments-config=REMOVE_SOURCE_ENVIRONMENTS_CONFIG]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; it also passes `--display-name=DISPLAY_NAME`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha apihub plugins instances update INSTANCE_ID \
    --location=LOCATION \
    --plugin=PLUGIN \
    --display-name=DISPLAY_NAME \
    --project=PROJECT_ID
```

## Notes

- Adapted from the official docs: the help of `gcloud alpha apihub plugins instances update` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud alpha apihub plugins instances update`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change. The minimal example of `gcloud alpha apihub plugins instances update` also passes `--display-name=DISPLAY_NAME`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; use the update flags on this page for other fields.
- The alpha / beta commands on this page have GA versions; the help text and EXAMPLES of the GA commands are on [apihub-plugins-instances-1.md](./apihub-plugins-instances-1.md).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/plugins/instances (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
