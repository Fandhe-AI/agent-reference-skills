---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/CostOptimization_TableClass.html
---

# Evaluate your DynamoDB table class selection

## Signature / Usage

This section provides an overview of how to select the appropriate table class for your DynamoDB table. With the launch of the Standard Infrequent-Access (Standard-IA) table class, you now have the ability to optimize a table for either lower storage cost or lower throughput cost.

### What table classes are available

When you create a DynamoDB Table, you must select either DynamoDB Standard or DynamoDB Standard-IA for the table class. The table class can be changed twice in a 30-day period, so you can always change it in the future. Selecting either table class has no effect on table performance, availability, reliability, or durability.

**Standard table class**
The Standard table class is the default option for new tables. This option maintains the original billing balance of DynamoDB which offers a balance of throughput and storage costs for tables with frequently accessed data.

**Standard-IA table class**
The Standard-IA table class offers a lower storage cost (\~60% lower) for workloads that require long-term storage of data with infrequent updates or reads. Since the class is optimized for infrequent access, reads and writes will be billed at a slightly higher cost (\~25% higher) than the Standard table class.

### When to select the DynamoDB Standard table class

DynamoDB Standard table class is best suited for tables whose storage cost is approximately 50% or less of the overall monthly cost of the table. This cost balance is indicative of a workload that regularly accesses or updates items already stored within DynamoDB.

### When to select DynamoDB Standard-IA table class

DynamoDB Standard-IA table class is best suited for tables whose storage cost is approximately 50% or more of the overall monthly cost of the table. This cost balance is indicative of a workload that creates or reads fewer items per month than it keeps in storage.

 A common use for the Standard-IA table class is moving less frequently accessed data to individual Standard-IA tables. For further information, see [Optimizing the storage costs of your workloads with Amazon DynamoDB Standard-IA table class](https://aws.amazon.com/blogs/database/optimize-the-storage-costs-of-your-workloads-with-amazon-dynamodb-standard-ia-table-class/).

### Additional factors to consider when choosing a table class

When deciding between the two table classes, there are some additional factors worth considering as part of your decision.

**Reserved capacity**
Purchasing reserved capacity for tables using the Standard-IA table class is currently not supported. When transitioning from a Standard table with reserved capacity to a Standard-IA table without reserved capacity, you might not see a cost benefit.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithTables.Basics.html

```
aws dynamodb create-table \
    --table-name Music \
    --attribute-definitions \
        AttributeName=Artist,AttributeType=S \
        AttributeName=SongTitle,AttributeType=S \
    --key-schema \
        AttributeName=Artist,KeyType=HASH \
        AttributeName=SongTitle,KeyType=RANGE \
    --provisioned-throughput \
        ReadCapacityUnits=10,WriteCapacityUnits=5 \
    --table-class STANDARD_INFREQUENT_ACCESS
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/CostOptimization_TableClass.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/CostOptimization_TableClass.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Omitted: the images of the source page (diagrams and screenshots; the alt text is not reproduced).
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithTables.Basics.html (retrieved 2026-12-02): the page compares the table classes, and the donor snippet creates a table with the Standard-IA table class.

## Related

- [costoptimization-autoscalingsettings](./costoptimization-autoscalingsettings.md)
- [costoptimization-unusedresources](./costoptimization-unusedresources.md)
- [best-practices](./README.md)
