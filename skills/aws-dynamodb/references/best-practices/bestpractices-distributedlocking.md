---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BestPractices_DistributedLocking.html
---

# Distributed locking with the DynamoDB Lock Client

## Signature / Usage

For applications that require traditional lock-acquire-release semantics, the DynamoDB Lock Client is an open-source library that implements distributed locking using a DynamoDB table as the lock store. This approach is useful when you need to coordinate access to an external resource (such as an S3 object or a shared configuration) across multiple application instances.

The lock client is available as an open-source [Java library](https://github.com/awslabs/amazon-dynamodb-lock-client).

### How it works

The lock client uses a dedicated DynamoDB table to track locks. Each lock is represented as an item with the following key attributes:
- A partition key that identifies the resource being locked.
- A lease duration that specifies how long the lock is valid. If the lock holder crashes or becomes unresponsive, the lock automatically expires after the lease duration.
- A heartbeat that the lock holder sends periodically to extend the lease. This prevents the lock from expiring while the holder is still actively processing.

The lock client uses conditional writes to make sure that only one process can acquire a lock at a time. If a lock is already held, the caller can choose to wait and retry or fail immediately.

### When to use the lock client

The lock client is a good fit when:
- You need to coordinate access to a shared resource across multiple application instances or microservices.
- The critical section is long-running (seconds to minutes) and retrying the entire operation on conflict would be expensive.
- You need automatic lock expiry to handle process failures gracefully.

Common examples include orchestrating distributed workflows, coordinating cron jobs across multiple instances, and managing access to shared external resources.

### Tradeoffs

**Additional infrastructure**  
Requires a dedicated DynamoDB table for lock management, with additional read and write capacity for lock operations and heartbeats.

**Clock dependency**  
Lock expiry relies on timestamps. Significant clock skew between clients can cause unexpected behavior, particularly for short lease durations.

**Deadlock risk**  
If your application acquires locks on multiple resources, you must acquire them in a consistent order to avoid deadlocks. The lease duration provides a safety net by automatically releasing locks from unresponsive holders.

### Implementation

> [!IMPORTANT]
> Always release locks in a `finally` block to make sure locks are released even if your processing logic throws an exception. Unreleased locks block other processes until the lease expires.

You can also implement a simple locking mechanism without the lock client library by using conditional writes directly. The following example uses `UpdateItem` with a condition expression to acquire a lock, and `DeleteItem` to release it:

Adapted (not in the official docs): `ExpiresAt` is stored and compared as Unix epoch seconds (`int(time.time())`) instead of a local-time ISO string.

```
import time
from boto3.dynamodb.conditions import Attr

def acquire_lock(table, resource_name, owner_id, ttl_seconds):
    """Attempt to acquire a lock. Returns True if successful."""
    now = int(time.time())
    expiry = now + ttl_seconds
    try:
        table.update_item(
            Key={'LockID': resource_name},
            UpdateExpression='SET #owner = :owner, #expiry = :expiry',
            ConditionExpression=Attr('LockID').not_exists() | Attr('ExpiresAt').lt(now),
            ExpressionAttributeNames={'#owner': 'OwnerID', '#expiry': 'ExpiresAt'},
            ExpressionAttributeValues={':owner': owner_id, ':expiry': expiry}
        )
        return True
    except table.meta.client.exceptions.ConditionalCheckFailedException:
        return False

def release_lock(table, resource_name, owner_id):
    """Release a lock. Only succeeds if the caller is the lock owner."""
    try:
        table.delete_item(
            Key={'LockID': resource_name},
            ConditionExpression=Attr('OwnerID').eq(owner_id)
        )
        return True
    except table.meta.client.exceptions.ConditionalCheckFailedException:
        return False
```

This approach uses a condition expression to make sure that a lock can only be acquired if it doesn't exist or has expired, and can only be released by the process that acquired it. Consider enabling [Time to Live (TTL)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TTL.html) on the lock table to automatically clean up expired lock items.

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BestPractices_DistributedLocking.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BestPractices_DistributedLocking.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Adapted (not in the official docs): the source stores `ExpiresAt` as a local-time ISO string (`datetime.now().isoformat()`), so the expiry comparison depends on each client's timezone, and DynamoDB TTL ignores it: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TTL.html (retrieved 2026-12-02) states "The timestamp must be stored as a Number data type in Unix epoch time format at the seconds granularity. Items with a TTL attribute that is not a Number type are ignored by the TTL process." The example uses `int(time.time())` for `now` and `expiry`.
- Omitted: the Java example of the DynamoDB Lock Client and the sentence that introduces it; the Python example that follows is kept.

## Related

- [bestpractices-implementingversioncontrol](./bestpractices-implementingversioncontrol.md)
- [bestpractices-pessimisticlocking](./bestpractices-pessimisticlocking.md)
- [best-practices](./README.md)
