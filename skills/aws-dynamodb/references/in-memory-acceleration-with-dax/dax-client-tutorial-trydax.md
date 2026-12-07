---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.tutorial-TryDax.html
---

# TryDax.js

## Signature / Usage

```javascript
// Function to test GetItem
async function getItemTest() {
  console.log("Running GetItem Test");
  for (let i = 0; i < 5; i++) {
    const startTime = performance.now();
    const promises = [];
    for (let ipk = 1; ipk <= 20; ipk++) {
      for (let isk = 1; isk <= 20; isk++) {
        promises.push(client.get({ TableName: tableName, Key: { pk: ipk, sk: isk } }));
      }
    }
    await Promise.all(promises);
    const endTime = performance.now();
    const iterTime = (endTime - startTime) * 1000;
    const totalTime = iterTime.toFixed(2).padStart(3, ' ');
    const avgTime = (iterTime / 400).toFixed(2).padStart(3, ' ');
    console.log(`\tTotal time: ${totalTime} \u00B5s - Avg time: ${avgTime} \u00B5s`);
  }
}
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.tutorial-TryDax.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.tutorial-TryDax.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Omitted: the rest of the TryDax.js program (the imports, the client and Region settings, the table creation, the write, Query, Scan and pagination tests, the table deletion, and the main sequence); only the GetItem test function is kept as written. Reason: running the program needs an ES module setting that the source does not have, and its table creation and deletion run even when creating the table fails, so they can write to and delete an existing `TryDaxTable` or leave the created table behind.

## Related

- [in-memory-acceleration-with-dax](./README.md)
- [dax-client-run-application-nodejs-3-migrating](./dax-client-run-application-nodejs-3-migrating.md)
- [dax-client-run-application-go-2](./dax-client-run-application-go-2.md)
