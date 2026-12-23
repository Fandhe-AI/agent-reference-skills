---
source: https://firebase.google.com/docs/crashlytics/web/get-deobfuscated-reports
---

# Readable stack traces on web

Generate source maps, upload them with the Firebase CLI, and keep them off your public site.

## Signature / Usage

Generate source maps with Next.js:

```typescript
// next.config.ts
import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // Enable browser source map emission for Crashlytics stack trace de-obfuscation
  productionBrowserSourceMaps: true,
  // ... rest of your Next.js configuration
};

export default nextConfig;
```

With Vite:

```typescript
// vite.config.ts
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()],
  build: {
    // Emit sourcemap files for Crashlytics upload
    sourcemap: true,
  },
});
```

With Angular (or set `sourceMap` in `angular.json`):

```bash
ng build --configuration production --source-map
```

Upload:

```bash
firebase crashlytics:sourcemap:upload \
  --project PROJECT_ID \
  --app FIREBASE_APP_ID \
  --debug DIRECTORY
```

Upload in the build script and delete the uploaded files (`dist` for Vite and Angular, `.next` for Next.js).

Adapted (not in the official docs): the fragment is wrapped in braces to be valid JSON.

```json
{
  "scripts": {
    "build": "vite build && firebase crashlytics:sourcemap:upload --project PROJECT_ID --app FIREBASE_APP_ID --clean --debug dist"
  }
}
```

Stop the deployment if source maps remain.

Adapted (not in the official docs): this check is added because the upload command does not fail when single files fail.

```bash
if [ -n "$(find dist -name '*.js.map' -print -quit)" ]; then
  echo "Source maps are still in dist; do not deploy." >&2
  exit 1
fi
```

## Options / Props

| CLI option | Description |
| --- | --- |
| `DIRECTORY` (argument) | Searched recursively for `.js.map` files; `node_modules` and `.git` are skipped |
| `--app` | Firebase App ID, required |
| `--clean` | Deletes each `.js.map` file after its successful upload |
| `--app-version` | Default: Git commit hash, then the version in `package.json` |
| `--location` | Region for registering the files. Default `global` |
| `--bucket-location` | Location of the Cloud Storage bucket. Default `US-CENTRAL1` |

| Role | Needed for |
| --- | --- |
| Owner, Editor, or `roles/firebasetelemetryadmin.admin` | Creating and updating mapping files |
| `roles/storage.objectUser` and `roles/storage.bucketViewer` on the bucket | Upload, if you are not Owner or Editor |
| `storage.buckets.create` on the project | Automatic creation of the bucket |

## Notes

- Public source maps can expose your source code. Delete them before deployment with `--clean`, or deny access to `.js.map` files on the web server.
- In `firebase-tools` 16.0.1 `--clean` keeps files whose upload failed, and the command still ends successfully; it only prints the failed files. Check for remaining files, or block them on the server.
- Bundle file names must contain a content hash, otherwise a new upload replaces the maps of earlier builds. Vite and Next.js do this by default; Angular does it in the default `production` configuration, otherwise set `"outputHashing": "all"`.
- `--app-version` and the app version of the SDK are set separately. Use the same value for both; the official guide does not say what happens if they differ.
- The CLI creates the bucket with a rule that deletes source maps after 180 days (`firebase-tools` 16.0.1).
- Requires Firebase CLI 15.35.0 or later. Crashlytics for web is a preview.
- CLI defaults come from the `firebase-tools` 16.0.1 source.
- Source: https://firebase.google.com/docs/crashlytics/web/get-deobfuscated-reports (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started on web](./web-get-started.md)
- [Troubleshooting](./troubleshooting.md)
