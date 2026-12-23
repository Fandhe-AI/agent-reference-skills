<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/files , https://platform.claude.com/docs/en/managed-agents/self-hosted/sandbox-files / last verified: 2026-12-23 -->

# Files and sandbox files

The Files API (preview) lets clients upload an image or document once and use it in messages by ID. On a self-hosted server it is off until you provide a file store: a bucket, or a directory for servers on one host.

## Signature / Usage

Docker Compose (`compose.config.yaml`):

```yaml
files:
  store: {backend: directory, directory: {path: /srv/files}}
```

Kubernetes (server values file, Azure Blob Storage example; adds 1 GiB of memory):

```yaml
server:
  resources:
    requests: {memory: 2560Mi}
    limits: {memory: 7Gi}
  config:
    files:
      store:
        backend: azure
        azure: {account: acmecmafiles, container: files}
```

The server tests the store at startup and logs `the file store works: the server wrote, read and deleted an object` or `the file store failed its check` (see the line's `error` field).

## Options / Props

### What works

| Capability | Behavior |
| --- | --- |
| Upload, list, read metadata, delete | Supported; clients **can't download an upload** |
| `image` / `document` blocks | The file is included in the session's model requests |
| Files in (session resource) | Read-only under `/mnt/session/uploads` |
| Files out | Clients download what the agent writes under `/mnt/session/outputs` |
| Docker Compose | Copying starts when the Files API is on |
| Kubernetes | Also turn on copying: build `kubernetes/filesync/Dockerfile` as `cma-filesync`, set `sandbox.files.enabled: true`, `helm upgrade` each sandbox chart, then start new sessions |
| Workers you start yourself | Get no files; move data through the working directory |

Before turning on copying, build **every** sandbox image with the scripts and `ant` version in your release's archive, or new sandbox pods can't run any session.

### Upload and download

Every request that uploads, lists, reads, downloads, or uses a file needs the `self-hosted-files-2026-12-09` beta (`400` without it). Send it only to your server, because the hosted service refuses it. File events such as `session.files_synced` (preview) require it too.

A session can go idle before the server has stored its outputs, and deleting a session deletes them. After the turn ends, wait for `session.files_synced` (set a time limit: it doesn't arrive if the turn changed no outputs), then list and download:

```bash
# List the session's files. If next_page isn't null, repeat with &page=<next_page>
curl -sS --fail-with-body "$ANTHROPIC_BASE_URL/v1/files?scope_id=sesn_local_011CZkZAtmR3yMPDzynEDxu7" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: managed-agents-2026-04-01,self-hosted-files-2026-12-09"

# Repeat for each downloadable file, with its ID
curl -fsS "$ANTHROPIC_BASE_URL/v1/files/file_local_011CfRCGw1uK5pYh3mVb8TqD/content" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: managed-agents-2026-04-01,self-hosted-files-2026-12-09" \
  -o file_local_011CfRCGw1uK5pYh3mVb8TqD
```

### Sandbox working directory

No API serves the working directory (`/workspace` on Kubernetes and Docker Compose).

| Sandboxes | Files in | Files out |
| --- | --- | --- |
| Kubernetes or Docker Compose | Attach Git repositories (or use the Files API) | Agent uploads or runs `git push` (or use the Files API) |
| A worker that you start | Put files in the working directory before the message | Read them from that directory afterward |
| A container per session | Stage files in a directory mounted as the working directory | Collect after the container exits |

**The 1-hour limit** (Kubernetes and Docker Compose, not configurable): a sandbox stops after about 1 hour even mid-turn; the turn continues in a new sandbox (about 2 minutes later on Compose, 6 on Kubernetes) with no client event. `/workspace` is kept; `/tmp`, unsaved memory store changes, and background commands are lost; an interrupted tool call runs again from the start (or returns an error if your client approved it). Have the agent upload or push as it goes and avoid commands that harm if run twice.

## Notes

- The file store is not included in database backups and the server doesn't encrypt it; back up and encrypt it yourself. Give only this deployment access: a server running on a copy of your database (such as staging) can delete your files.
- On Docker Compose, `docker compose down -v` deletes the `files` volume and every file in it. A bucket on Compose needs its own credential, not the host's cloud role (code in a session could take that role).
- Never run `docker volume prune --all` on the Docker host: it deletes the files of live sessions that are between turns.
- Docker Compose removes a session volume about 1 hour after archive, about 2 hours after delete, and 7 days after the last turn of an idle or failed session (`CMA_SANDBOX_WORKSPACE_KEEP`; `CMA_SANDBOX_MAX_IDLE` defaults to 1 minute). Volumes share the database's disk and have no size limit. Archive a session before deleting it so memory changes are saved.
- Admins and the server API key reach every file; `developer` / `user` roles reach their own uploads and files of sessions they can read. A custom authorization service needs rules for the `file:` actions.
- Changing stores: keep the earlier one. Files in an earlier directory return `500` until you change back. Proxies must allow 500 MB bodies and 50-minute requests for `POST /v1/files`, without buffering, with an idle timeout over 10 minutes.
- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/files.md and https://platform.claude.com/docs/en/managed-agents/self-hosted/sandbox-files.md (fetched 2026-12-23).

## Related

- [Git repositories](./git-repositories.md)
- [Call the API](./call-the-api.md)
- [Kubernetes](./kubernetes.md)
