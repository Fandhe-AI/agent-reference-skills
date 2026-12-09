---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.html
---

# Node.js and DAX

## Signature / Usage

### AWS SDK for Node.js 2.x examples

This section contains example code for DAX applications using AWS SDK for Node.js 2.x.

### Node.js and DAX

Follow these steps to run the Node.js sample application on your Amazon EC2 instance.

**To run the Node.js sample for DAX**

1. Set up Node.js on your Amazon EC2 instance, as follows:

   1. Install node version manager (`nvm`).

      Adapted (not in the official docs): the official `curl ... | bash` one-liner is split into download, inspect and run steps.

      ```
      curl -fsSL -o install.sh https://raw.githubusercontent.com/nvm-sh/nvm/v0.35.3/install.sh
      less install.sh
      bash install.sh
      ```

   1. Use nvm to install Node.js.

      ```
      nvm install 12.16.3
      ```

   1. Test that Node.js is installed and running correctly.

      ```
      node -e "console.log('Running Node.js ' + process.version)"
      ```

      This should display the following message.

      `Running Node.js v12.16.3`

1. Install the DAX Node.js client using the node package manager (`npm`).

   ```
   npm install amazon-dax-client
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

1. Run the following Node.js programs. The first program creates an Amazon DynamoDB table named `TryDaxTable`. The second program writes data to the table.

   ```
   node 01-create-table.js
   node 02-write-data.js
   ```

   Adapted (not in the official docs): `CreateTable` returns while the table is still `CREATING`; run the following command between the two programs, and run `02-write-data.js` only after it returns (AWS CLI v2; add `--region us-west-2` to match the sample).

   ```
   node 01-create-table.js
   aws dynamodb wait table-exists --table-name TryDaxTable
   node 02-write-data.js
   ```

1. Run the following Node.js programs.

   ```
   node 03-getitem-test.js
   node 04-query-test.js
   node 05-scan-test.js
   ```

    Take note of the timing information—the number of milliseconds required for the `GetItem`, `Query`, and `Scan` tests.

1. In the previous step, you ran the programs against the DynamoDB endpoint. Run the programs again, but this time, the `GetItem`, `Query` and `Scan` operations are processed by your DAX cluster.

   To determine the endpoint for your DAX cluster, choose one of the following.
   - **Using the DynamoDB console**—Choose your DAX cluster. The cluster endpoint is shown on the console, as in the following example.

     ```
     dax://my-cluster.l6fzcv.dax-clusters.us-east-1.amazonaws.com
     ```
   - **Using the AWS CLI**—Enter the following command.

     ```
     aws dax describe-clusters --query "Clusters[*].ClusterDiscoveryEndpoint"
     ```

     The cluster endpoint is shown in the output, as in the following example.

     ```
     {
         "Address": "my-cluster.l6fzcv.dax-clusters.us-east-1.amazonaws.com",
         "Port": 8111,
         "URL": "dax://my-cluster.l6fzcv.dax-clusters.us-east-1.amazonaws.com"
     }
     ```

   Now run the programs again, but this time, specify the cluster endpoint as a command line parameter.

   ```
   node 03-getitem-test.js dax://my-cluster.l6fzcv.dax-clusters.us-east-1.amazonaws.com
   node 04-query-test.js dax://my-cluster.l6fzcv.dax-clusters.us-east-1.amazonaws.com
   node 05-scan-test.js dax://my-cluster.l6fzcv.dax-clusters.us-east-1.amazonaws.com
   ```

   Look at the rest of the output, and take note of the timing information. The elapsed times for `GetItem`, `Query`, and `Scan` should be significantly lower with DAX than with DynamoDB.

1. Run the following Node.js program to delete `TryDaxTable`.

   ```
   node 06-delete-table
   ```

For more information about these programs, see the following sections:
- [01-create-table.js](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.01-create-table.html)
- [02-write-data.js](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.02-write-data.html)
- [03-getitem-test.js](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.03-getitem-test.html)
- [04-query-test.js](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.04-query-test.html)
- [05-scan-test.js](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.05-scan-test.html)
- [06-delete-table.js](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.06-delete-table.html)

## Notes

- End of support: AWS SDK for JavaScript v2 and Node.js 12 (used by this sample) have reached end of support; do not use these versions for new work.
- Timing caveat: the timing code in samples 03-05 reads the end time before the asynchronous callbacks complete, so the printed elapsed times are not a valid DAX vs DynamoDB performance comparison.
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Adapted (not in the official docs): the official `curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.35.3/install.sh | bash` is split into download, inspect (`less`) and run steps. The v0.35.3 URL is unchanged; verify the authenticity and integrity of the script before you run it.
- Adapted (not in the official docs): the official `wget http://docs.aws.amazon.com/amazondynamodb/latest/developerguide/samples/TryDax.zip` downloads code that you then run over plain HTTP; the URL is changed to `https`. Inspect the unzipped programs before you run them.
- Adapted from the official docs: the table created by `01-create-table.js` stays in `CREATING` status until it becomes `ACTIVE`, and reads and writes are allowed only on an `ACTIVE` table, so a `wait table-exists` step is added between `01-create-table.js` and `02-write-data.js`.
- Caution: the last step runs `node 06-delete-table`, which deletes `TryDaxTable`. Run it only against the sample table that you created for this tutorial.
- The "AWS SDK for Node.js 2.x examples" section page (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Appendix.SDKNodejsv2.html, Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Appendix.SDKNodejsv2.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20) is merged as the "AWS SDK for Node.js 2.x examples" section (decision 2026-12-02); its `Topics` list of one link is not reproduced.
- The DAX client for the AWS SDK for JavaScript v3 is covered by `dax-client-run-application-nodejs-3.md` in the `in-memory-acceleration-with-dax` category of this skill.
- The SDK for JavaScript v2, Node.js 12 / nvm 0.35.3 and the other versions used in this tutorial are end-of-life; they are kept as in the source. For current code see the v3 page noted above.

## Related

- [reservedwords](./reservedwords.md)
- [dax-client-run-application-nodejs-01-create-table](./dax-client-run-application-nodejs-01-create-table.md)
- [appendix](./README.md)
