---
source: https://docs.cloud.google.com/service-infrastructure/docs/rollout
---

# Rolling out service configurations

How to use the Service Management API to roll out a service configuration gradually, so a bad configuration has limited impact: create a canary rollout with a traffic split, check it, promote it to 100%, roll back, and view rollout history.

## Signature / Usage

Updating the configuration of a production service is risky. You can deploy multiple configuration versions and define how they are used at runtime by calling `services.rollouts.create`. At most **5** service configurations can be rolled out at a time. Before running the examples, complete the setup in the Service Management getting-started page; `gcurl` is the alias defined there.

The examples assume `endpointsapis.appspot.com` currently uses service configuration `old` and you want to move to `new`.

### Canary rollout with 10% of traffic

Adapted (not in the official docs): removed the `$ ` shell prompt from the command lines so the block can be pasted into a shell as is.

```bash
# Create rollout to test the new configuration with 10% traffic.
gcurl -d '{
  "rolloutId": "canary-rollout",
  "serviceName": "endpointsapis.appspot.com",
  "trafficPercentStrategy": {
    "percentages": {
      "new": 10,
      "old": 90
    }
  }
}' https://servicemanagement.googleapis.com/v1/services/endpointsapis.appspot.com/rollouts
```

### Get the rollout status

Substitute your own rollout ID:

Adapted (not in the official docs): removed the `$ ` shell prompt from the command lines so the block can be pasted into a shell as is.

```bash
# Get rollout status of `operations/rollouts.endpointsapis.appspot.com:canary-rollout`.
gcurl https://servicemanagement.googleapis.com/v1/operations/rollouts.endpointsapis.appspot.com:canary-rollout
```

Response shown in the source (after completion):

```text
{
  "name": "operations/rollouts.endpointsapis.appspot.com:canary-rollout",
  "metadata": {
    "@type": "type.googleapis.com/google.api.servicemanagement.v1.OperationMetadata",
    "resourceNames": [
      "services/endpointsapis.appspot.com/rollouts/canary-rollout"
    ],
    "steps": [
      {
        "description": "update Service Controller",
        "status": "DONE"
      }
    ],
    "progressPercentage": 100,
    "startTime": ...
  },
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.api.servicemanagement.v1.Rollout",
    "rolloutId": "canary-rollout",
    "createTime": ...
    "status": "SUCCESS",
    "trafficPercentStrategy": {
      "percentages": {
        "old": 90,
        "new": 10,
      }
    },
    "serviceName": "endpointsapis.appspot.com"
  }
}
```

### Promote to 100% of traffic

Adapted (not in the official docs): the trailing comma after `"new": 100` is removed so the request body is valid JSON. The `$ ` shell prompt is also removed from the command lines so the block can be pasted into a shell as is.

```bash
# Create rollout to let new configuration serve 100% traffic.
gcurl -d '{
  "rolloutId": "full-rollout",
  "serviceName": "endpointsapis.appspot.com",
  "trafficPercentStrategy": {
    "percentages": {
      "new": 100
    }
  }
}' https://servicemanagement.googleapis.com/v1/services/endpointsapis.appspot.com/rollouts
```

### Roll back to the old configuration

Adapted (not in the official docs): the trailing comma after `"old": 100` is removed so the request body is valid JSON. The `$ ` shell prompt is also removed from the command lines so the block can be pasted into a shell as is.

```bash
# Rollback to the old configuration.
gcurl -d '{
  "rolloutId": "rollout-to-old",
  "serviceName": "endpointsapis.appspot.com",
  "trafficPercentStrategy": {
    "percentages": {
      "old": 100
    }
  }
}' https://servicemanagement.googleapis.com/v1/services/endpointsapis.appspot.com/rollouts
```

### View rollout history

Adapted (not in the official docs): removed the `$ ` shell prompt from the command lines so the block can be pasted into a shell as is.

```bash
# List rollout history for `endpointsapis.appspot.com`.
gcurl https://servicemanagement.googleapis.com/v1/services/endpointsapis.appspot.com/rollouts
```

## Options / Props

| Field | Value in the examples | Description |
|---|---|---|
| `rolloutId` | `canary-rollout`, `full-rollout`, `rollout-to-old` | Identifier of the rollout |
| `serviceName` | `endpointsapis.appspot.com` | The managed service |
| `trafficPercentStrategy.percentages` | `{"new": 10, "old": 90}` | Map from service configuration ID to traffic percentage |

## Notes

- Corrected from the official docs: the `full-rollout` and `rollout-to-old` request bodies contained `"new": 100,` and `"old": 100,` (trailing commas inside the JSON), which is not valid JSON.
- The status response above is output copied from the source, including its `...` elisions and trailing comma, so it is shown in a `text` fence; the other responses in the source (create responses and the history listing) are omitted.
- Service Infrastructure creates the rollout as a long-running operation; see the polling-operations page for polling.
- Boundary: the generated Service Management REST pages are covered by `gcp-foundation`.
- Source: https://docs.cloud.google.com/service-infrastructure/docs/rollout (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source writes the shell commands with a leading `$ ` prompt; the prompt is removed so each block can be copied and run as is (no output lines are mixed into these blocks).

## Related

- [manage-config.md](./manage-config.md)
- [polling-operations.md](./polling-operations.md)
- [service-management-getting-started.md](./service-management-getting-started.md)
