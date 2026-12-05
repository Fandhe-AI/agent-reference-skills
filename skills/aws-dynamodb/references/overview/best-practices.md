---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/best-practices.html
---

# Best practices for designing and architecting with DynamoDB

## Signature / Usage

Use this section to quickly find recommendations for maximizing performance and minimizing throughput costs when working with DynamoDB.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-sort-keys.html

```
[country]#[region]#[state]#[county]#[city]#[neighborhood]
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/best-practices.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/best-practices.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-sort-keys.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page indexes the design best practices and the borrowed composite sort key pattern is the sort key design example of those best practices.
- Omitted from the source: the Topics link list is omitted.

## Related

- [overview](./README.md)
- [introduction](./introduction.md)
- [migration-guide](./migration-guide.md)
- [gettingstarteddynamodb](./gettingstarteddynamodb.md)
- [capacity-mode](./capacity-mode.md)
- [dax](./dax.md)
