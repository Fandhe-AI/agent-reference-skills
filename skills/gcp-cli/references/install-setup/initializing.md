---
source: https://docs.cloud.google.com/sdk/docs/initialize
---

# Initializing the gcloud CLI

After installing the gcloud CLI, run `gcloud init` to perform initial setup. You can also run it later to change settings or create a new configuration.

## Signature / Usage

`gcloud init` authorizes the gcloud CLI to use your user account credentials (or lets you select a previously authorized account) and sets up a configuration with a base set of properties: the active account, the current project, and if applicable the default Compute Engine region and zone.

```bash
gcloud init
```

In a remote terminal session, add `--console-only`, which provides the URL to the authentication and authorization flow instead of attempting to open it in your default browser:

```bash
gcloud init --console-only
```

Steps:

1. Create or select a configuration if prompted. A new installation gets a configuration named `default` set as active. With existing configurations you choose between re-initializing the active one, switching to another one and re-initializing it, or creating a new one.
2. Complete authorization when prompted (you might be asked to sign in again and grant access in a web browser, or to select an existing account). If you used `--console-only` and sign-in is required, copy the authorization URL into another browser window and follow the prompts. `gcloud init` sets the `account` property.
3. Choose a Google Cloud project if prompted. With access to only one project (including the default project for your user account) it is selected for you; otherwise choose from projects where you have **Owner**, **Editor**, or **Viewer**. With access to more than 200 projects you are prompted to enter a project ID, create a new project, or list projects. `gcloud init` sets the `project` property.

4. Choose a default Compute Engine zone if prompted (not shown if the Compute Engine API is not enabled or a default zone already exists in project-level metadata). `gcloud init` sets the `region` and `zone` properties.

View the properties set by `gcloud init` with `gcloud config list`:

```sh
[compute]
region = us-east1
zone = us-east1-b
[core]
account = dana@example.com
disable_usage_reporting = False
project = example-project
```

## Options / Props

| Name | Type | Description |
|---|---|---|
| `--console-only` | flag (`gcloud init`) | Provide the authorization URL instead of opening the default browser. `--no-launch-browser` is another name for the same flag (see [init.md](../commands/init/init.md)). |

To authorize separately from initialization, use [`gcloud auth login`](../config-auth/authorizing-user-account.md).

## Notes

- If you choose to create a project, enable billing on it to use Google Cloud services.
- Authorizing Application Default Credentials (ADC) for Cloud Client Libraries is a separate step (`gcloud auth application-default login`); ADC concepts belong to the `gcp-foundation` skill.
- Source: https://docs.cloud.google.com/sdk/docs/initialize (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [install-sdk.md](./install-sdk.md)
- [proxy-settings.md](./proxy-settings.md)
- [usage-statistics.md](./usage-statistics.md)
