---
source: https://firebase.google.com/docs/remote-config/templates/client
---

# Manage client templates

List, retrieve, roll back, download, validate, and publish versions of the client template.

## Signature / Usage

### Firebase CLI

List versions, get one, download the active template, and roll back:

```bash
firebase remoteconfig:versions:list
firebase remoteconfig:get -v VERSION_NUMBER
firebase remoteconfig:get -o filename
firebase remoteconfig:rollback -v VERSION_NUMBER
```

### Admin SDK for Node.js

Adapted (not in the official docs): the examples use the modular API, because `firebase-admin` 14 has no `admin.remoteConfig()` namespace. Errors reach the caller.

```javascript
const { initializeApp } = require('firebase-admin/app');
const { getRemoteConfig } = require('firebase-admin/remote-config');

initializeApp();

async function listAllVersions() {
  let pageToken;
  do {
    const result = await getRemoteConfig().listVersions({ pageToken });
    result.versions.forEach((version) => {
      console.log('version', JSON.stringify(version));
    });
    pageToken = result.nextPageToken;
  } while (pageToken);
}

async function getVersion6() {
  const template = await getRemoteConfig().getTemplateAtVersion('6');
  console.log('Successfully fetched the template with ETag: ' + template.etag);
  return template;
}

// Takes effect immediately for all apps and users
async function rollbackToVersion6() {
  const template = await getRemoteConfig().rollback('6');
  console.log('Successfully rolled back to template version 6.');
  console.log('New ETag: ' + template.etag);
}
```

### REST API

List versions:

```bash
curl --compressed -D headers -H "Authorization: Bearer token" -X GET https://firebaseremoteconfig.googleapis.com/v1/projects/my-project-id/remoteConfig:listVersions
```

Get a version.

Adapted (not in the official docs): the URL is quoted, so that the shell does not interpret `?`.

```bash
curl --compressed -D headers -H "Authorization: Bearer token" -X GET "https://firebaseremoteconfig.googleapis.com/v1/projects/my-project-id/remoteConfig?version_number=6"
```

Roll back.

Adapted (not in the official docs): `--fail-with-body` (curl 7.76.0 or later) makes HTTP errors visible in the exit code.

```bash
curl --fail-with-body --compressed -D headers -H "Authorization: Bearer token" -H "Content-Type: application/json" -X POST https://firebaseremoteconfig.googleapis.com/v1/projects/my-project-id/remoteConfig:rollback -d '{"version_number": 6}'
```

Download, validate, and publish with the Admin SDK or REST: see [Modify templates programmatically](./automate-rc.md).

## Options / Props

| Task | Console (Remote Config) | CLI | Admin SDK | REST |
| --- | --- | --- | --- | --- |
| List versions | Change history page | `remoteconfig:versions:list` | `listVersions()` | `GET remoteConfig:listVersions` |
| Get a version | Change history; Compare with selected version | `remoteconfig:get -v` | `getTemplateAtVersion()` | `GET remoteConfig?version_number=N` |
| Roll back | Change history | `remoteconfig:rollback -v` | `rollback()` | `POST remoteConfig:rollback` |
| Delete a version | Change history, More, Delete | none | none | none |
| Download | Menu, Download current config file | `remoteconfig:get -o` | `getTemplate()` | `GET remoteConfig` |
| Validate | Automatic when publishing | Automatic when publishing | `validateTemplate()` | `PUT remoteConfig?validate_only=true` |
| Publish | Menu, Publish from a file | `firebase deploy --only remoteconfig` | `publishTemplate()` | `PUT remoteConfig` |
| Defaults only | Menu, Download default values | none | none | `GET remoteConfig:downloadDefaults?format=JSON` |

## Notes

- A rollback and a publish take effect immediately for all apps and users. A rollback from version 10 to 6 creates version 11 with the content of version 6.
- Publishing replaces the whole template. Fetch the latest version first and keep `experimentValue`, `rolloutValue`, and `personalizationValue`; otherwise experiments and rollouts stop and personalizations are deleted.
- For another project, first remove experiments, rollouts, and personalizations. App IDs and audiences used in conditions must exist there, and Analytics must be enabled if conditions rely on it.
- Validation finds duplicate keys, invalid or missing conditions, and malformed ETags. A successful validation returns an ETag with the suffix `-0`; use the original ETag for publishing.
- Parameters with "Use in-app default" have empty values in the downloaded defaults.
- Up to 300 versions per template type are stored, and versions older than 90 days are deleted, except the active one.
- Official text corrections: the rollback example logs an undefined variable `e` in its `catch` handler; the sample version list uses names such as `version_number` and `origin`, while the REST definition (revision 20261215) returns `versionNumber` and `updateOrigin`; the validation section names 2,000 parameters as the limit, while [Quotas and limits](./quotas-limits.md) says 3,000 per template type.
- `listVersions()` returns pages (`pageSize` 1 to 300), so the example follows `nextPageToken`.
- `firebase deploy --only remoteconfig` publishes the template file named in `firebase.json`. In `firebase-tools` 16.0.1 it reads a new ETag just before publishing, so it can overwrite changes made since you downloaded the file.
- Source: https://firebase.google.com/docs/remote-config/templates/client (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Templates and versioning](./templates.md)
- [Modify templates programmatically](./automate-rc.md)
- [Manage server templates](./templates-server.md)
