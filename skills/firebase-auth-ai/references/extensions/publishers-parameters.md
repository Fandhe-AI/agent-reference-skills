---
source: https://firebase.google.com/docs/extensions/publishers/parameters
---

# Extension parameters

Parameters customize each installed instance of an extension, like environment variables. They are either auto-populated by Firebase or configured by the user at installation.

**Warning:** the Firebase Extensions service is deprecated and will shut down on **March 31, 2027**. Installed extensions keep running, but after that date you can no longer update, reconfigure, or uninstall them with the console or the CLI, or download their configuration. Extension users: see [Migrate as a user](./users-migrate.md). Extension authors: see [Migrate as a publisher](./publishers-migrate.md).

## Signature / Usage

Reference a parameter in functions code with the [`params` module](https://firebase.google.com/docs/functions/config-env#params) (for example `params.defineInt("PARAMETER_NAME")`) or `process.env.PARAMETER_NAME`; in `extension.yaml` and `POSTINSTALL.md` with `${param:PARAMETER_NAME}`. The console shows `POSTINSTALL.md` with the instance's actual values.

User-configured parameters go in the `params` section:

```yaml
# extension.yaml
...

# Parameters (environment variables) for which the user specifies values during installation
params:
  - param: DB_PATH
    label: Realtime Database path
    description: >-
      What is the Realtime Database path where you will write new text
      for sentiment analysis?
    type: string
    validationRegex: ^\S+$
    validationErrorMessage: Realtime Database path cannot contain spaces.
    example: path/to/posts
    required: true

  - param: TEXT_KEY
    label: Key for text
    description: What is the name of the key that will contain text to be analyzed?
    type: string
    default: textToAnalyze
    required: true
```

`options` syntax (for `select` and `multiSelect`):

```yaml
options:
  - label:
    value:
  - label:
    value:
  - label:
    value:
```

Per-resource system settings override the user's instance-wide settings:

```yaml
resources:
- name: high_memory_function
  type: firebaseextensions.v1beta.function
  description: >-
    This function needs at least 1GB of memory!
  properties:
    httpsTrigger: {}
    runtime: nodejs18
    availableMemoryMb: 1024
- name: normal_function
  type: firebaseextensions.v1beta.function
  description: >-
    This function has no special memory requirements. It will use the
    default value, or the value of `firebaseextension.v1beta.function/memory`
  properties:
    httpsTrigger: {}
    runtime: nodejs18
```

## Options / Props

### Auto-populated parameters (immutable)

| Parameter | Description | Format and example |
| --- | --- | --- |
| `PROJECT_ID` | Firebase project ID | `project-123` |
| `DATABASE_URL` | Default Realtime Database URL | `https://project-id-default-rtdb.firebaseio.com` (US) or `https://project-id-default-rtdb.region-code.firebasedatabase.app` |
| `DATABASE_INSTANCE` | Default Realtime Database instance name; usually the project ID or ends in `-default-rtdb` | `project-123` |
| `STORAGE_BUCKET` | Default Cloud Storage bucket | `project-123.firebasestorage.app` |
| `EXT_INSTANCE_ID` | Instance ID, generated from `name` in `extension.yaml`. First instance: the name (users cannot change it). Later instances: `name-4-digit-alphanumeric-hash` (users can change it) | `my-awesome-extension`, `my-awesome-extension-6m31` |

### `params[]` fields

| Field | Type | Description |
| --- | --- | --- |
| `param` (required) | string | Parameter name |
| `label` (required) | string | Short description shown at the prompt |
| `description` (optional) | string | Detailed description; supports markdown |
| `type` (optional) | string | `string` (default, free text), `select` (one entry), `multiSelect` (one or more), `selectResource`, or `secret` |
| `options` (required for `select`, `multiSelect`) | list | Each has `value` (required) and `label` (defaults to `value`). Quote both strings to prevent type conversion |
| `resourceType` (required for `selectResource`) | string | Only Cloud Storage buckets: `storage.googleapis.com/Bucket`. Unknown values are ignored and a `string` input is shown |
| `example` (optional) | string | Example value |
| `validationRegex` (optional, `string` only) | string | Regex, compiled with the Go library RE2 |
| `validationErrorMessage` (optional) | string | Shown when the regex fails |
| `default` (optional) | string | Used if left blank; can be an auto-populated parameter |
| `required` (optional) | boolean | Whether an empty string is rejected; default `true` |
| `immutable` (optional) | boolean | Whether users cannot change it after installation (for example on [reconfigure](./manage-installed-extensions.md)); default `false` |

### System parameters

| Name | Label | Field in `properties` | Description |
| --- | --- | --- | --- |
| `location` | Location | `location` | Deployment region |
| `memory` | Function memory | `availableMemoryMb` | Megabytes per function |
| `timeoutSeconds` | Function timeout | `timeout` | Seconds before timeout |
| `vpcConnectorEgressSettings` | VPC Connector Egress | `vpcConnectorEgressSettings` | Outgoing traffic with a VPC connector |
| `vpcConnector` | VPC Connector | `vpcConnector` | VPC connector to use |
| `minInstances` | Minimum function instances | `minInstances` | Minimum running instances |
| `maxInstances` | Maximum function instances | `maxInstances` | Maximum running instances |
| `ingressSettings` | Ingress Settings | `ingressSettings` | Where incoming traffic is accepted from |
| `labels` | Labels | `labels` | Labels for all resources in the extension |

## Notes

- Source: https://firebase.google.com/docs/extensions/publishers/parameters (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting (retrieved 2026-12-23; the shutdown date and its effects)
- Firebase fills in auto-populated values but **does not provision the products**. Users must enable them (for example set up Cloud Firestore) before installing; say so in `PREINSTALL.md`.
- A project can have several database instances and buckets, so consider asking users which one to use instead of assuming the default.
- `secret` values are stored in [Cloud Secret Manager](https://cloud.google.com/secret-manager/), a paid service that might charge your users; document its use in `PREINSTALL.md`.
- Define a `validationRegex` for `string` parameters. At entry (install, reconfigure, update) the service **does not check** that a database or bucket is set up or that a database path exists. At deployment, the console or CLI displays an error if the database or bucket is not set up; the official page does not say this for a missing database path. Tell users the requirements in `PREINSTALL.md`.
- If you define a location parameter for your functions, give it `immutable`.
- System parameter names are prefixed with `firebaseextensions.v1beta.function/`, and they are not environment variables in your code.
- System parameters are defined automatically for every instance and users can set them at installation; declare values only for special resource needs.
- The official table lists `memory` as the `properties` field; the official example and the `firebase-tools` 16.0.1 emulator use `availableMemoryMb`.
- The `runtime: nodejs18` in the example is old: `firebase-tools` 16.0.1 lists Node.js 18 as `deprecated` with a decommission date of 2025-10-30. It lists Node.js 22 and 24 as `GA`, so use `nodejs22` or `nodejs24`.
- A `default` example using an auto-populated value: `IMG_BUCKET` in [Resize Images](https://github.com/firebase/extensions/blob/master/storage-resize-images/extension.yaml).

## Related

- [Write functions for an extension](./publishers-functions.md)
- [User documentation](./publishers-user-documentation.md)
- [Lifecycle events](./publishers-lifecycle-events.md)
