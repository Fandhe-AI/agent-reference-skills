---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/HLuploadDirDotNet.html
---

# Uploading a directory using the high-level .NET TransferUtility class

## Signature / Usage

You can use the `TransferUtility` class to upload an entire directory. By default, the API uploads only the files at the root of the specified directory. You can, however, specify recursively uploading files in all of the sub directories. 

To select files in the specified directory based on filtering criteria, specify filtering expressions. For example, to upload only the `PDF` files from a directory, specify the `"*.pdf"` filter expression. 

When uploading files from a directory, you don't specify the key names for the resulting objects. Amazon S3 constructs the key names using the original file path. For example, assume that you have a directory called `c:\myfolder` with the following structure:

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```
C:\myfolder
      \a.txt
      \b.pdf
      \media\               
             An.mp3
```

When you upload this directory, Amazon S3 uses the following key names:

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```
a.txt
b.pdf
media/An.mp3
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/HLuploadDirDotNet.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/HLuploadDirDotNet.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the Markdown twin of the source puts display line numbers (`1.`, `2.`, ...) at the start of every line of 2 code blocks; they are removed so the code can be copied as it is (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- Dropped languages: cs (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).

## Related

- [Uploading an object using multipart upload](./mpu-upload-object.md)
- [Uploading objects](./upload-objects.md)
- [Using multipart upload](./mpuoverview.md)
- [README](./README.md)
