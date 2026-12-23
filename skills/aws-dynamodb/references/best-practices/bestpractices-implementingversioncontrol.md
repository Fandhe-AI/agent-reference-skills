---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BestPractices_ImplementingVersionControl.html
---

# Best practices for handling concurrent updates in DynamoDB

## Signature / Usage

In distributed systems, multiple processes or users might attempt to modify the same data at the same time. Without concurrency control, these concurrent writes can lead to lost updates, inconsistent data, or race conditions. DynamoDB provides several mechanisms to help you manage concurrent access and maintain data integrity.

> [!NOTE]
> Individual write operations such as `UpdateItem` are atomic and always operate on the most recent version of the item, regardless of concurrency. Locking strategies are needed when your application must read an item and then write it back based on the read value (a read-modify-write cycle), because another process could modify the item between the read and the write.

There are two primary strategies for handling concurrent updates:
- **Optimistic locking** – Assumes conflicts are rare. It allows concurrent access and detects conflicts at write time using conditional writes. If a conflict is detected, the write fails and the application can retry.
- **Pessimistic locking** – Assumes conflicts are likely. It prevents concurrent access by acquiring exclusive access to a resource before modifying it. Other processes must wait until the lock is released.

### Choosing a concurrency control strategy

Use the following guidelines to choose the right approach for your workload:

**Use optimistic locking** when:  
- Conflicts are infrequent.
- Retrying a failed write is inexpensive.
- You are updating a single item at a time.

**Use transactions** when:  
- You need to update multiple items atomically.
- You require all-or-nothing semantics across items or tables.
- You need to combine condition checks with writes in a single operation.

**Use the lock client** when:  
- You need to coordinate access to external resources across distributed processes.
- The critical section is long-running and retrying on conflict is expensive.
- You need automatic lock expiry to handle process failures.

> [!NOTE]
> If you use [DynamoDB global tables](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html), be aware that global tables configured for multi-Region eventual consistency (MREC) use a "last writer wins" reconciliation strategy for concurrent updates. Optimistic locking with version numbers does not work as expected across Regions because a write in one Region might overwrite a concurrent write in another Region without a version check. Design your application to handle conflicts at the application level when using MREC global tables.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BestPractices_OptimisticLocking.html

```
def update_item(item_id, qty_bought, current_version):
    try:
        response = table.update_item(
            Key={'ItemID': item_id},
            UpdateExpression="SET QuantityLeft = QuantityLeft - :qty, Version = :new_v",
            ConditionExpression="Version = :expected_v",
            ExpressionAttributeValues={
                ':qty': qty_bought,
                ':new_v': current_version + 1,
                ':expected_v': current_version
            },
            ReturnValues="UPDATED_NEW"
        )
        return response
    except ClientError as e:
        if e.response['Error']['Code'] == 'ConditionalCheckFailedException':
            print("Version conflict: another process updated this item.")
        raise
```

## Options / Props

### Table

| Approach | Mechanism | Best for | 
| --- | --- | --- | 
| Optimistic locking | Version attribute \+ conditional writes | Low contention, inexpensive retries | 
| Pessimistic locking (transactions) | TransactWriteItems | Multi-item atomicity, moderate contention | 
| Pessimistic locking (lock client) | Dedicated lock table with lease and heartbeat | Long-running workflows, distributed coordination | 

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BestPractices_ImplementingVersionControl.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BestPractices_ImplementingVersionControl.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BestPractices_OptimisticLocking.html (retrieved 2026-12-02): the page introduces optimistic locking with a version attribute, and the donor snippet is the conditional update that checks the version.
- Corrected from the official docs: the source says "global tables use a "last writer wins" reconciliation strategy for concurrent updates. Optimistic locking with version numbers does not work as expected across Regions because a write in one Region might overwrite a concurrent write in another Region without a version check. Design your application to handle conflicts at the application level when using global tables"; https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/global-tables-mrec.html (retrieved 2026-12-24; `../working-with-global-tables/global-tables-mrec.md` in this skill) describes "last writer wins" conflict resolution for multi-Region eventual consistency (MREC), and https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/global-tables-mrsc.html (retrieved 2026-12-24; `../working-with-global-tables/global-tables-mrsc.md` in this skill) says for multi-Region strong consistency (MRSC) "Conditional writes evaluate their conditions against the latest version of the item."
- Omitted: the sentence "The following table summarizes the approaches available in DynamoDB:"; the table it introduces is under Options / Props.

## Related

- [bestpractices-optimisticlocking](./bestpractices-optimisticlocking.md)
- [bestpractices-pessimisticlocking](./bestpractices-pessimisticlocking.md)
- [bestpractices-distributedlocking](./bestpractices-distributedlocking.md)
- [best-practices](./README.md)
