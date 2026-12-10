---
source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/browser-based-uploads-aws-amplify.html
---

# Browser-based uploads to Amazon S3 using the AWS Amplify library

## Signature / Usage

This section describes how to upload files to Amazon S3 using the AWS Amplify JavaScript library.

For information about setting up the AWS Amplify library, see [AWS Amplify Installation and Configuration](https://aws.github.io/aws-amplify/).

### Using the AWS Amplify JavaScript library to Upload Files to Amazon S3

The AWS Amplify library `Storage` module gives a simple browser-based upload mechanism for managing user content in public or private Amazon S3 storage.

**Example : Put data into Amazon S3**
The following example shows how to `put` public data into Amazon S3.

```javascript
Storage.put('test.txt', 'Hello')
        .then (result => console.log(result))
        .catch(err => console.log(err));
```
The following example shows how to `put` private data into Amazon S3.

```javascript
Storage.put('test.txt', 'Private Content', {
        level: 'private',
        contentType: 'text/plain'
    })
    .then (result => console.log(result))
    .catch(err => console.log(err));
```

For more information about using the AWS Amplify Storage module, see [AWS Amplify Storage](https://aws.github.io/aws-amplify/media/storage_guide.html).

### More Info

[AWS Amplify Quick Start](https://aws.github.io/aws-amplify/)

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/browser-based-uploads-aws-amplify.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/developerguide/browser-based-uploads-aws-amplify.md; retrieved 2026-12-02; guide Document history latest entry 2026-06-15)
- Omitted: the "AWS Amplify Manual Setup" example and its introduction, because the source passes `Auth: {...}, Storage: {...}` to `Amplify.configure(` without object braces, so the block is not valid JavaScript; fixing it would need code that the source does not show.

## Related

- [s3-developer](./README.md)
- [Browser-Based Uploads Using POST (AWS Signature Version 4)](./sigv4-usinghttppost.md)
- [POST Upload Example](./sigv4-post-example.md)
