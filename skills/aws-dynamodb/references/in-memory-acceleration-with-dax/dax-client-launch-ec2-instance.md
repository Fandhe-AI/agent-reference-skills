---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.launch-ec2-instance.html
---

# Step 1: Launch an Amazon EC2 instance

## Signature / Usage

When your Amazon DynamoDB Accelerator (DAX) cluster is available, you can launch an Amazon EC2 instance in your default Amazon Virtual Private Cloud (Amazon VPC). You can then install and run DAX client software on that instance.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-python.html

```
pip install amazon-dax-client
```

### Developing with the DynamoDB Accelerator (DAX) client

To use DAX from an application, you use the DAX client for your programming language. The DAX client is designed for minimal disruption to your existing Amazon DynamoDB applications—with only a few simple code modifications needed.

> [!NOTE]
> DAX clients for various programming languages are available on the following site:
> [http://dax-sdk.s3-website-us-west-2.amazonaws.com](http://dax-sdk.s3-website-us-west-2.amazonaws.com)

This section demonstrates how to launch an Amazon EC2 instance in your default Amazon VPC, connect to the instance, and run a sample application. It also provides information about how to modify your existing application so that it can use your DAX cluster.

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.launch-ec2-instance.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.launch-ec2-instance.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Developing with the DynamoDB Accelerator (DAX) client" (decision 2026-12-02).
- Omitted: the "To launch an EC2 instance" procedure and the Note after it, because the official procedure selects the **default** security group, whose default inbound rule allows traffic only from resources in the same security group, so the instance cannot be reached by SSH from your computer.
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-python.html (retrieved 2026-12-02): the remaining content has no code, so a snippet from a related page of this skill is borrowed; relevant because it installs the DAX client for Python, which "Developing with the DynamoDB Accelerator (DAX) client" describes.
- Omitted: the "Topics" link list (the category README lists the pages) of the source page.

## Related

- [in-memory-acceleration-with-dax](./README.md)
- [dax-consistency](./dax-consistency.md)
- [dax-client-create-user-policy](./dax-client-create-user-policy.md)
