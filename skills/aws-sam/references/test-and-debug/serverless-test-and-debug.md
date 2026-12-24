---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-test-and-debug.html
---

# Test your serverless application with AWS SAM

## Signature / Usage

After writing and building your application, you will be ready to test your application to verify that it functions correctly. With the AWS SAM command line interface (CLI), you can locally test your serverless application before uploading it to the AWS Cloud. Testing your application helps you confirm the application’s functionality, reliability, and performance all while identifying issues (bugs) that will need to be addressed.

This section provides guidance on common practices you can follow to test your application. The topics in this section focus mostly on the local testing you can do before deploying in the AWS Cloud. Testing before deploying helps you identify issues proactively, reducing unnecessary costs associated with deployment issues. Each topic in this section describes a test you can perform and includes examples showing you how to perform the test. After testing your application, you’ll be ready to debug any issues you’ve found.

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-using-invoke.html (retrieved 2026-12-24):

```
# Invoking function with event file
$ sam local invoke "Ratings" -e event.json
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-test-and-debug.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-test-and-debug.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists are omitted; the wording is unchanged.
- The source page has no code. The snippet above is copied from the page about invoking functions locally, which this page lists.

## Related

- [README](./README.md)
- [Introduction to testing with the sam local command](./using-sam-cli-local.md)
- [Introduction to testing with sam local generate-event](./using-sam-cli-local-generate-event.md)
