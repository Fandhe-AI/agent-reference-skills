---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/gcloud-get-started
---

# Get started with the gcloud apigee CLI

The `gcloud apigee` CLI lets you view API proxies, create and manage API products, deploy and undeploy API proxies and view deployment details, view information about developers and apps, list environments and organizations, and manage third-party applications that call Apigee API proxies. The `gcloud beta apigee` CLI also deploys and manages archives in an Apigee environment. This page applies to **Apigee** and **Apigee hybrid**. Apigee Edge is documented separately.

## Signature / Usage

### Install the beta component

To use `gcloud beta apigee`, install the complete gcloud beta component and confirm it is listed (the list shows `Installed`, `gcloud Beta Commands`, `beta`, `< 1 MiB`).

```bash
gcloud components install beta
```

```bash
gcloud components list
```

### Authenticate

```bash
gcloud init
```

Alternatively, authorize access without any additional set up:

```bash
gcloud auth login
```

### Use the CLI

```text
gcloud apigee GROUP [GCLOUD_WIDE_FLAG …]
```

The following command lists the API proxies in your organization:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud apigee apis list --organization="${ORG}"
```

Example response, as the source shows it:

```text
Using Apigee organization `myorg`
 - hello-world
 - weather-app
```

## Options / Props

### Environment variables used in the documentation examples

| Environment variable | Description |
|---|---|
| `$API` | Name of your API proxy. |
| `$APIPRODUCT` | Name of the API product. |
| `$APP` | ID of an app. |
| `$DEVELOPER_EMAIL` | Email address of the developer. |
| `$ENV` | Name of your environment, such as `test` or `prod`. |
| `$ID` | Resource ID. |
| `$KEY` | Consumer key. |
| `$NAME` | Name of your resource. |
| `$ORG` | Your Apigee organization. |
| `$REV` | Revision number of your API proxy. |
| `$SHAREDFLOW` | Name of your shared flow. |
| `$TYPE` | Resource type (see the resource files documentation for the types). |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Prerequisites: meet the Apigee prerequisites, including installing the Google Cloud SDK. Google Cloud Shell already includes the SDK.
- Set the environment variables upfront so you can copy and paste the example requests with minimal or no modification.
- The gcloud 593.0.0 help confirms `gcloud apigee apis list` with `--organization` (GA), and a `gcloud beta apigee archives` group (`delete`, `deploy`, `describe`, `list`, `update`). Not verified: `gcloud components install`, `gcloud components list`, `gcloud init` and `gcloud auth login` were not checked against the gcloud 593.0.0 help (these commands pass no flags here).
- The example response shows `myorg` while the prose names the `my-org` organization; copied as the source writes it.
- Command reference: https://docs.cloud.google.com/sdk/gcloud/reference/apigee and https://docs.cloud.google.com/sdk/gcloud/reference/beta/apigee.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/gcloud-get-started (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [terraform-overview.md](./terraform-overview.md)
