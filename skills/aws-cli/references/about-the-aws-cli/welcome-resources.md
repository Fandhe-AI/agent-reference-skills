---
source: https://docs.aws.amazon.com/cli/latest/userguide/welcome-resources.html
---

# Additional documentation and resources for the AWS CLI

## Signature / Usage

### AWS CLI documentation and resources

In addition to this user guide, the following are valuable online resources when you use the AWS CLI.
- [AWS CLI version 2 reference guide](https://docs.aws.amazon.com/cli/latest/reference/index.html)
- [AWS CLI Bash scripting code examples repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/aws-cli). Open source bash scripting examples. Bash scripting examples are hosted in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples) on *GitHub*.
- [AWS CLI GitHub repository](https://github.com/aws/aws-cli). You can view and fork the source code for the AWS CLI on *GitHub*. Join the community of users on *GitHub* to provide feedback, request features, and submit your own contributions. This includes viewing and providing commands examples for the AWS CLI documentation.
- [AWS CLI alias examples repository](https://github.com/awslabs/awscli-aliases) You can view and fork AWS CLI alias examples on *GitHub*.
+[AWS CLI version 2 Changelog](https://github.com/aws/aws-cli/blob/v2/CHANGELOG.rst?plain=1)

### Other AWS SDKs and tools

Depending on your use case, you might want to choose one of the AWS SDKs or tools to better fit your needs:
- [AWS SDKs and Tools Reference Guide](https://docs.aws.amazon.com/sdkref/latest/guide/)
- [AWS SDK for C\+\+](https://docs.aws.amazon.com/sdk-for-cpp)
- [AWS SDK for Go](https://docs.aws.amazon.com/sdk-for-go/api/)
- [AWS SDK for Java](https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/)
- [AWS SDK for JavaScript](https://docs.aws.amazon.com/sdk-for-javascript/latest/developer-guide/)
- [AWS SDK for Kotlin](https://docs.aws.amazon.com/sdk-for-kotlin)
- [AWS SDK for .NET](https://docs.aws.amazon.com/sdk-for-net/latest/developer-guide/)
- [AWS SDK for Python (Boto)](https://docs.aws.amazon.com/boto3/latest/index.html)
- [AWS SDK for PHP](https://docs.aws.amazon.com/sdk-for-php/latest/developer-guide/)
- [AWS Tools for PowerShell](https://docs.aws.amazon.com/powershell/latest/userguide/)
- [AWS SDK for Ruby](https://docs.aws.amazon.com/sdk-for-ruby/latest/developer-guide/)
- [AWS SDK for Rust](https://docs.aws.amazon.com/sdk-for-rust)
- [AWS SDK for SAP ABAP](https://docs.aws.amazon.com/sdk-for-sapabap)
- [AWS SDK for Swift](https://docs.aws.amazon.com/sdk-for-swift)
- [AWS Amplify](https://docs.amplify.aws/swift/)

Snippet taken from https://docs.aws.amazon.com/cli/latest/userguide/welcome-examples.html

```
$ aws ec2 create-security-group --group-name {{my-sg}} --description "My security group"
{
    "GroupId": "sg-903004f8"
}
```

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/userguide/welcome-resources.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/welcome-resources.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20)
- Snippet taken from https://docs.aws.amazon.com/cli/latest/userguide/welcome-examples.html (retrieved 2026-12-02): the source page is a list of links; this is the sample command and output from "About the examples in the AWS CLI User Guide".
- The source has the list item `+[AWS CLI version 2 Changelog](...)` without a space after the `+`; it is kept as written.

## Related

- [about-the-aws-cli](./README.md)
- [About the examples in the AWS CLI User Guide](./welcome-examples.md)
