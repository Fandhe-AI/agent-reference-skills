---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/sync-logs
---

# Apigee hybrid Synchronizer logs (v1.17)

Applies to Apigee hybrid v1.17. View Synchronizer logs with `kubectl logs`. The tables below explain the log fields, common log entries, the start-up error codes (`sync.*`) and the runtime errors, and how to call the contracts API to diagnose contract download failures.

## Signature / Usage

### View Synchronizer logs

```bash
kubectl logs -n APIGEE_NAMESPACE apigee-synchronizer-apigee-example-test
```

Example log line:

```text
2019-02-05 00:00:59,098 org:hybrid env:test target: action:SYNC context-id: mode: Apigee-Timer-5 INFO  CONFIG-CHANGE - SyncContext.syncUpStream() : Upstream sync started with https://apigee.googleapis.com
```

### Diagnose contract download failures

If you see "upstream contract poll" in an error message, call the contract API and check the details; replace `org` and `env` in the path with your organization and environment names. The calls send an OAuth 2.0 access token from `gcloud auth print-access-token`; the contracts path is not in the Apigee v1 Discovery document, so it is not confirmed that this endpoint accepts the token (see Notes); for `401` and `403` errors, see the tables below. The contract is the entire collection of data that the Synchronizer downloads from the management plane.

No data residency:

Adapted (not in the official docs): the call sends an OAuth 2.0 access token in an `Authorization: Bearer` header instead of `-u username`, and the URL is quoted.

```bash
curl "https://apigee.googleapis.com/v1/organizations/org/environments/env/contracts/1.0" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)"
```

Data residency (`CONTROL_PLANE_LOCATION` is the location for your control plane data):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. Also, the call sends an OAuth 2.0 access token in an `Authorization: Bearer` header instead of `-u username`.

```bash
curl "https://${CONTROL_PLANE_LOCATION}-apigee.googleapis.com/v1/organizations/org/environments/env/contracts/1.0" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)"
```

## Options / Props

### Log fields

| Field | Indicates |
|-------|-----------|
| `org:` | Organization name |
| `env:` | Environment name |
| `target:` | Path of entity to which the log entry represents |
| `action:` | Action SYNC=Upstream sync action REPLICATE=Replicate/download action |
| `context-id:` | The contract version wherever applicable |

### Log entries

| Log entry (abbreviated to the message part) | What does it mean |
|---------------------------------------------|-------------------|
| `SyncContext.syncUpStream() : Upstream sync started with http://localhost:8080` | Upstream poll was started for the org and environment and given management plane URL |
| `ManagementServerBasedReplicationContext.getContract() : Upstream contract poll returned 200` | Contract was received successfully |
| `ManagementServerBasedReplicationContext.getContract() : Received a new contract version 20190121.090851.339` | A contract version was received |
| `ConfigReplicator.startReplication() : Replication started` | Indicates Replication start. MDC fields indicate the details about what is being replicated |
| `ConfigReplicator.startReplication() : Replication complete` | Indicates Replication finished. MDC fields indicate the details about what is being replicated |
| `ERROR CONFIG-CHANGE - ConfigReplicator.startReplication() : Replication failed` | Indicates a replication error |
| `SyncContext.syncUpStream() : Upstream sync finished in 4 seconds` | Indicates end of a sync cycle and also provides time taken to sync |
| `Upstream contract poll returned 304` | Indicates that a newer contract was not available |
| `Upstream contract poll returned error 0` | Indicates that the management plane was not reachable |
| `Upstream contract poll returned error 404` | Indicates that the management plane returned a 404 response for the contract |
| `Upstream contract poll returned error 403` | Indicates that environment being polled for is not hybrid-enabled |
| `Upstream contract poll returned error 401` | Supplied credentials has some issues |

### Synchronizer fails to start: error codes (`sync.<error-code>`)

| Error code | Reason | Remedy |
|------------|--------|--------|
| `sync.NullOrEmptyConfig` | Message: Null or empty config supplied via com.apigee.sync.config. The Synchronizer's configuration properties were not supplied properly. | Make sure all configuration properties are populated with appropriate values. |
| `sync.ConfigFileNotFound` | The Synchronizer was set to read its configuration properties from a file but the file could not be loaded | Make sure the file is available and accessible during Synchronizer bootup |
| `sync.IncorrectSettings` | One or more required configuration properties are missing or have values outside the expected range; the error has details about the property. | Fix the setting to include the required block |
| `sync.ReplicationRootDoesNotExist` | The Synchronizer was supplied with a replication root which does not exist | Make sure the supplied root folder exists and is writeable |
| `sync.ReadOnlyReplicationRoot` | The supplied replication root does not have write permissions | Make sure the supplied root folder exists and is writeable |
| `sync.ReplicationRootNotADir` | The supplied replication root is possibly a file | Make sure the supplied root folder exists and is writeable |
| `sync.InvalidControlPlaneURL` | The Synchronizer was supplied with a config URL which is empty | Make sure the supplied root folder exists and is writeable (as the source writes it) |
| `sync.InvalidControlPlaneSubscriptionURL` | Incorrect, incomplete, or empty config URL for subscription creation. | Correct the URL to a valid config URL for pub/sub subscription creation to handle signals from control plane. |
| `sync.InvalidControlPlaneUnsubscriptionURL` | Incorrect, incomplete, or empty config URL for subscription deletion. | Correct the URL to a valid config URL for pub/sub subscription deletion to handle signals from control plane. |
| `sync.CannotCreateEnvironmentFolder` | The Synchronizer tried to create a folder for replicating environment qa but could not create it | Make sure the replication root does not have a conflicting path with the same name which is either read-only of a file |
| `sync.DuplicateEnvironmentEntries` | The same environment was added multiple times in the configuration. | Every environment can be specified only once. |
| `sync.DiskExceedsAllowedCapacity` | The supplied storage disk is already at threshold capacity supplied via the configuration properties. | Make sure there is enough disk space or check if the storage settings can be tweaked to allow more disk space. |
| `sync.OwnershipClaimFailed` | Synchronizer tried to claim ownership on the environment folder but failed | Every Synchronizer first tries to make sure it is a sole writer to the file system. The error indicates the path and the reason for the failure. Address the root cause |

### `sync.IncorrectSettings` examples

| Error | What's wrong |
|-------|--------------|
| `Error:/controlPlane/retries numeric instance is greater than the required maximum (maximum: 3, found: 20)` | Value supplied to retries field in controlPlane section has exceeded the allowed |
| `Error:/controlPlane/connectionTimeout numeric instance is lower than the required minimum (minimum: 10, found: 1)` | Value supplied to connectionTimeout field in controlPlane section is lower than allowed |
| `Error:/controlPlane object has missing required properties (["contractProvider"])` | controlPlane section is missing the mandatory field contractProvider |
| `Error:/environments array is too short: must have at least 1 elements but instance has 0 elements` | The environments array must have at least one environment |
| `Error:/environments/0 object has missing required properties (["environmentName"])` | Environment at index 0 is missing the mandatory field environmentName |
| `Error:/environments/0 object has missing required properties (["organizationName"])` | Environment at index 0 is missing the mandatory field organizationName |
| `Error:/environments/0/pollInterval numeric instance is lower than the required minimum (minimum: 60, found: 6)` | Environment at index 0 has a poll interval which is under the allowed limit of 60 |

### Synchronizer errors during runtime

| Error code | Reason | Remedy |
|------------|--------|--------|
| `sync.replicators.PollReturnedError` status 0 | Indicates a connectivity issue. The management plane was not reachable | Make sure the management plane details are correct and the contracts API is reachable |
| `sync.replicators.PollReturnedError` status 404 | Most likely the org/env name is not found on the server | Make sure the management plane details are correct and the contracts API is reachable |
| `sync.replicators.PollReturnedError` status 401 | Most likely credentials supplied do not have the org admin privileges. | Make sure the management plane credentials are correct and the contracts API is reachable |
| `sync.replicators.PollReturnedError` status 403 | Indicates the environment being polled for is not set up as hybrid environment | Make sure the org has the required flag `features.hybrid.enabled=true` |
| `sync.OwnershipClaimedByOther` | Another Synchronizer instance is accessing the same file root (can happen when a file system is shared among Synchronizers). The Synchronizer marks itself down and is in an unrecoverable position. | Make sure no two Synchronizer instances share the same file system. |
| `sync.DiskExceedsAllowedCapacity` | During the operation Synchronizer found that the disk occupancy has exceeded the allowed limit. | Synchronizer aborts any downloads and tries a stale file cleanup; the only way to recover completely is to give the Synchronizer enough disk memory. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- The log-entry table above is abbreviated to the message part; the source shows full lines with timestamps, `org:`, `env:`, `mode:` and level fields.
- Adapted from the official docs: the source's calls end with `-u username` ("where username is your Apigee username (your email address)"), which sends HTTP Basic authentication. The Apigee v1 Discovery document declares only OAuth 2.0 (scope `https://www.googleapis.com/auth/cloud-platform`) for `apigee.googleapis.com`, so the calls here send a Bearer access token, as the other v1.17 pages do for `apigee.googleapis.com` (for example install-enable-control-plane-access.md). Because the contracts path is not in the Discovery document, it is not confirmed that this endpoint accepts the token.
- The `.../environments/env/contracts/1.0` path is not a method in the Apigee v1 Discovery document; it is kept as the source writes it.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/sync-logs (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [logging.md](./logging.md)
- [runtime-logs.md](./runtime-logs.md)
- [data-collection.md](./data-collection.md)
