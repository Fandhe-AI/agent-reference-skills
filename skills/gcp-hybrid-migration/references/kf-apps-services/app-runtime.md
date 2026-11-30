---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/app-runtime
---

# Kf app runtime and VCAP environment variables (Kf 2.11)

The app runtime is the environment apps are executed in. Environment variables are injected by Kubernetes in this order, later values overriding earlier ones with the same name: Space (set by administrators), App (set by developers), System (set by Kf). Bound service credentials arrive in `VCAP_SERVICES`.

## Signature / Usage

### VCAPServices

A JSON object whose keys are service labels and whose values are arrays of `VCAPService` (one per bound service with that label). User provided services are placed under the label `user-provided`.

```text
{
  "mysql": [...],
  "postgresql": [...],
  "user-provided": [...]
}
```

### VCAPService

A single bound service instance.

```text
{
  "binding_name": string,
  "instance_name": string,
  "name": string,
  "label": string,
  "tags": string[],
  "plan": string,
  "credentials": object
}
```

### VCAP_APPLICATION

A JSON object containing metadata about the App.

```json
{
  "application_id": "12345",
  "application_name": "my-app",
  "application_uris": ["my-app.example.com"],
  "limits": {
    "disk": 1024,
    "mem": 256
  },
  "name": "my-app",
  "process_id": "12345",
  "process_type": "web",
  "space_name": "my-ns",
  "uris": ["my-app.example.com"]
}
```

## Options / Props

### Runtime comparison

| | Buildpack Apps | Container Image Apps |
|---|---|---|
| System libraries | Provided by the Stack | Provided in the container |
| Network access | Full access through Envoy sidecar | Full access through Envoy sidecar |
| File system | Ephemeral storage | Ephemeral storage |
| Language runtime | Supplied by the Stack or Buildpack | Built into the container |
| User | Specified by the Stack | Specified on the container |
| Isolation mechanism | Kubernetes Pod | Kubernetes Pod |
| DNS | Provided by Kubernetes | Provided by Kubernetes |

### System environment variables

| Variable | Purpose |
|---|---|
| `CF_INSTANCE_ADDR` | The cluster-visible IP:PORT of the App instance. |
| `CF_INSTANCE_GUID` | The UUID of the App instance. |
| `INSTANCE_GUID` | Alias of `CF_INSTANCE_GUID`. |
| `CF_INSTANCE_INDEX` | The index number of the App instance, this will ALWAYS be 0. |
| `INSTANCE_INDEX` | Alias of `CF_INSTANCE_INDEX`. |
| `CF_INSTANCE_IP` | The cluster-visible IP of the App instance. |
| `CF_INSTANCE_INTERNAL_IP` | Alias of `CF_INSTANCE_IP` |
| `VCAP_APP_HOST` | Alias of `CF_INSTANCE_IP` |
| `CF_INSTANCE_PORT` | The cluster-visible port of the App instance. In Kf this is the same as `PORT`. |
| `DATABASE_URL` | The first URI found in a `VCAP_SERVICES` credential. |
| `LANG` | Required by Buildpacks to ensure consistent script load order. |
| `MEMORY_LIMIT` | The maximum amount of memory in MB the App can consume. |
| `PORT` | The port the App should listen on for requests. |
| `VCAP_APP_PORT` | Alias of `PORT`. |
| `VCAP_APPLICATION` | A JSON structure containing App metadata. |
| `VCAP_SERVICES` | A JSON structure specifying bound services. |

### VCAPService fields

| Field | Type | Description |
|---|---|---|
| `binding_name` | `string` | The name assigned to the service binding by the user. |
| `instance_name` | `string` | The name assigned to the service instance by the user. |
| `name` | `string` | The `binding_name` if it exists; otherwise the `instance_name`. |
| `label` | `string` | The name of the service offering. |
| `tags` | `string[]` | Strings an app can use to identify a service instance. |
| `plan` | `string` | The service plan selected when the service instance was created. |
| `credentials` | `object` | The service-specific credentials needed to access the service instance. |

### VCAP_APPLICATION fields

| Field | Type | Description |
|---|---|---|
| `application_id` | `string` | The GUID identifying the App. |
| `application_name` | `string` | The name assigned to the App when it was pushed. |
| `application_uris` | `string[]` | The URIs assigned to the App. |
| `limits` | `object` | Disk space and memory limits (integers, assumed unit MB) supplied when the App is deployed, on the command line or in the manifest. |
| `name` | `string` | Identical to `application_name`. |
| `process_id` | `string` | The UID identifying the process. Only present in running App containers. |
| `process_type` | `string` | The type of process. Only present in running App containers. |
| `space_name` | `string` | The human-readable name of the Space where the App is deployed. |
| `uris` | `string[]` | Identical to `application_uris`. |

## Notes

- Use the `tags` field to discover services in your App rather than filtering by plan or label, so implementations and providers can be swapped per environment.
- `credentials` is often an object with string keys and values, but the values are allowed to be any type (Open Service Broker API spec).
- Fields in Cloud Foundry's `VCAP_APPLICATION` not supported in Kf: CF-specific and deprecated fields (`cf_api`, `host`, `users`), plus `application_version` (identical to `version`), `organization_id`, `organization_name`, `space_id`, `start` (identical to `started_at`), `started_at_timestamp` (identical to `state_timestamp`).
- Corrected from the official docs: the source's field table gives `plan` the type `string[]`. The schematic `VCAPService` block on the same page writes `"plan": string,`, and the `kf vcap-services` output on the NFS page (https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/nfs-getting-started, retrieved 2026-11-30; see [nfs-getting-started.md](./nfs-getting-started.md)) shows `"plan": "existing"`, a single string, so the table uses `string`.
- The `VCAPServices` and `VCAPService` blocks in the source are schematic (`[...]`, type names instead of values), so they are in `text` fences.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/app-runtime (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [user-provided-services.md](./user-provided-services.md)
- [managed-services.md](./managed-services.md)
- [manifest.md](./manifest.md)
