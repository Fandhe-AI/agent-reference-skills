---
source: https://docs.cloud.google.com/sdk/gcloud/reference/anthos/auth
---

# gcloud anthos auth

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud anthos auth login

Adapted (not in the official docs): in this help text, the `login` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud anthos auth login - authenticate clusters using the Anthos client

SYNOPSIS
    gcloud anthos auth login [--no-browser] [--cluster=CLUSTER] [--dry-run]
        [--kubeconfig=KUBECONFIG] [--login-config=LOGIN_CONFIG]
        [--login-config-cert=LOGIN_CONFIG_CERT]
        [--remote-bootstrap=REMOTE_BOOTSTRAP] [--server=SERVER]
        [--set-preferred-auth] [--user=USER] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Authenticate clusters using the Anthos client.

EXAMPLES
    To add credentials to default kubeconfig file:

        $ gcloud anthos auth login --cluster=testcluster \
          --login-config=kubectl-anthos-config.yaml \
          --project=PROJECT_ID

    To add credentials to custom kubeconfig file:

        $ gcloud anthos auth login --cluster=testcluster \
          --login-config=kubectl-anthos-config.yaml \
          --kubeconfig=my.kubeconfig \
          --project=PROJECT_ID

    To generate the commands without executing them:

        $ gcloud anthos auth login --cluster=testcluster \
          --login-config=kubectl-anthos-config.yaml --dry-run \
          --project=PROJECT_ID

    To add credentials to default kubeconfig file using server side login:

        $ gcloud anthos auth login --cluster=testcluster \
          --server=<server-url> \
          --project=PROJECT_ID

    To add credentials to custom kubeconfig file using server side login:

        $ gcloud anthos auth login --cluster=testcluster \
          --server=<server-url> --kubeconfig=my.kubeconfig \
          --project=PROJECT_ID

    To add credentials to custom kubeconfig file with server side login using a
    remote-device for login:

        $ gcloud anthos auth login --cluster=testcluster \
          --server=<server-url> --kubeconfig=my.kubeconfig --no-browser \
          --project=PROJECT_ID

FLAGS
     --no-browser
        Option to indicate login completion on a second device with
        browser.Used with server option.

     --cluster=CLUSTER
        Cluster to authenticate against. If no cluster is specified, the
        command will print a list of available options.

     --dry-run
        Print out the generated kubectl commands but do not execute them.

     --kubeconfig=KUBECONFIG
        Specifies the destination kubeconfig file where credentials will be
        stored.

     --login-config=LOGIN_CONFIG
        Specifies the configuration yaml file for login. Can be a file path or
        a URL.

     --login-config-cert=LOGIN_CONFIG_CERT
        Specifies the CA certificate file to be added to trusted pool for
        making HTTPS connections to a --login-config URL.

     --remote-bootstrap=REMOTE_BOOTSTRAP
        Option to complete login that was started using no-browser optionon a
        remote device that does not have a browser.

     --server=SERVER
        Specifies the URL of API server of the cluster to authenticate against.

     --set-preferred-auth
        If set, forces update of preferred authentication for given cluster

     --user=USER
        If configuring multiple user accounts in the same kubecconfig file, you
        can specify a user to differentiate between them.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha anthos auth login

        $ gcloud beta anthos auth login
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud anthos auth login \
    --cluster=testcluster \
    --server=SERVER_URL \
    --project=PROJECT_ID

gcloud anthos auth login \
    --cluster=testcluster \
    --server=SERVER_URL \
    --kubeconfig=my.kubeconfig \
    --project=PROJECT_ID

gcloud anthos auth login \
    --cluster=testcluster \
    --server=SERVER_URL \
    --kubeconfig=my.kubeconfig \
    --no-browser \
    --project=PROJECT_ID
```

### gcloud beta anthos auth login

```text
NAME
    gcloud beta anthos auth login - authenticate clusters using the Anthos
        client

SYNOPSIS
    gcloud beta anthos auth login [--no-browser] [--cluster=CLUSTER]
        [--dry-run] [--kubeconfig=KUBECONFIG] [--login-config=LOGIN_CONFIG]
        [--login-config-cert=LOGIN_CONFIG_CERT]
        [--remote-bootstrap=REMOTE_BOOTSTRAP] [--server=SERVER]
        [--set-preferred-auth] [--user=USER] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha anthos auth login

```text
NAME
    gcloud alpha anthos auth login - authenticate clusters using the Anthos
        client

SYNOPSIS
    gcloud alpha anthos auth login [--no-browser] [--cluster=CLUSTER]
        [--dry-run] [--kubeconfig=KUBECONFIG] [--login-config=LOGIN_CONFIG]
        [--login-config-cert=LOGIN_CONFIG_CERT]
        [--remote-bootstrap=REMOTE_BOOTSTRAP] [--server=SERVER]
        [--set-preferred-auth] [--user=USER] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud anthos auth login` | `--no-browser` | FLAGS | Option to indicate login completion on a second device with browser.Used with server option. |
| `gcloud anthos auth login` | `--cluster=CLUSTER` | FLAGS | Cluster to authenticate against. |
| `gcloud anthos auth login` | `--dry-run` | FLAGS | Print out the generated kubectl commands but do not execute them. |
| `gcloud anthos auth login` | `--kubeconfig=KUBECONFIG` | FLAGS | Specifies the destination kubeconfig file where credentials will be stored. |
| `gcloud anthos auth login` | `--login-config=LOGIN_CONFIG` | FLAGS | Specifies the configuration yaml file for login. |
| `gcloud anthos auth login` | `--login-config-cert=LOGIN_CONFIG_CERT` | FLAGS | Specifies the CA certificate file to be added to trusted pool for making HTTPS connections to a --login-config URL. |
| `gcloud anthos auth login` | `--remote-bootstrap=REMOTE_BOOTSTRAP` | FLAGS | Option to complete login that was started using no-browser optionon a remote device that does not have a browser. |
| `gcloud anthos auth login` | `--server=SERVER` | FLAGS | Specifies the URL of API server of the cluster to authenticate against. |
| `gcloud anthos auth login` | `--set-preferred-auth` | FLAGS | If set, forces update of preferred authentication for given cluster |
| `gcloud anthos auth login` | `--user=USER` | FLAGS | If configuring multiple user accounts in the same kubecconfig file, you can specify a user to differentiate between them. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `login` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): angle-bracket placeholders such as `<service-name>` are shell redirections when pasted into bash; the runnable form writes them as upper-case placeholders (`SERVICE_NAME`).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/anthos/auth (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
