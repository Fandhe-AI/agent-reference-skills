---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-python.html
---

# Python and DAX

## Signature / Usage

Follow this procedure to run the Python sample application on your Amazon EC2 instance.

**To run the Python sample for DAX**

1. Install the DAX Python client using the `pip` utility.

   ```
   pip install amazon-dax-client
   ```

1. Download the sample program source code (`.zip` file).

   Adapted (not in the official docs): the download URL uses `https` instead of `http`.

   ```
   wget https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/samples/TryDax.zip
   ```

   When the download is complete, extract the source files.

   ```
   unzip TryDax.zip
   ```

1. Run the following Python programs. The first program creates an Amazon DynamoDB table named `TryDaxTable`. The second program writes data to the table.

   ```
   python 01-create-table.py
   python 02-write-data.py
   ```

1. Run the following Python programs.

   ```
   python 03-getitem-test.py
   python 04-query-test.py
   python 05-scan-test.py
   ```

    Take note of the timing information—the number of milliseconds required for the `GetItem`, `Query`, and `Scan` tests.

1. In the previous step, you ran the programs against the DynamoDB endpoint. Now run the programs again, but this time, the `GetItem`, `Query`, and `Scan` operations are processed by your DAX cluster.

   To determine the endpoint for your DAX cluster, choose one of the following:
   - **Using the DynamoDB console** — Choose your DAX cluster. The cluster endpoint is shown on the console, as in the following example.

     ```
     dax://my-cluster.l6fzcv.dax-clusters.us-east-1.amazonaws.com
     ```
   - **Using the AWS CLI** — Enter the following command.

     ```
     aws dax describe-clusters --query "Clusters[*].ClusterDiscoveryEndpoint"
     ```

     The cluster endpoint is shown in the output, as in this example.

     ```
     {
         "Address": "my-cluster.l6fzcv.dax-clusters.us-east-1.amazonaws.com",
         "Port": 8111,
         "URL": "dax://my-cluster.l6fzcv.dax-clusters.us-east-1.amazonaws.com"
     }
     ```

   Run the programs again, but this time, specify the cluster endpoint as a command line parameter.

   ```
   python 03-getitem-test.py dax://my-cluster.l6fzcv.dax-clusters.us-east-1.amazonaws.com
   python 04-query-test.py dax://my-cluster.l6fzcv.dax-clusters.us-east-1.amazonaws.com
   python 05-scan-test.py dax://my-cluster.l6fzcv.dax-clusters.us-east-1.amazonaws.com
   ```

   Look at the rest of the output, and take note of the timing information. The elapsed times for `GetItem`, `Query`, and `Scan` should be significantly lower with DAX than with DynamoDB.

1. Run the following Python program to delete `TryDaxTable`.

   ```
   python 06-delete-table.py
   ```

For more information about these programs, see the following sections:
- [01-create-table.py](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-python.01-create-table.html)
- [02-write-data.py](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-python.02-write-data.html)
- [03-getitem-test.py](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-python.03-getitem-test.html)
- [04-query-test.py](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-python.04-query-test.html)
- [05-scan-test.py](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-python.05-scan-test.html)
- [06-delete-table.py](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-python.06-delete-table.html)

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-python.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-python.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Adapted (not in the official docs): the official `wget http://docs.aws.amazon.com/amazondynamodb/latest/developerguide/samples/TryDax.zip` downloads code that you then run over plain HTTP; the URL is changed to `https`. The `https` URL returns HTTP 200 (checked 2026-12-07). Inspect the unzipped programs before you run them.
- Caution: the last step runs `python 06-delete-table.py`, which deletes `TryDaxTable`. Run it only against the sample table that you created for this tutorial.

## Related

- [in-memory-acceleration-with-dax](./README.md)
- [dax-client-config-go](./dax-client-config-go.md)
- [dax-client-run-application-python-01-create-table](./dax-client-run-application-python-01-create-table.md)
