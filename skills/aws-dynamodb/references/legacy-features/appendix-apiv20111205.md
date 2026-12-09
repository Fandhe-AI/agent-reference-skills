---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Appendix.APIv20111205.html
---

# Previous low-level DynamoDB API version (2011-12-05)

## Signature / Usage

This section documents the operations available in the previous DynamoDB low-level API version (2011-12-05). This version of the low-level API is maintained for backward compatibility with existing applications.

**New applications should use the current API version (2012-08-10)**. For more information, see [DynamoDB API reference](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/CurrentAPI.html).

> [!NOTE]
> We recommend that you migrate your applications to the latest API version (2012-08-10), since new DynamoDB features will not be backported to the previous API version.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/API_GetItem_v20111205.html

```
// This header is abbreviated.
// For a sample of a complete header, see DynamoDB low-level API.
POST / HTTP/1.1 
x-amz-target: DynamoDB_20111205.GetItem
content-type: application/x-amz-json-1.0 

{"TableName":"comptable",
	"Key":
		{"HashKeyElement":{"S":"Julie"},
		"RangeKeyElement":{"N":"1307654345"}},
	"AttributesToGet":["status","friends"],
	"ConsistentRead":true
}
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Appendix.APIv20111205.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Appendix.APIv20111205.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/API_GetItem_v20111205.html (retrieved 2026-12-02): the source page has no code; the GetItem sample request is an example of an operation of the 2011-12-05 API version that this page introduces.
- Omitted: the "Topics" link list of the source page; the sibling pages are listed in this category's README.

## Related

- [GetItem](./api-getitem-v20111205.md)
- [PutItem](./api-putitem-v20111205.md)
- [Query](./api-query-v20111205.md)
- [legacy-features](./README.md)
