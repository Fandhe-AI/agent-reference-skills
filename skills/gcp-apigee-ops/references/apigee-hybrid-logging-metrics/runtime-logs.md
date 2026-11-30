---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/runtime-logs
---

# Apigee hybrid runtime logs (v1.17)

Applies to Apigee hybrid v1.17. Use the runtime logs to help diagnose problems with the `apigee-runtime` pods. Each runtime pod contains a message processor (MP), which processes API proxy traffic, executes policies, routes requests and more.

## Signature / Usage

### Use the logs command

```bash
kubectl logs -f -n APIGEE_NAMESPACE apigee-runtime-apigee-gcp-prod1-test-blue-hd77q
```

## Options / Props

### Contract version information

Log entries related to loading the contract from the management plane:

| Log entry | Meaning |
|-----------|---------|
| `hybrid-runtime Apigee-Timer-9 INFO RUNTIME-SYNC-SERVICE - RuntimeSyncServiceImpl.updateToVersion() : Switched to newer version 750 from version null` | The MP changed to a newer version of the configuration contract. |
| `hybrid-runtime Apigee-Timer-6 INFO RUNTIME-SYNC-SERVICE - RuntimeSyncServiceImpl.loadLatestVersionIfAvailable() : Found a newer version 750` | The MP loaded the latest contract configuration version from `version.properties`. |
| `hybrid-runtime Apigee-Timer-6 INFO RUNTIME-SYNC-SERVICE - RuntimeSyncServiceImpl.updateToVersion() : Attempting to update to a newer version 750` | The MP is updating to a newer version of the configuration contract. |
| `hybrid-runtime Apigee-Timer-6 INFO RUNTIME-SYNC-SERVICE - RuntimeSyncServiceImpl.updateToVersion() : Switched to newer version 751 from version 750` | The MP loaded the latest contract configuration version from `version.properties`. |

### Deployment errors

Runtime errors related to proxy deployments (the source repeats the same two entries under "Message processor deployment error logs"):

| Log entry | Meaning |
|-----------|---------|
| `hybrid-runtime org:hybrid env:prod Apigee-Main-6 ERROR i.a.h.e.i.HermesEngineImpl - HermesEngineImpl.handleHermesException() : Keyspace cache_hybrid_hybrid does not exist` | Keyspace `cache_orgname_hybrid` is not provisioned in Cassandra. |
| `hybrid-runtime org:hybrid Apigee-Timer-9 ERROR c.a.s.e.k.HybridEncryptionKeyServiceImpl - HybridEncryptionKeyServiceImpl.getEncryptionKey() : Encryption key does not exist for organization hybrid and type KmsKey` | Keyspace `kms_orgname_hybrid` is not provisioned in Cassandra. |

### Message processor error codes

Error codes for the message processor start with `runtime.sync.error-name`.

| Log entry | Meaning |
|-----------|---------|
| `runtime.sync.ContractLoadFailedMessage: Error loading spec file` | Reason: the error could be caused by an invalid schema, corrupted contract specification file, or invalid contract. Any of these issues could prevent the message processor from loading the spec file. Remedy: make sure either the contract specification file is available, the file system is not corrupted, or the schema/contract is valid. |

## Notes

- The two keyspace errors mean the Cassandra keyspaces are not provisioned in the runtime datastore.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/runtime-logs (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [logging.md](./logging.md)
- [sync-logs.md](./sync-logs.md)
- [mart-logs.md](./mart-logs.md)
