---
source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/manage-apigee-emulator
---

# Manage the Apigee Emulator

This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). The Apigee Emulator simulates an Apigee installation in your local development environment for testing. It does not replace an Apigee installation for testing and does not have identical functionality. It is a customized Docker image published regularly in Artifact Registry (`gcr.io/apigee-release/hybrid/apigee-emulator`). Open a workspace before setting up emulators, and make sure Docker is installed and running.

## Signature / Usage

### Choose, install and add a container

- Choose the version: by default the **emulator** folder shows a stable version. To add another, note the **Tag** value in Artifact Registry, click **Manage > Settings**, search for `apigee emulators`, click **Add item**, and enter the tag, for example `1.10.0` or `gcr.io/apigee-release/hybrid/apigee-emulator:1.10.0`.
- Install: expand the **emulators** folder, position the cursor over the version and click the install icon. The latest image of the selected version is installed; `Emulator installed successfully` is shown and the container status becomes **Ready**.
- Add a container: click **+** on the emulator, enter a unique container name (alphanumeric characters, dashes (-) or underscores (_)), a unique control port (default `8080`) and a unique traffic port (default `8998`). Both ports must not be in use by any other component.

### Docker CLI equivalents

- Status: run `docker ps` in the **Terminal** tab. Example response (it depends on the emulator version in use):

```text
CONTAINER ID   IMAGE                                COMMAND       CREATED        STATUS        PORTS                                      NAMES
33756b8c5c5b   ...apigee-emulator:1.11.0   "/usr/bin…"   10 hours ago   Up 10 hours   7000-7001/tcp, 0.0.0.0:8080->8080/tcp...   apigee-emulator
```

- Start: `docker start CONTAINER_NAME` (status becomes `Ready`). Stop: `docker stop CONTAINER_NAME` (status `Not running`). Restart: `docker restart CONTAINER_NAME`.
- Update: run `docker ps` to get the image name (for example `gcr.io/apigee-release/hybrid/apigee-emulator:EMULATOR_VERSION`), then `docker pull IMAGE_NAME`. The message `Emulator version is up to date` is displayed.
- Delete a container: `docker stop CONTAINER_NAME`, then `docker rm CONTAINER_NAME`.

### Reset

Resetting removes all deployments and exported test resources. Click the reset icon on the container; the **Output** tab shows:

```text
Resetting the Apigee Emulator
Reset completed
```

### Customize the Docker command line

Requires the Insiders build (v1.21.0 and higher) of Cloud Code. Click **Manage > Settings**, search for `apigee docker`, and under **Cloudcode > Apigee: Docker Options** click **Edit in settings.json**.

Adapted (not in the official docs): a missing comma after `"detached": true` was added so the object is valid.

```text
"cloudcode.apigee.dockerOptions": {
  "environmentVariables": {
      "XTERM": "xterm-256-color"
  },
  "dns": "8.8.8.8",
  "detached": true,
  "privileged": true,
  "labels": {},
  "volumes": {},
  "additionalArguments":""
}
```

### Support service account based authentication

Create a service account with the **Service Account Token Creator** role, create a key and download it locally. In the Docker options add a volume and the `GOOGLE_APPLICATION_CREDENTIALS` environment variable. With the key at `/opt/apigee/keys/apigee-sa-key.json`, this mounts `/opt/apigee/keys` at `/emulator/keys` in the container:

```text
"volumes": {
  "/opt/apigee/keys":"/emulator/keys"
}
```

```text
"environmentVariables": {
  "GOOGLE_APPLICATION_CREDENTIALS":"/emulator/keys/apigee-sa-key.json"
}
```

Save the settings and create a new container. The combined example:

Adapted (not in the official docs): a missing comma after `"detached": true` was added so the object is valid.

```text
"cloudcode.apigee.dockerOptions": {
      "environmentVariables": {
          "XTERM": "xterm-256-color",
          "GOOGLE_APPLICATION_CREDENTIALS":"/emulator/keys/apigee-sa-key.json"
      },
      "dns": "8.8.8.8",
      "detached": true,
      "privileged": true,
      "labels": {},
      "volumes": {
         "/opt/apigee/keys":"/emulator/keys"
      },
      "additionalArguments":""
    }
```

### Support an HTTP forward proxy

Emulator versions 1.11.0 and later can reach targets through an HTTP forward proxy using the `FORWARD_PROXY` environment variable (an HTTP URL). Add it in `environmentVariables`, save, and create a new container:

```text
"environmentVariables": {
  "FORWARD_PROXY":"http://proxy_host:proxy_port"
}
```

## Options / Props

### Docker options (`cloudcode.apigee.dockerOptions`)

| Option | Description |
|--------|-------------|
| `additionalArguments` | One or more arguments added to the `docker run` command exactly as provided. Defaults to `""` (none). |
| `detached` | Whether `--detached` is used while running the container. Defaults to `true`. |
| `dns` | The DNS service `-dns` flag. Defaults to `8.8.8.8`. |
| `environmentVariables` | Environment variables added to `docker run` using `-e name=value`. Default list includes `"XTERM": "xterm-256color"`. |
| `labels` | Labels attached to the container, added using `-l label:value`. Defaults to `none`. |
| `privileged` | Whether `--privileged` is used while running the container. Defaults to `true`. |
| `volumes` | Volumes mounted on the container, added using `-v label:value`. Defaults to `none`. |

## Notes

- Corrected from the official docs: the original `settings.json` example reads `"detached": true` followed directly by `"privileged": true,` with no comma, in both the Docker options example and the service account example.
- The default list in the table shows `"XTERM": "xterm-256color"` while the source's settings examples write `"xterm-256-color"`; the examples are kept as the source writes them.
- Option changes apply only to containers created after the options are modified; recreate existing containers to apply them. The service account and forward proxy settings likewise apply only to containers created after the settings are saved.
- Permissive: the default Docker options include `privileged` set to `true`, so the container runs with the `--privileged` option.
- Service account keys are a security risk if not managed correctly: you are responsible for the security of the private key (see best practices for managing service account keys). Key creation might be disabled for your organization by secure-by-default organization resources. A key from an external source must be validated before use. Keep the key outside source control.
- Images and examples in the source may not show the latest emulator version; use the latest stable version that meets your needs.
- Deleting a container and resetting the emulator remove local deployments and exported test resources; this is local state only.
- The source also shows the Console / UI click-paths and screenshots.
- Distance line: service accounts and keys are covered by `gcp-foundation`; Artifact Registry by `gcp-devops`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/manage-apigee-emulator (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Emulator 2.0.4 (December 8, 2026) upgrades the embedded Apache Cassandra from 4.0.19 to 5.0.7; Cassandra inside the emulator runs on Java 17 instead of Java 8, while the emulator process still runs on Java 21. The container needs at least 3.5 GB of memory (unchanged).
- Emulator 2.0.3 and earlier cannot read data written by 2.0.4 and fail to start on a volume that 2.0.4 used. To go back, remove the Cassandra data volume (mounted at `/opt/apigee/apigee-cassandra`; this deletes the emulator data) or start the earlier version on a fresh volume. Source: https://docs.cloud.google.com/apigee/docs/release-notes (retrieved 2026-12-23).

## Related

- [overview.md](./overview.md)
- [deploy-environment.md](./deploy-environment.md)
- [test.md](./test.md)
