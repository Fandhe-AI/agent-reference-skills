---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-python.06-delete-table.html
---

# 06-delete-table.py

## Signature / Usage

The `06-delete-table.py` program deletes `TryDaxTable`. Run this program after you have finished testing Amazon DynamoDB Accelerator (DAX) functionality.

```python
import boto3


def delete_dax_table(dyn_resource=None):
    """
    Deletes the demonstration table.

    :param dyn_resource: Either a Boto3 or DAX resource.
    """
    if dyn_resource is None:
        dyn_resource = boto3.resource("dynamodb")

    table = dyn_resource.Table("TryDaxTable")
    table.delete()

    print(f"Deleting {table.name}...")
    table.wait_until_not_exists()


if __name__ == "__main__":
    delete_dax_table()
    print("Table deleted!")
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-python.06-delete-table.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-python.06-delete-table.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Caution: `06-delete-table.py` deletes the table `TryDaxTable` with `table.delete()`. Run it only against the sample table that you created for this tutorial.

## Related

- [in-memory-acceleration-with-dax](./README.md)
- [dax-client-run-application-python-05-scan-test](./dax-client-run-application-python-05-scan-test.md)
- [dax-client-modify-your-app](./dax-client-modify-your-app.md)
