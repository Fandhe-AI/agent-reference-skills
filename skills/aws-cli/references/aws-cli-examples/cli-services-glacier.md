---
source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-glacier.html
---

# Using Amazon Glacier in the AWS CLI

## Signature / Usage

This topic shows examples of AWS CLI commands that perform common tasks for Amazon Glacier. The examples demonstrate how to use the AWS CLI to upload a large file to Amazon Glacier by splitting it into smaller parts and uploading them from the command line.

You can access Amazon Glacier features using the AWS Command Line Interface (AWS CLI). To list the AWS CLI commands for Amazon Glacier, use the following command.

```
aws glacier help
```

> [!NOTE]
> For command reference and additional examples, see [`aws glacier`](https://docs.aws.amazon.com/cli/latest/reference/glacier/index.html) in the *AWS CLI Command Reference*.

### Prerequisites

To run the `glacier` commands, you need to:
- Install and configure the AWS CLI. For more information, see [Installing or updating to the latest version of the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) and [Authentication and access credentials for the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-authentication.html).
- This tutorial uses several command line tools that typically come preinstalled on Unix-like operating systems, including Linux and macOS. Windows users can use the same tools by installing [Cygwin](https://www.cygwin.com/) and running the commands from the Cygwin terminal. We note Windows native commands and utilities that perform the same functions where available.

### Create an Amazon Glacier vault

Create a vault with the [`create-vault`](https://docs.aws.amazon.com/cli/latest/reference/glacier/create-vault.html) command.

```
$ aws glacier create-vault --account-id - --vault-name {{myvault}}
{
    "location": "/123456789012/vaults/{{myvault}}"
}
```

> [!NOTE]
> All Amazon Glacier commands require an account ID parameter. Use the hyphen character (`--account-id -`) to use the current account.

### Prepare a file for uploading

Create a file for the test upload. The following commands create a file named {{largefile}} that contains exactly 3 MiB of random data.

**Linux or macOS**

```
$ dd if=/dev/urandom of={{largefile}} bs=3145728 count=1
1+0 records in
1+0 records out
3145728 bytes (3.1 MB) copied, 0.205813 s, 15.3 MB/s
```

`dd` is a utility that copies a number of bytes from an input file to an output file. The previous example uses the system device file `/dev/urandom` as a source of random data. `fsutil` performs a similar function in Windows.

**Windows**

```
C:\> fsutil file createnew {{largefile}} 3145728
File C:\temp\largefile is created
```

Next, split the file into 1 MiB (1,048,576 byte) chunks using a file splitter.

Adapted (not in the official docs): `--verbose` is removed because it is not available in the BSD `split` shipped with macOS, and the verbose output is dropped accordingly.

```
$ split -b 1048576 {{largefile}} chunk
```

### Initiate a multipart upload and upload files

Create a multipart upload in Amazon Glacier by using the [`initiate-multipart-upload`](https://docs.aws.amazon.com/cli/latest/reference/glacier/initiate-multipart-upload.html) command.

```
$ aws glacier initiate-multipart-upload --account-id - --archive-description "{{multipart upload test}}" --part-size 1048576 --vault-name {{myvault}}
{
    "uploadId": "19gaRezEXAMPLES6Ry5YYdqthHOC_kGRCT03L9yetr220UmPtBYKk-OssZtLqyFu7sY1_lR7vgFuJV6NtcV5zpsJ",
    "location": "/123456789012/vaults/myvault/multipart-uploads/19gaRezEXAMPLES6Ry5YYdqthHOC_kGRCT03L9yetr220UmPtBYKk-OssZtLqyFu7sY1_lR7vgFuJV6NtcV5zpsJ"
}
```

Amazon Glacier requires the size of each part in bytes (1 MiB in this example), your vault name, and an account ID to configure the multipart upload. The AWS CLI outputs an upload ID when the operation is complete. Save the upload ID to a shell variable for later use.

**Linux or macOS**

```
$ UPLOADID="{{19gaRezEXAMPLES6Ry5YYdqthHOC_kGRCT03L9yetr220UmPtBYKk-OssZtLqyFu7sY1_lR7vgFuJV6NtcV5zpsJ}}"
```

**Windows**

```
C:\> set UPLOADID="{{19gaRezEXAMPLES6Ry5YYdqthHOC_kGRCT03L9yetr220UmPtBYKk-OssZtLqyFu7sY1_lR7vgFuJV6NtcV5zpsJ}}"
```

Adapted (not in the official docs): `$UPLOADID` is written as `"${UPLOADID}"` in the commands below.

Next, use the [`upload-multipart-part`](https://docs.aws.amazon.com/cli/latest/reference/glacier/upload-multipart-part.html) command to upload each of the three parts.

```
$ aws glacier upload-multipart-part --upload-id "${UPLOADID}" --body {{chunkaa}} --range 'bytes 0-1048575/*' --account-id - --vault-name {{myvault}}
{
    "checksum": "e1f2a7cd6e047fa606fe2f0280350f69b9f8cfa602097a9a026360a7edc1f553"
}
$ aws glacier upload-multipart-part --upload-id "${UPLOADID}" --body {{chunkab}} --range 'bytes 1048576-2097151/*' --account-id - --vault-name {{myvault}}
{
    "checksum": "e1f2a7cd6e047fa606fe2f0280350f69b9f8cfa602097a9a026360a7edc1f553"
}
$ aws glacier upload-multipart-part --upload-id "${UPLOADID}" --body {{chunkac}} --range 'bytes 2097152-3145727/*' --account-id - --vault-name {{myvault}}
{
    "checksum": "e1f2a7cd6e047fa606fe2f0280350f69b9f8cfa602097a9a026360a7edc1f553"
}
```

> [!NOTE]
> The previous example uses the dollar sign (`$`) to reference the contents of the `UPLOADID` shell variable on Linux. On the Windows command line, use a percent sign (%) on either side of the variable name (for example, `%UPLOADID%`).

You must specify the byte range of each part when you upload it so that Amazon Glacier can reassemble it in the correct order. Each piece is 1,048,576 bytes, so the first piece occupies bytes 0-1048575, the second 1048576-2097151, and the third 2097152-3145727.

### Complete the upload

Amazon Glacier requires a tree hash of the original file to confirm that all of the uploaded pieces reached AWS intact. 

To calculate a tree hash, you must split the file into 1 MiB parts and calculate a binary SHA-256 hash of each piece. Then you split the list of hashes into pairs, combine the two binary hashes in each pair, and take hashes of the results. Repeat this process until there is only one hash left. If there is an odd number of hashes at any level, promote it to the next level without modifying it.

The key to calculating a tree hash correctly when using command line utilities is to store each hash in binary format and convert to hexadecimal only at the last step. Combining or hashing the hexadecimal version of any hash in the tree will cause an incorrect result.

> [!NOTE]
> Windows users can use the `type` command in place of `cat`. OpenSSL is available for Windows at [OpenSSL.org](https://www.openssl.org/source/).

**To calculate a tree hash**

1. If you haven't already, split the original file into 1 MiB parts.

   Adapted (not in the official docs): `--bytes=` and `--verbose` are GNU-only; `-b` works in both GNU and BSD `split`.

   ```
   $ split -b 1048576 largefile chunk
   ```

1. Calculate and store the binary SHA-256 hash of each chunk.

   ```
   $ openssl dgst -sha256 -binary chunkaa > {{hash1}}
   $ openssl dgst -sha256 -binary chunkab > {{hash2}}
   $ openssl dgst -sha256 -binary chunkac > {{hash3}}
   ```

1. Combine the first two hashes and take the binary hash of the result.

   ```
   $ cat hash1 hash2 > hash12
   $ openssl dgst -sha256 -binary hash12 > hash12hash
   ```

1. Combine the parent hash of chunks `aa` and `ab` with the hash of chunk `ac` and hash the result, this time outputting hexadecimal. Store the result in a shell variable.

   ```
   $ cat hash12hash hash3 > hash123
   $ openssl dgst -sha256 hash123
   SHA256(hash123)= 9628195fcdbcbbe76cdde932d4646fa7de5f219fb39823836d81f0cc0e18aa67
   $ TREEHASH={{9628195fcdbcbbe76cdde932d4646fa7de5f219fb39823836d81f0cc0e18aa67}}
   ```

Adapted (not in the official docs): `$UPLOADID` and `$TREEHASH` are written as `"${UPLOADID}"` and `"${TREEHASH}"`.

Finally, complete the upload with the [`complete-multipart-upload`](https://docs.aws.amazon.com/cli/latest/reference/glacier/complete-multipart-upload.html) command. This command takes the original file's size in bytes, the final tree hash value in hexadecimal, and your account ID and vault name.

```
$ aws glacier complete-multipart-upload --checksum "${TREEHASH}" --archive-size 3145728 --upload-id "${UPLOADID}" --account-id - --vault-name myvault
{
    "archiveId": "d3AbWhE0YE1m6f_fI1jPG82F8xzbMEEZmrAlLGAAONJAzo5QdP-N83MKqd96Unspoa5H5lItWX-sK8-QS0ZhwsyGiu9-R-kwWUyS1dSBlmgPPWkEbeFfqDSav053rU7FvVLHfRc6hg",
    "checksum": "9628195fcdbcbbe76cdde932d4646fa7de5f219fb39823836d81f0cc0e18aa67",
    "location": "/123456789012/vaults/myvault/archives/d3AbWhE0YE1m6f_fI1jPG82F8xzbMEEZmrAlLGAAONJAzo5QdP-N83MKqd96Unspoa5H5lItWX-sK8-QS0ZhwsyGiu9-R-kwWUyS1dSBlmgPPWkEbeFfqDSav053rU7FvVLHfRc6hg"
}
```

You can also check the status of the vault using the [`describe-vault`](https://docs.aws.amazon.com/cli/latest/reference/glacier/describe-vault.html) command.

```
$ aws glacier describe-vault --account-id - --vault-name myvault
{
    "SizeInBytes": 3178496,
    "VaultARN": "arn:aws:glacier:us-west-2:123456789012:vaults/myvault",
    "LastInventoryDate": "2018-12-07T00:26:19.028Z",
    "NumberOfArchives": 1,
    "CreationDate": "2018-12-06T21:23:45.708Z",
    "VaultName": "myvault"
}
```

> [!NOTE]
> Vault status is updated about once per day. See [Working with Vaults](https://docs.aws.amazon.com/amazonglacier/latest/dev/working-with-vaults.html) for more information.

Now it's safe to remove the chunk and hash files that you created.

Adapted (not in the official docs): the files created by this tutorial are listed explicitly instead of using the `chunk* hash*` wildcards, which would also delete unrelated files with matching names.

```
$ rm chunkaa chunkab chunkac hash1 hash2 hash3 hash12 hash12hash hash123
```

For more information on multipart uploads, see [Uploading Large Archives in Parts](https://docs.aws.amazon.com/amazonglacier/latest/dev/uploading-archive-mpu.html) and [Computing Checksums](https://docs.aws.amazon.com/amazonglacier/latest/dev/checksum-calculations.html) in the *Amazon Glacier Developer Guide*. 

### Resources

**AWS CLI reference:**
- [`aws glacier`](https://docs.aws.amazon.com/cli/latest/reference/glacier/index.html)
- [`aws glacier complete-multipart-upload`](https://docs.aws.amazon.com/cli/latest/reference/glacier/complete-multipart-upload.html)
- [`aws glacier create-vault`](https://docs.aws.amazon.com/cli/latest/reference/glacier/create-vault.html)
- [`aws glacier describe-vault`](https://docs.aws.amazon.com/cli/latest/reference/glacier/describe-vault.html)
- [`aws glacier initiate-multipart-upload`](https://docs.aws.amazon.com/cli/latest/reference/glacier/initiate-multipart-upload.html)

**Service reference:**
- [Amazon Glacier Developer Guide](https://docs.aws.amazon.com/amazonglacier/latest/dev/)
- [Uploading Large Archives in Parts](https://docs.aws.amazon.com/amazonglacier/latest/dev/uploading-archive-mpu.html) in the *Amazon Glacier Developer Guide*
- [Computing Checksums](https://docs.aws.amazon.com/amazonglacier/latest/dev/checksum-calculations.html) in the *Amazon Glacier Developer Guide*
- [Working with Vaults](https://docs.aws.amazon.com/amazonglacier/latest/dev/working-with-vaults.html) in the *Amazon Glacier Developer Guide*

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-glacier.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cli-services-glacier.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20)
- Mechanical change: the source's bold callout labels (Note, Important, Warning) are written as GitHub alerts (`> [!NOTE]` etc.); the text is unchanged.
- Mechanical change: the page-internal links are written as absolute URLs of this page, list-marker and link-text spacing is normalized to satisfy markdownlint, and the Topics list is omitted; the text is unchanged.
- Mechanical change: the introductory video (an image link in a table) is omitted.
- Adapted from the official docs: `$UPLOADID` and `$TREEHASH` are double-quoted (`"${UPLOADID}"`, `"${TREEHASH}"`) in the `upload-multipart-part` and `complete-multipart-upload` commands.
- The cleanup step lists the temporary files created by the tutorial explicitly (the source uses `rm chunk* hash*`, whose wildcards can match unrelated files); run it in the directory where you created them.
- The source uses GNU `split --verbose` / `--bytes=`, which the BSD `split` on macOS does not support; this page uses the portable `split -b`.
- The commands in this page are examples run against your own AWS account and incur the usual charges. Resource names, IDs, and ARNs in the examples are placeholders; replace them with your own values and run the commands only in an account and Region where changes are acceptable.
- Mechanical change: links that the Markdown twin wraps whole in a code span (a backtick before the opening bracket and after the closing parenthesis, so the link is not rendered) are written as links whose text is code-formatted, as on the rendered page; the text is unchanged.

## Related

- [aws-cli-examples](./README.md)
- [Using Amazon DynamoDB in the AWS CLI](./cli-services-dynamodb.md)
- [Using IAM in the AWS CLI](./cli-services-iam.md)
