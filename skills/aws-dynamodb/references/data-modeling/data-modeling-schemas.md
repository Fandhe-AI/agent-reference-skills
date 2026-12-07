---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/data-modeling-schemas.html
---

# Data modeling schema design packages in DynamoDB

## Signature / Usage

Learn about data modeling schema design packages for DynamoDB, including use cases, access patterns, and final schema designs for social networks, gaming profiles, complaint management, recurring payments, device status, and online shops.

### Prerequisites

Before you attempt to design your schema for DynamoDB, you must first gather some prerequisite data on the use case the schema needs to support. Unlike relational databases, DynamoDB is sharded by default, meaning that the data will live on multiple servers behind the scenes so designing for data locality is important. You need to put together the following list for each schema design:
- List of entities (ER Diagram)
- Estimated volumes and throughput for each entity
- Access patterns that need to be supported (queries and writes)
- Data retention requirements

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/data-modeling-schema-gaming-profile.html

```
filterExpression: "ItemType = :itemType"
expressionAttributeValues: {":itemType": "Weapon"}
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/data-modeling-schemas.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/data-modeling-schemas.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Omitted: the "Topics" link list (the category README lists the pages) of the source page.
- Omitted: the images of the source page (diagrams and screenshots; the alt text is not reproduced).
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/data-modeling-schema-gaming-profile.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; relevant because it is a sample from one of the schema design packages (gaming profile) that this page introduces.

## Related

- [data-modeling](./README.md)
- [data-modeling-foundations](./data-modeling-foundations.md)
- [data-modeling-blocks](./data-modeling-blocks.md)
- [data-modeling-schema-gaming-profile](./data-modeling-schema-gaming-profile.md)
