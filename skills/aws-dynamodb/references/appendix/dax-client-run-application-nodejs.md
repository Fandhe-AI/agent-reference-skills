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

For more information about these programs, see the following sections:
- [01-create-table.js](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.01-create-table.html)
- [02-write-data.js](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.02-write-data.html)
- [03-getitem-test.js](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.03-getitem-test.html)
- [04-query-test.js](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.04-query-test.html)
- [05-scan-test.js](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.05-scan-test.html)
- [06-delete-table.js](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.06-delete-table.html)

## Notes

- End of support: the SDK for JavaScript v2, Node.js 12 / nvm 0.35.3 and the other versions used in this tutorial have reached end of support; do not use them for new work. They are kept as in the source; for current code see the v3 page noted below.
- Timing caveat: the timing code in samples 03-05 reads the end time before the asynchronous callbacks complete, so the printed elapsed times are not a valid DAX vs DynamoDB performance comparison.
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Omitted: the source's steps from "Run the following Node.js programs. The first program creates an Amazon DynamoDB table named `TryDaxTable`." through the `node 06-delete-table` step (running `01-create-table.js` to `06-delete-table`, the DAX cluster endpoint lookup and the timing comparison), because the sequence runs `02-write-data.js` immediately after `01-create-table.js` returns from `CreateTable`, while the table is still `CREATING`, and writes to a table that is not `ACTIVE` fail.
- Adapted (not in the official docs): the official `curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.35.3/install.sh | bash` is split into download, inspect (`less`) and run steps. The v0.35.3 URL is unchanged; verify the authenticity and integrity of the script before you run it.
- Adapted (not in the official docs): the official `wget http://docs.aws.amazon.com/amazondynamodb/latest/developerguide/samples/TryDax.zip` downloads code that you then run over plain HTTP; the URL is changed to `https`. Inspect the unzipped programs before you run them.
- The "AWS SDK for Node.js 2.x examples" section page (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Appendix.SDKNodejsv2.html, Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Appendix.SDKNodejsv2.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20) is merged as the "AWS SDK for Node.js 2.x examples" section (decision 2026-12-02); its `Topics` list of one link is not reproduced.
- The DAX client for the AWS SDK for JavaScript v3 is covered by `dax-client-run-application-nodejs-3.md` in the `in-memory-acceleration-with-dax` category of this skill.

## Related

- [reservedwords](./reservedwords.md)
- [dax-client-run-application-nodejs-01-create-table](./dax-client-run-application-nodejs-01-create-table.md)
- [appendix](./README.md)
