---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/track-mpu.html
---

# Tracking a multipart upload with the AWS SDKs

## Signature / Usage

You can track an object's upload progress to Amazon S3 with a listen interface. The high-level multipart upload API provides such a listen interface, called `ProgressListener`. Progress events occur periodically and notify the listener that bytes have been transferred. For more general information about multipart uploads, see [Uploading and copying objects using multipart upload in Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html).

For an end-to-end procedure on uploading an object with multipart upload with an additional checksum, see [Tutorial: Upload an object through multipart upload and verify its data integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tutorial-s3-mpu-additional-checksums.html).

The following section show how to track a multipart upload with the AWS SDKs.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpu-upload-object.html

```javascript
import { S3Client } from "@aws-sdk/client-s3";
import { Upload } from "@aws-sdk/lib-storage";

import {
  ProgressBar,
  logger,
} from "@aws-doc-sdk-examples/lib/utils/util-log.js";

const twentyFiveMB = 25 * 1024 * 1024;

export const createString = (size = twentyFiveMB) => {
  return "x".repeat(size);
};

/**
 * Create a 25MB file and upload it in parts to the specified
 * Amazon S3 bucket.
 * @param {{ bucketName: string, key: string }}
 */
export const main = async ({ bucketName, key }) => {
  const str = createString();
  const buffer = Buffer.from(str, "utf8");
  const progressBar = new ProgressBar({
    description: `Uploading "${key}" to "${bucketName}"`,
    barLength: 30,
  });

  try {
    const upload = new Upload({
      client: new S3Client({}),
      params: {
        Bucket: bucketName,
        Key: key,
        Body: buffer,
      },
    });

    upload.on("httpUploadProgress", ({ loaded, total }) => {
      progressBar.update({ current: loaded, total });
    });

    await upload.done();
  } catch (caught) {
    if (caught instanceof Error && caught.name === "AbortError") {
      logger.error(`Multipart upload was aborted. ${caught.message}`);
    } else {
      throw caught;
    }
  }
};
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/track-mpu.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/track-mpu.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: .NET, Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpu-upload-object.html (retrieved 2026-12-02): the donor page shows the high-level JavaScript multipart upload with a progress listener.

## Related

- [Using multipart upload](./mpuoverview.md)
- [Uploading an object using multipart upload](./mpu-upload-object.md)
- [Upload an object through multipart upload and verify its data integrity](./tutorial-s3-mpu-additional-checksums.md)
- [README](./README.md)
