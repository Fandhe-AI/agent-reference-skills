---
source: https://docs.cloud.google.com/service-infrastructure/docs/polling-operations
---

# Polling long-running operations

How to poll the long-running operation resources returned by Service Infrastructure methods that take a substantial time to complete, such as `service.rollouts.create`. When an operation is done, its `done` field is set to true.

## Signature / Usage

Repeatedly invoke `operations.get` with a recommended 10 seconds backoff until the operation is done. `gcurl` is the alias defined in the Service Management getting-started page; replace the example operation name with the `name` of the operation you received:

```bash
# This is an example of getting a pending `Operation` resource.
gcurl https://servicemanagement.googleapis.com/v1/operations/rollouts.endpointsapis.appspot.com:2016-07-16r2
```

Pending response shown in the source (`status` is `In_PROGRESS`, `progressPercentage` is 0):

```text
{
  "name": "operations/rollouts.endpointsapis.appspot.com:2016-07-16r2",
  "metadata": {
    "@type": "type.googleapis.com/google.api.servicemanagement.v1.OperationMetadata",
    "resourceNames": [
      "services/endpointsapis.appspot.com/rollouts/2016-07-16r2"
    ],
    "steps": [
      {
        "description": "update Service Controller",
        "status": "In_PROGRESS"
      }
    ],
    "progressPercentage": 0,
    "startTime": "2016-07-16T00:56:55.737Z",
  }
  "response": {
  "@type": "type.googleapis.com/google.api.servicemanagement.v1.Rollout",
  "rolloutId": "2016-07-16r2",
  "createTime": "2016-07-16T00:56:55.724Z",
  "serviceSelectionStrategy": {
    "serviceConfigIds": [
      "2016-07-16r1"
    ]
  },
  "serviceName": "endpointsapis.appspot.com"
}
```

Done response shown in the source (the same request later; `done` is true and `progressPercentage` is 100):

```text
{
  "name": "operations/rollouts.endpointsapis.appspot.com:2016-07-16r2",
  "metadata": {
    "@type": "type.googleapis.com/google.api.servicemanagement.v1.OperationMetadata",
    "resourceNames": [
      "services/endpointsapis.appspot.com/rollouts/2016-07-16r2"
    ],
    "steps": [
      {
        "description": "update Service Controller",
        "status": "Done"
      }
    ],
    "progressPercentage": 100,
    "startTime": "2016-07-16T00:56:55.737Z",
  }
  "done": true,
  "response": {
  "@type": "type.googleapis.com/google.api.servicemanagement.v1.Rollout",
  "rolloutId": "2016-07-16r2",
  "createTime": "2016-07-16T00:56:55.724Z",
  "serviceSelectionStrategy": {
    "serviceConfigIds": [
      "2016-07-16r1"
    ]
  },
  "serviceName": "endpointsapis.appspot.com"
}
```

## Options / Props

| Field | Meaning in the example |
|---|---|
| `done` | Set to true when the operation is finished |
| `metadata.steps[]` | Steps of the operation with `description` and `status` |
| `metadata.progressPercentage` | 0 while pending, 100 when done |
| `response` | The resulting resource (here a `Rollout`) |

## Notes

- Polling interval: a recommended 10 seconds backoff between `operations.get` calls.
- The responses above are output copied from the source, including its missing commas and trailing commas and the `In_PROGRESS` / `Done` spellings, so they are shown in `text` fences.
- You typically meet long-running operations through the Service Management API; the Service Consumer Management API also provides `operations.get` for its own operations (see the quota override page).
- Boundary: the generated Service Management / Service Consumer Management REST pages are covered by `gcp-foundation`.
- Source: https://docs.cloud.google.com/service-infrastructure/docs/polling-operations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [rollout.md](./rollout.md)
- [manage-consumer-quota.md](./manage-consumer-quota.md)
- [manage-config.md](./manage-config.md)
