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

## Notes

- The alpha / beta commands on this page have GA versions; the help text and EXAMPLES of the GA commands are on [apihub-plugins-instances-1.md](./apihub-plugins-instances-1.md).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/plugins/instances (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
