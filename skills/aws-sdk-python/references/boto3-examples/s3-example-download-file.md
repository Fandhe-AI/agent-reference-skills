---
source: https://docs.aws.amazon.com/boto3/latest/guide/s3-example-download-file.html
---

# Downloading files

## Signature / Usage

The methods provided by the AWS SDK for Python to download files are similar
to those provided to upload files.

The ``download_file`` method accepts the names of the bucket and object to
download and the filename to save the file to.

```python
import boto3

s3 = boto3.client('s3')
s3.download_file('amzn-s3-demo-bucket', 'OBJECT_NAME', 'FILE_NAME')
```

The ``download_fileobj`` method accepts a writeable file-like object. The file
object must be opened in binary mode, not text mode.

```python
s3 = boto3.client('s3')
with open('FILE_NAME', 'wb') as f:
    s3.download_fileobj('amzn-s3-demo-bucket', 'OBJECT_NAME', f)
```

Like their upload cousins, the download methods are provided by the
S3 ``Client``, ``Bucket``, and ``Object`` classes, and each class provides
identical functionality. Use whichever class is convenient.

Also like the upload methods, the download methods support the optional
``ExtraArgs`` and ``Callback`` parameters.

The list of valid ``ExtraArgs`` settings for the download methods is
specified in the ``ALLOWED_DOWNLOAD_ARGS`` attribute of the ``S3Transfer``
object at :py:attr:`boto3.s3.transfer.S3Transfer.ALLOWED_DOWNLOAD_ARGS`.

The download method's ``Callback`` parameter is used for the same purpose
as the upload method's. The upload and download methods can both invoke the
same ``Callback`` class.

## Notes

- Source: https://docs.aws.amazon.com/boto3/latest/guide/s3-example-download-file.html (reStructuredText source https://github.com/boto/boto3/blob/1.44.15/docs/source/guide/s3-example-download-file.rst, tag 1.44.15; retrieved 2026-12-02)

## Related

- [boto3-examples](./README.md)
- [s3-examples](./s3-examples.md)
- [s3-uploading-files](./s3-uploading-files.md)
- [s3](./s3.md)
