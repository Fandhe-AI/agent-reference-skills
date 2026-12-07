---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-python.03-getitem-test.html
---

# 03-getitem-test.py

## Signature / Usage

The `03-getitem-test.py` program performs `GetItem` operations on `TryDaxTable`. This example is given for the Region of the default AWS configuration.

Adapted (not in the official docs): the `region_name='eu-west-1'` argument of `AmazonDaxClient.resource` is removed so that the DAX connection uses the Region of the default AWS configuration.

```python
import argparse
import sys
import time
import amazondax
import boto3


def get_item_test(key_count, iterations, dyn_resource=None):
    """
    Gets items from the table a specified number of times. The time before the
    first iteration and the time after the last iteration are both captured
    and reported.

    :param key_count: The number of items to get from the table in each iteration.
    :param iterations: The number of iterations to run.
    :param dyn_resource: Either a Boto3 or DAX resource.
    :return: The start and end times of the test.
    """
    if dyn_resource is None:
        dyn_resource = boto3.resource('dynamodb')

    table = dyn_resource.Table('TryDaxTable')
    start = time.perf_counter()
    for _ in range(iterations):
        for partition_key in range(1, key_count + 1):
            for sort_key in range(1, key_count + 1):
                table.get_item(Key={
                    'partition_key': partition_key,
                    'sort_key': sort_key
                })
                print('.', end='')
                sys.stdout.flush()
    print()
    end = time.perf_counter()
    return start, end


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument(
        'endpoint_url', nargs='?',
        help="When specified, the DAX cluster endpoint. Otherwise, DAX is not used.")
    args = parser.parse_args()

    test_key_count = 10
    test_iterations = 50
    if args.endpoint_url:
        print(f"Getting each item from the table {test_iterations} times, "
              f"using the DAX client.")
        # Use a with statement so the DAX client closes the cluster after completion.
        with amazondax.AmazonDaxClient.resource(endpoint_url=args.endpoint_url) as dax:
            test_start, test_end = get_item_test(
                test_key_count, test_iterations, dyn_resource=dax)
    else:
        print(f"Getting each item from the table {test_iterations} times, "
              f"using the Boto3 client.")
        test_start, test_end = get_item_test(
            test_key_count, test_iterations)
    print(f"Total time: {test_end - test_start:.4f} sec. Average time: "
          f"{(test_end - test_start)/ test_iterations}.")
```

## Notes

- Adapted (not in the official docs): the `region_name='eu-west-1'` argument of `AmazonDaxClient.resource` is removed so that the DAX connection uses the Region of the default AWS configuration, the same as `boto3.resource('dynamodb')`; the source hard-codes eu-west-1, which fails the signature check if the cluster is in another Region (for example us-west-2 in the EC2 setup steps). Set the default Region (for example `AWS_DEFAULT_REGION`) to the Region of the cluster.
- Adapted (not in the official docs): the source says "This example is given for the Region eu-west-1."; changed to "This example is given for the Region of the default AWS configuration." to match the Adapted fence, which no longer hard-codes eu-west-1.
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-python.03-getitem-test.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-python.03-getitem-test.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)

## Related

- [in-memory-acceleration-with-dax](./README.md)
- [dax-client-run-application-python-02-write-data](./dax-client-run-application-python-02-write-data.md)
- [dax-client-run-application-python-04-query-test](./dax-client-run-application-python-04-query-test.md)
