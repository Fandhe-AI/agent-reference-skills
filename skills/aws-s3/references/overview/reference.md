---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/Reference.html
---

# Reference

## Signature / Usage

In addition to the Amazon S3 console, you can work with Amazon S3 programmatically using the Amazon S3 REST APIs, AWS SDKs, or AWS Command Line Interface (AWS CLI).
- [Amazon Simple Storage Service API Reference](https://docs.aws.amazon.com/AmazonS3/latest/API/Welcome.html)
- [Code examples](https://docs.aws.amazon.com/AmazonS3/latest/API/service_code_examples.html) in the *Amazon Simple Storage Service API Reference*
- [AWS Command Line Interface](https://docs.aws.amazon.com/cli/latest/userguide/cli-s3.html) in the *AWS Command Line Interface User Guide*.
- [AWS SDKs](https://aws.amazon.com/developer/tools/?nc1=f_dr)

<table>
<thead>
  <tr><th>SDK documentation</th><th>Code examples</th></tr>
</thead>
<tbody>
  <tr><td><a href="https://docs.aws.amazon.com/sdk-for-cpp">AWS SDK for C++</a></td><td><a href="https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/cpp">AWS SDK for C++ code examples</a></td></tr>
  <tr><td><a href="https://docs.aws.amazon.com/cli">AWS CLI</a></td><td><a href="https://docs.aws.amazon.com/code-library/latest/ug/cli_2_code_examples.html">AWS CLI code examples</a>.</td></tr>
  <tr><td><a href="https://docs.aws.amazon.com/sdk-for-go">AWS SDK for Go</a></td><td><a href="https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/gov2">AWS SDK for Go code examples</a></td></tr>
  <tr><td><a href="https://docs.aws.amazon.com/sdk-for-java">AWS SDK for Java</a></td><td><a href="https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2">AWS SDK for Java code examples</a></td></tr>
  <tr><td><a href="https://docs.aws.amazon.com/sdk-for-javascript">AWS SDK for JavaScript</a></td><td><a href="https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javascriptv3">AWS SDK for JavaScript code examples</a></td></tr>
  <tr><td><a href="https://docs.aws.amazon.com/sdk-for-kotlin">AWS SDK for Kotlin</a></td><td><a href="https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/kotlin">AWS SDK for Kotlin code examples</a></td></tr>
  <tr><td><a href="https://docs.aws.amazon.com/sdk-for-net">AWS SDK for .NET</a></td><td><a href="https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/dotnetv3">AWS SDK for .NET code examples</a></td></tr>
  <tr><td><a href="https://docs.aws.amazon.com/sdk-for-php">AWS SDK for PHP</a></td><td><a href="https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/php">AWS SDK for PHP code examples</a></td></tr>
  <tr><td><a href="https://docs.aws.amazon.com/powershell">AWS Tools for PowerShell</a></td><td><a href="https://docs.aws.amazon.com/code-library/latest/ug/powershell_4_code_examples.html">Tools for PowerShell code examples</a></td></tr>
  <tr><td><a href="https://docs.aws.amazon.com/sdk-for-python">AWS SDK for Python (Boto3)</a></td><td><a href="https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python">AWS SDK for Python (Boto3) code examples</a></td></tr>
  <tr><td><a href="https://docs.aws.amazon.com/sdk-for-ruby">AWS SDK for Ruby</a></td><td><a href="https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/ruby">AWS SDK for Ruby code examples</a></td></tr>
  <tr><td><a href="https://docs.aws.amazon.com/sdk-for-rust">AWS SDK for Rust</a></td><td><a href="https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/rustv1">AWS SDK for Rust code examples</a></td></tr>
  <tr><td><a href="https://docs.aws.amazon.com/sdk-for-sapabap">AWS SDK for SAP ABAP</a></td><td><a href="https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/sap-abap">AWS SDK for SAP ABAP code examples</a></td></tr>
  <tr><td><a href="https://docs.aws.amazon.com/sdk-for-swift">AWS SDK for Swift</a></td><td><a href="https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/swift">AWS SDK for Swift code examples</a></td></tr>
</tbody>
</table>

### Quotas

Your AWS account has default quotas, formerly referred to as limits, for each AWS service. Amazon S3 quotas include number of general purpose buckets, directory buckets, access points and more. You can request an increase for some quotas, but not all quotas can be increased. These increases are not granted immediately, so it may take a couple of days for your increase to become effective.

For a list of Amazon S3 quotas and their default values see, [Amazon S3 quotas](https://docs.aws.amazon.com/general/latest/gr/s3.html#limits_s3) in the *AWS General Reference*.

#### Quota increases

**To request a quota increase**

You can request a quota increase by using one of following options:
- From the AWS Management Console: Open the [Service Quotas console](https://console.aws.amazon.com/servicequotas/home). In the navigation pane, choose **AWS services**. Select **Amazon S3**, select a quota, and follow the directions to request a quota increase. For instructions, see [Requesting a quota increase](https://docs.aws.amazon.com/servicequotas/latest/userguide/request-quota-increase.html) in the *Service Quotas User Guide*.
- From the AWS CLI: Use the [request-service-quota-increase](https://docs.aws.amazon.com/cli/latest/reference/service-quotas/request-service-quota-increase.html) AWS CLI command. For instructions, see [Requesting a quota increase](https://docs.aws.amazon.com/servicequotas/latest/userguide/request-quota-increase.html) in the *Service Quotas User Guide*.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/GettingStartedS3CLI.html

```bash
aws sts get-caller-identity
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/Reference.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/Reference.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/Quotas.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/Quotas.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Quotas" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/GettingStartedS3CLI.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page points to AWS CLI use of Amazon S3, and the borrowed command verifies the AWS CLI configuration in the AWS CLI getting-started page.

## Related

- [overview](./README.md)
- [gettingstarteds3cli](./gettingstarteds3cli.md)
- [welcome](./welcome.md)
