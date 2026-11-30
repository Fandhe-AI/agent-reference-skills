---
source: https://docs.cloud.google.com/apigee/docs/api-platform/deploy/manage-archive-deployments
---

# Deploying and Managing Archives in an Apigee Environment

Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately). Preview: archive deployment is subject to the "Pre-GA Offerings Terms" and Pre-GA features are available "as is" and might have limited support. Develop API proxies locally with Apigee in VS Code, then deploy an archive of the API proxy configuration to an integration test or production environment. Deploying needs the Org Admin role; viewing archive deployments needs Org Admin or Read Only Admin.

## Signature / Usage

### Enable archive deployment (create an environment)

Set `deploymentType` to `ARCHIVE` in the create-environment request body.

Adapted (not in the official docs): added the missing line continuation `\` after `-d`, which otherwise ends the command before the JSON body.

```bash
curl "https://apigee.googleapis.com/v1/organizations/$ORG/environments" \
   -X POST \
   -H "Authorization: Bearer $TOKEN" \
   -H "Content-type: application/json" \
   -d \
   '{
      "name": "integration-test",
      "description": "Integration test environment",
      "displayName" : "Integration test",
      "deploymentType" : "ARCHIVE"
   }'
```

Adapted (not in the official docs): replaced the trailing ` /` after the URL with the line continuation `\`. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
curl "https://apigee.googleapis.com/v1/organizations/${ORG}/operations/11b1ad1c-2371-473d-bcd4-f621f8d98ef7" \
   -H "Authorization: Bearer $TOKEN"
```

### Deploy an archive

```text
gcloud beta apigee archives deploy \
    --environment=$ENV \
    [--organization=$ORG] \
    [--source=$SOURCE] \
    [--labels $KEY=$VALUE[,$KEY2=$VALUE2,$KEY3=$VALUE3,...]]
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud beta apigee archives deploy --environment="${ENV}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud beta apigee archives deploy --environment="${ENV}" --source=/myarchive
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud beta apigee archives deploy --environment="${ENV}" --labels=status=released,build=210315
```

### Check status, list and describe

```bash
gcloud alpha apigee operations describe b64c2665-b5ac-43cc-9e2d-232e8895c2ed
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud beta apigee archives list --environment="${ENV}"
```

```bash
curl "https://apigee.googleapis.com/v1/organizations/$ORG/environments/$ENV/archiveDeployments" \
  -H "Authorization: Bearer $TOKEN"
```

Adapted (not in the official docs): the source writes `gcloud apigee archives describe`, but the `archives` group exists only in the beta and alpha tracks of gcloud 593.0.0; added `beta`. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud beta apigee archives describe pzfbs8uidbdv224joz --environment="${ENV}"
```

### Update labels

Adapted (not in the official docs): added `beta` (the `archives` group has no GA track). Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud beta apigee archives update pzfbs8uidbdv224joz --environment="${ENV}" \
  --clear-labels --update-labels=status=released,build=210315,tier=1
```

### Delete a revision of an archive deployment

Adapted (not in the official docs): added `beta` (the `archives` group has no GA track).

```bash
gcloud beta apigee archives delete fb4r8log2gm63r3gtu --environment=dev
```

Adapted (not in the official docs): removed the dangling `\` after the last header line.

```bash
curl "https://apigee.googleapis.com/v1/organizations/$ORG/environments/$ENV/archiveDeployments/$ID" \
  -X DELETE \
  -H "Authorization: Bearer $TOKEN"
```

### Delete an environment with archive deployments

Undeploying an archive is not possible in this release; deploy an archive with no deployments defined, then delete the environment.

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. Also, the leading `/` before `${TEMP}` is removed so the path matches the later `cd "${TEMP}/archive"`.

```bash
mkdir -p "${TEMP}/archive/src/main/apigee/environments/${ENV}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. Also, the leading `/` before `${TEMP}` is removed so the path matches the later `cd "${TEMP}/archive"`.

```bash
touch "${TEMP}/archive/src/main/apigee/environments/${ENV}/deployments.json"
```

```json
{
"proxies" : []
}
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
cd "${TEMP}/archive"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud beta apigee archives deploy --environment="${ENV}"
```

## Options / Props

### `archives update` flags

| Flag | Description |
|------|-------------|
| `--clear-labels` | Removes all labels. If `--update-labels` is also specified, `--clear-labels` is applied first. Cannot be specified if `--remove-labels` is specified. |
| `--remove-labels` | Removes the specified labels. If `--update-labels` is also specified, it is applied first. Cannot be specified if `--clear-labels` is specified. |
| `--update-labels` | Updates labels; an existing label is modified, otherwise a new label is created. |

### Label limits

| Rule | Value |
|------|-------|
| Count | Up to 64 custom label key/value pairs per archive deployment (`--labels`). |
| Key length | Maximum 63 characters. |
| Size | Maximum 128 bytes. |
| Encoding | UTF-8. |
| Key pattern (PCRE) | `[\p{Ll}\p{Lo}][\p{Ll}\p{Lo}\p{N}_-]{0,62}` |

### Archive zip contents

Only files in `src/main/apigee` with these extensions are zipped: `.jar`, `.java`, `.js`, `.jsc`, `.json`, `.properties`, `.py`, `.wsdl`, `.xml`, `.xsd`.

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Preview (Pre-GA). Deploying needs Org Admin, viewing needs Org Admin or Read Only Admin.
- The environment name must match the name of the local development environment. The deployment type cannot be changed after creation, and the provisioning wizard does not offer archive as a deployment type. Archive deployment prevents a subset of UI / API / gcloud actions in the environment.
- Apigee will not guarantee retention of more than **50** previously deployed archives in an environment. Revisions not currently deployed are **deleted after 30 days**. Archive deployments cannot be viewed or managed in the Apigee UI.
- If an archive was previously deployed, all API proxies are redeployed, creating new revisions, regardless of changes in the archive. API proxies and shared flows from an archive do not show in the API proxies list.
- By default the archive deploys to the organization of the active gcloud project, from the current directory (`src/main/apigee` root); use `--organization` and `--source` otherwise. The command zips the workspace, gets a signed Cloud Storage URL with the `generateUploadUrl` API, uploads the zip, then creates the archive deployment with the Archive Deployments API.
- Corrected from the official docs: the source writes `gcloud apigee archives describe ...`, `gcloud apigee archives update ...` and `gcloud apigee archives delete ...` in its examples; the beta track is required. The source's delete-revision curl ends with `-H "Authorization: Bearer $TOKEN" \`; the operation-status curl ends with ` /`; the create-environment curl has `-d` without a continuation.
- A currently deployed archive revision cannot be deleted; deleting it requires deleting the environment. Deleting a revision or an environment is destructive; try it in a disposable project first.
- Suspected error left as written: the PATCH labels request (omitted here) has no `Content-Type` header; the prose says `build_id` while the example uses `build`.
- Omitted: Console steps, API responses, the list/describe/update/PATCH API forms, and the archive-update response. Machine-generated `gcloud beta apigee archives` pages are in this skill's gcloud reference.
- Distance: Apigee in VS Code local development is covered by other categories of `gcp-apigee`.
- Corrected from the official docs: `mkdir -p /$TEMP/archive/src/main/apigee/environments/$ENV` and `touch /$TEMP/archive/src/main/apigee/environments/$ENV/deployments.json` (leading `/`), while the source later runs `cd $TEMP/archive` (no leading `/`); the paths are the same only when `$TEMP` is an absolute path, so all three commands use `"${TEMP}/archive"`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/deploy/manage-archive-deployments (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [environments-working-with.md](./environments-working-with.md)
- [ui-deploy-new.md](./ui-deploy-new.md)
- [load-balancing-across-backend-servers.md](./load-balancing-across-backend-servers.md)
