---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.configure-ec2-instance.html
---

# Step 3: Configure an Amazon EC2 instance

## Signature / Usage

When your Amazon EC2 instance is available, you can log in to the instance and prepare it for use.

After launching and configuring your Amazon EC2 instance, you can test the functionality of DAX using one of the available sample applications. For more information, see [Step 4: Run a sample application](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application.html).

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-python.html

```
pip install amazon-dax-client
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.configure-ec2-instance.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.configure-ec2-instance.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Omitted: the Note about connecting from a computer running Linux and the "To configure the EC2 instance" procedure (`ssh` login and `aws configure`), because the official procedure selects the **default** security group, whose default inbound rule allows traffic only from resources in the same security group, so the instance cannot be reached by SSH from your computer.
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-python.html (retrieved 2026-12-02): the remaining content has no code, so a snippet from a related page of this skill is borrowed; relevant because it is the first command of the Python sample application of "Step 4: Run a sample application", which this page links to.

## Related

- [in-memory-acceleration-with-dax](./README.md)
- [dax-client-create-user-policy](./dax-client-create-user-policy.md)
- [dax-client-run-application-nodejs-3](./dax-client-run-application-nodejs-3.md)
