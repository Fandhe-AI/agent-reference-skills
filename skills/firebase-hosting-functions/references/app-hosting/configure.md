---
source: https://firebase.google.com/docs/app-hosting/configure
---

# Configure a backend

Set environment variables and secrets, Cloud Run settings, build overrides, and manage backends.

## Signature / Usage

Create `apphosting.yaml` in the app root (safe to commit, because secrets are referenced, not stored), by hand or with the command below. The command needs the Blaze plan; it also enables APIs, creates a backend (the default choice) or links an existing one, and writes `firebase.json`:

```bash
firebase init apphosting
```

```yaml
# Settings for Cloud Run
runConfig:
  minInstances: 2
  maxInstances: 100
  concurrency: 100
  cpu: 2
  memoryMiB: 1024

# Environment variables and secrets
env:
  - variable: STORAGE_BUCKET
    value: mybucket.firebasestorage.app
    availability:
      - BUILD
      - RUNTIME

  - variable: API_KEY
    secret: myApiKeySecret

    # Same as API_KEY above but with a pinned version.
  - variable: PINNED_API_KEY
    secret: myApiKeySecret@5

    # Same as API_KEY above but with the long form secret reference as defined by Cloud Secret Manager.
  - variable: VERBOSE_API_KEY
    secret: projects/test-project/secrets/secretID

    # Same as API_KEY above but with the long form secret reference with pinned version.
  - variable: PINNED_VERBOSE_API_KEY
    secret: projects/test-project/secrets/secretID/versions/5
```

### Environment variables and secrets

Use `value` for non-sensitive configuration (visible to all project members) and `secret` for API keys, tokens, and passwords, backed by Cloud Secret Manager. You can also set them in the console (backend creation or **Settings > Environment**; save and deploy, or just save for the next rollout). **Console values always override `apphosting.yaml`.**

```yaml
env:
  # Standard environment variables
  - variable: PUBLIC_API_URL
    value: https://api.example.com
    availability:
      - BUILD
      - RUNTIME
  - variable: FEATURE_FLAG_NEW_UI
    value: "true"

  # Secret references backed by Cloud Secret Manager
  - variable: DATABASE_URL
    secret: projects/PROJECT_ID/secrets/db-connection-string/versions/latest
  - variable: GEMINI_API_KEY
    secret: myGeminiApiKeySecret@1
```

Read them as environment variables:

Adapted (not in the official docs): the response status is checked before the body is parsed.
```javascript
// Accessing a standard environment variable
const apiUrl = process.env.PUBLIC_API_URL;

// Accessing a secret
const apiKey = process.env.GEMINI_API_KEY;

export async function fetchData() {
  const response = await fetch(`${apiUrl}/data`, {
    headers: {
      'Authorization': `Bearer ${apiKey}`
    }
  });
  if (!response.ok) {
    throw new Error(`Request failed: ${response.status}`);
  }
  return response.json();
}
```

Server-side code can read all of them. To expose a standard variable to the browser, follow the framework convention such as the `NEXT_PUBLIC_` prefix:

```yaml
env:
  - variable: NEXT_PUBLIC_STORAGE_BUCKET
    value: mybucket.firebasestorage.app
    availability:
      - BUILD
      - RUNTIME
```

**Never prefix a secret with `NEXT_PUBLIC_`** or another public prefix; it ends up in the client bundle.

### Variable hierarchy

1. Firebase console
2. `apphosting.<env>.yaml` ([multiple environments](./multiple-environments.md))
3. `apphosting.yaml`
4. Firebase system variables: `FIREBASE_CONFIG`, `FIREBASE_WEBAPP_CONFIG`, and the host and port variables that the adapters set for SSR apps

Values set in the console override both `apphosting.yaml` and `dotenv` files. Next.js `dotenv` files work. You can also paste a whole `dotenv` file into the first **Key** field of the console form.

`FIREBASE_CONFIG` (build and runtime, set when `appId` is set on the backend) configures a no-argument Admin SDK `initializeApp()`:

Corrected: the official sample wraps the bucket name in backticks, which is removed.
```json
{
  "databaseURL": "https://DATABASE_NAME.firebaseio.com",
  "storageBucket": "PROJECT_ID.firebasestorage.app",
  "projectId": "PROJECT_ID"
}
```

`FIREBASE_WEBAPP_CONFIG` (build only) is read by the JS SDK `postinstall` script ([details](./firebase-sdks.md)):

Corrected: the official sample has backticks around the bucket name and a trailing `</span>`; both are removed.
```json
{
  "apiKey": "API_KEY",
  "appId": "APP_ID",
  "authDomain": "AUTH_DOMAIN.firebaseapp.com",
  "databaseURL": "https://DATABASE_NAME.firebaseio.com",
  "messagingSenderId": "PROJECT_NUMBER",
  "projectId": "PROJECT_ID",
  "storageBucket": "PROJECT_ID.firebasestorage.app"
}
```

### Secrets

Secrets are read at rollout. By default the version is pinned to the latest one at build time; pin explicitly with `@VERSION`:

```yaml
env:
  - variable: PINNED_API_KEY
    secret: myApiKeySecret@5
```

`firebase apphosting:secrets:set` creates a secret, prompts for permissions, and can add the reference to `apphosting.yaml`. For secrets created in the console or with `gcloud`, grant access:

Corrected: the official command has no `--backend` or `--emails` flag, and `firebase-tools` 16.0.1 rejects it.
```bash
firebase apphosting:secrets:grantaccess SECRET_NAME --backend BACKEND_ID
```

Prefer this command: it grants every role that App Hosting needs. With `gcloud`, make the same three grants on the secret. `BACKEND_SERVICE_ACCOUNT` is the backend's service account, by default `firebase-app-hosting-compute@PROJECT_ID.iam.gserviceaccount.com`:

Corrected: the official command grants `secretAccessor` only to the App Hosting service agent, not to the account that runs the container.
```bash
gcloud secrets add-iam-policy-binding SECRET_NAME \
    --member="serviceAccount:BACKEND_SERVICE_ACCOUNT" \
    --role="roles/secretmanager.secretAccessor"
gcloud secrets add-iam-policy-binding SECRET_NAME \
    --member="serviceAccount:BACKEND_SERVICE_ACCOUNT" \
    --role="roles/secretmanager.viewer"
gcloud secrets add-iam-policy-binding SECRET_NAME \
    --member="serviceAccount:service-PROJECT_NUMBER@gcp-sa-apphosting.iam.gserviceaccount.com" \
    --role="roles/secretmanager.secretVersionManager"
```

### Build, run, and output overrides

Adapted (not in the official docs): `--no-lint` is removed from `buildCommand`, because Next.js 16 exits with an error on it.
```yaml
scripts:
  buildCommand: next build
  runCommand: node dist/index.js
```

The build override takes precedence over other build commands, **opts out of the framework adapters** and their optimizations. To keep the adapters, change the build script in `package.json` instead. App Hosting deletes output files that the framework marks as unused; override with:

```yaml
outputFiles:
  serverApp:
    include: [dist, server.js]
```

`include: [.]` keeps all files.

### VPC access

```yaml
runConfig:
  vpcAccess:
    egress: PRIVATE_RANGES_ONLY # Default value
    networkInterfaces:
      # Specify at least one of network and/or subnetwork
      - network: my-network-id
        subnetwork: my-subnetwork-id
```

```yaml
runConfig:
  vpcAccess:
    egress: ALL_TRAFFIC
    connector: connector-id
```

See [Connect to a VPC network](./vpc-network.md).

### Manage backends

The first backend must be created by a project Owner; App Hosting Admins can create more. To list all organization repositories you need the Organization Admin role in GitHub.

```bash
firebase apphosting:backends:create --project PROJECT_ID
```

Delete a backend (this disables its domains and deletes the Cloud Run service):

```bash
firebase apphosting:backends:delete BACKEND_ID --project PROJECT_ID
```

Then, optionally, delete the image of this backend (only this one) in `firebaseapphosting-images` in Artifact Registry, and delete the secrets with `apphosting` in the name after checking that no other backend uses them.

## Options / Props

| `runConfig` field | Default | Description |
| --- | --- | --- |
| `cpu` | `1` | CPUs per serving instance |
| `memoryMiB` | `512` | Memory per instance in MiB |
| `maxInstances` | `100` (and quota) | Maximum containers |
| `minInstances` | `0` | Containers kept alive |
| `concurrency` | `80` | Maximum requests per instance |
| `cpuAlwaysAllocated` | `false` | CPU allocated even without requests |

| `env` field | Description |
| --- | --- |
| `variable` | Environment variable name |
| `value` | Plain-text value |
| `secret` | Secret reference: short name (`name`, `name@1`) or `projects/PROJECT_ID/secrets/SECRET_ID/versions/VERSION` |
| `availability` | `BUILD`, `RUNTIME`, or both (default). Only settable in `apphosting.yaml` |

## Notes

- `cpu`, `memoryMiB`, and `concurrency` have interdependent limits; for example fractional CPU requires concurrency `1`. See the Cloud Run [CPU](https://cloud.google.com/run/docs/configuring/services/cpu#cpu-memory) and [memory](https://cloud.google.com/run/docs/configuring/services/memory-limits#cpu-minimum) limits.
- Reserved keys that must not appear in `env`: empty string, keys containing `=`, keys starting with `X_FIREBASE_`, `X_GOOGLE_`, or `CLOUD_RUN_`, `PORT`, `K_SERVICE`, `K_REVISION`, `K_CONFIGURATION`, duplicates, and the variables of the [Cloud Run runtime contract](https://cloud.google.com/run/docs/reference/container-contract#env-vars). Do not depend on variables that you did not set; prefix your own keys.
- Viewers can read settings but cannot edit them. Users without Secret Manager permissions cannot add or change secrets in the console.
- Adapted: the official `scripts` example runs `next build --no-lint`. Next.js 16 removed the option and `next build` exits with an error when it is passed ([upgrade guide](https://nextjs.org/docs/app/guides/upgrading/version-16), checked against the `next` 16.5.3 CLI), so the example omits it. On Next.js 15 and earlier, add `--no-lint` to skip linting during the build.
- The CLI commands `apphosting:backends:create` and `delete` need `firebase-tools` 13.15.4 or later.
- Corrected: the official page repeats the "Variable hierarchy" section and writes `firebase_config json` and `firebase_webapp_config` there; the two sections are merged and use `FIREBASE_CONFIG` and `FIREBASE_WEBAPP_CONFIG`.
- Adapted: the `fetchData` example checks `response.ok`, because `fetch` does not reject on HTTP error statuses.
- Corrected: the `FIREBASE_CONFIG` and `FIREBASE_WEBAPP_CONFIG` samples have leftover markup on the official page : backticks inside the bucket name string (a wrong value) in both, and a trailing `</span>` in the second one, which makes that JSON invalid.
- Corrected: the official `apphosting:secrets:grantaccess` command names no backend or user. `firebase-tools` 16.0.1 requires `--backend` or `--emails`.
- Corrected: the `gcloud` grants follow `firebase-tools` 16.0.1 (`lib/apphosting/secrets/index.js`), which gives `secretAccessor` to the build and run service accounts, `viewer` to the build service account, and `secretVersionManager` to the service agent. Cloud Run requires `secretAccessor` on the [service identity](https://docs.cloud.google.com/run/docs/configuring/services/secrets).
- Source: https://firebase.google.com/docs/app-hosting/configure (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Deploy multiple environments](./multiple-environments.md)
- [Integrate Firebase SDKs](./firebase-sdks.md)
- [Connect to a VPC network](./vpc-network.md)
