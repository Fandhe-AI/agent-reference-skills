---
source: https://firebase.google.com/docs/hosting/api-deploy
---

# Deploy to your site using the Hosting REST API

Deploy programmatically (scheduled deploys, IDE integration, generated content): create a version, upload gzipped files by SHA256 hash, finalize, and release.

## Signature / Usage

Enable the [Firebase Hosting API](https://console.cloud.google.com/apis/library/firebasehosting.googleapis.com?project=_) for your project. See the [REST reference](https://firebase.google.com/docs/reference/hosting/rest).

### Get an access token

Retrieve a short-lived OAuth 2.0 access token with a service account and the [Google Auth Library](https://github.com/googleapis?q=auth):

Adapted (not in the official docs): `google.auth.JWT` from the `googleapis` package is replaced with `JWT` from `google-auth-library` in its current object form, the scope is defined, and the key path comes from an environment variable that is checked and resolved against the current directory.
```javascript
const path = require('node:path');
const {JWT} = require('google-auth-library');

const keyPath = process.env.GOOGLE_APPLICATION_CREDENTIALS;
if (!keyPath) {
  throw new Error('GOOGLE_APPLICATION_CREDENTIALS is not set');
}
const key = require(path.resolve(keyPath));

async function getAccessToken() {
  const client = new JWT({
    email: key.client_email,
    key: key.private_key,
    scopes: ['https://www.googleapis.com/auth/firebase'],
  });
  const tokens = await client.authorize();
  return tokens.access_token;
}
```

Project members with the Admin or Editor role can also use access tokens with the appropriate scope.

### Ensure that a default Hosting site exists

Check with [`sites.list`](https://firebase.google.com/docs/reference/hosting/rest/v1beta1/projects.sites/list); a site with `"type": "DEFAULT_SITE"` is the default:

Adapted (not in the official docs): the command is joined with line continuations.
```bash
curl -H "Content-Type: application/json" \
  -H "Authorization: Bearer ACCESS_TOKEN" \
  "https://firebasehosting.googleapis.com/v1beta1/projects/PROJECT_ID/sites"
```

If there is none, create one. A `SITE_ID` is a valid hostname label of at most 30 characters, globally unique within Firebase; the project ID is often recommended.

Adapted (not in the official docs): `-X POST` is added and the URL is quoted.
```bash
curl -H "Content-Type: application/json" \
  -H "Authorization: Bearer ACCESS_TOKEN" \
  -X POST \
  "https://firebasehosting.googleapis.com/v1beta1/projects/PROJECT_ID/sites?siteId=SITE_ID"
```

The response:

```
{
  "name": "projects/PROJECT_ID/sites/SITE_ID",
  "defaultUrl": "https://SITE_ID.web.app",
  "type": "DEFAULT_SITE"
}
```

If the ID is `reserved by another project` (HTTP 400), use the suggested or another string.

### Create a new version

Optionally pass a [serving configuration](https://firebase.google.com/docs/reference/hosting/rest/v1beta1/sites.versions#servingconfig):

```
curl -H "Content-Type: application/json" \
       -H "Authorization: Bearer ACCESS_TOKEN" \
       -d '{
             "config": {
               "headers": [{
                 "glob": "**",
                 "headers": {
                   "Cache-Control": "max-age=1800"
                 }
               }]
             }
           }' \
https://firebasehosting.googleapis.com/v1beta1/sites/SITE_ID/versions
```

The response contains the version name `sites/SITE_ID/versions/VERSION_ID` with status `CREATED`.

### Specify the files to deploy

List *all* files of the new version, including unmodified ones from earlier versions, identified by the SHA256 hash of each gzipped file. A file can be at most 2 GB, and one request accepts at most 1000 hashes (call repeatedly to add more).

```
gzip file1 && gzip file2 && gzip file3
```

```
cat file1.gz | openssl dgst -sha256

66d61f86bb684d0e35f94461c1f9cf4f07a4bb3407bfbd80e518bd44368ff8f4
```

Adapted (not in the official docs): the shell prompt is removed.
```bash
curl -H "Content-Type: application/json" \
  -H "Authorization: Bearer ACCESS_TOKEN" \
  -d '{
        "files": {
          "/file1": "66d61f86bb684d0e35f94461c1f9cf4f07a4bb3407bfbd80e518bd44368ff8f4",
          "/file2": "490423ebae5dcd6c2df695aea79f1f80555c62e535a2808c8115a6714863d083",
          "/file3": "59cae17473d7dd339fe714f4c6c514ab4470757a4fe616dfdb4d81400addf315"
        }
      }' \
  "https://firebasehosting.googleapis.com/v1beta1/sites/SITE_ID/versions/VERSION_ID:populateFiles"
```

The response lists what must be uploaded, and the upload URL:

```
{
  "uploadRequiredHashes": [
    "490423ebae5dcd6c2df695aea79f1f80555c62e535a2808c8115a6714863d083",
    "59cae17473d7dd339fe714f4c6c514ab4470757a4fe616dfdb4d81400addf315"
  ],
  "uploadUrl": "https://upload-firebasehosting.googleapis.com/upload/sites/SITE_ID/versions/VERSION_ID/files"
}
```

### Upload required files

Append `/` and the file hash to `uploadUrl`, and upload each listed file. Success returns `200 OK`:

```
curl -H "Authorization: Bearer ACCESS_TOKEN" \
       -H "Content-Type: application/octet-stream" \
       --data-binary @./file2.gz \
https://upload-firebasehosting.googleapis.com/upload/sites/SITE_ID/versions/VERSION_ID/files/FILE_HASH
```

### Finalize the version

Adapted (not in the official docs): the query parameter is `updateMask` and the URL is quoted.
```bash
curl -H "Content-Type: application/json" \
  -H "Authorization: Bearer ACCESS_TOKEN" \
  -X PATCH \
  -d '{"status": "FINALIZED"}' \
  "https://firebasehosting.googleapis.com/v1beta1/sites/SITE_ID/versions/VERSION_ID?updateMask=status"
```

Check that the returned `status` is `FINALIZED`.

### Release the version

Call [`releases.create`](https://firebase.google.com/docs/reference/hosting/rest/v1beta1/sites.releases/create):

Adapted (not in the official docs): a missing line continuation is added and the URL is quoted.
```bash
curl -H "Authorization: Bearer ACCESS_TOKEN" \
  -X POST \
  "https://firebasehosting.googleapis.com/v1beta1/sites/SITE_ID/releases?versionName=sites/SITE_ID/versions/VERSION_ID"
```

The response is a release with `"type": "DEPLOY"`. The files are then served at `https://SITE_ID.web.app/file1` (and the `firebaseapp.com` domain), and the release appears in the Hosting dashboard.

## Notes

- A service account key and an access token are secrets: never commit them, and keep them out of logs and shell history.
- A release replaces the live content of the site; verify `SITE_ID` and `VERSION_ID` first.
- Corrected: the official `sites.create` command sends a `GET` (no `-X POST`), the raw `sites.list` request uses `POST` although the method is `GET`, the `releases.create` command misses a line continuation, and the query parameter is written `update_mask` instead of `updateMask`.
- Omitted: the raw HTTPS request forms (the `curl` commands cover them), and the Python and Java token samples.
- Creating the first Hosting site makes it the default site; see [FAQ and troubleshooting](./faq-and-troubleshooting.md).
- Source: https://firebase.google.com/docs/hosting/api-deploy (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Set up multiple sites](./multisites.md)
- [Manage channels, releases, and versions](./manage-hosting-resources.md)
