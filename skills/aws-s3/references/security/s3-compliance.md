---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-compliance.html
---

# Compliance validation for Amazon S3

## Signature / Usage

The security and compliance of Amazon S3 is assessed by third-party auditors as part of multiple AWS compliance programs, including the following:
- System and Organization Controls (SOC)
- Payment Card Industry Data Security Standard (PCI DSS)
- Federal Risk and Authorization Management Program (FedRAMP)
- Health Insurance Portability and Accountability Act (HIPAA)

AWS provides a frequently updated list of AWS services in scope of specific compliance programs at [AWS Services in Scope by Compliance Program](https://aws.amazon.com/compliance/services-in-scope/).

Third-party audit reports are available for you to download using AWS Artifact. For more information, see [Downloading Reports in AWS Artifact](https://docs.aws.amazon.com/artifact/latest/ug/downloading-documents.html).

For more information about AWS compliance programs, see [AWS Compliance Programs](https://aws.amazon.com/compliance/programs/).

Your compliance responsibility when using Amazon S3 is determined by the sensitivity of your data, your organization’s compliance objectives, and applicable laws and regulations. If your use of Amazon S3 is subject to compliance with standards like HIPAA, PCI, or FedRAMP, AWS provides resources to help:
- [Security and Compliance Quick Start Guides](https://aws.amazon.com/quickstart/?awsf.quickstart-homepage-filter=categories%23security-identity-compliance) that discuss architectural considerations and steps for deploying security- and compliance-focused baseline environments on AWS.
- [HIPAA Eligible Services](https://aws.amazon.com/compliance/hipaa-eligible-services-reference/) provides a full list of HIPAA-eligible AWS services.
- [AWS Compliance Resources](https://aws.amazon.com/compliance/resources/) provide several different workbooks and guides that might apply to your industry and location.
- [AWS Config](https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config.html) can be used to assess how well your resource configurations comply with internal practices, industry guidelines, and regulations.
- [AWS Security Hub](https://docs.aws.amazon.com/securityhub/latest/userguide/what-is-securityhub.html) provides you with a comprehensive view of your security state within AWS and helps you check your compliance with security industry standards and best practices.
- [Locking objects with Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html) can help you meet technical requirements of financial services regulators (such as the SEC, FINRA, and CFTC) that require write once, read many (WORM) data storage for certain types of books and records information.
- [Cataloging and analyzing your data with S3 Inventory](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory.html) can help you audit and report on the replication and encryption status of your objects for business, compliance, and regulatory needs.

> [!NOTE]
> For HIPAA compliance, do not write protected health information (PHI) in bucket or object names. PHI must reside only in the object body.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock-configure.html

```bash
aws s3api create-bucket --bucket {{{{amzn-s3-demo-bucket1}}}} --object-lock-enabled-for-bucket
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-compliance.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-compliance.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock-configure.html (retrieved 2026-12-02): the page names Object Lock for write once, read many (WORM) storage, and the example creates a bucket with Object Lock enabled; the source page of this guide has no code.
- Caution: the placeholder `{{{{amzn-s3-demo-bucket1}}}}` is kept as in the source; replace it with your own bucket name. Enabling Object Lock on a bucket cannot be undone.

## Related

- [security](./README.md)
- [Security best practices for Amazon S3](./security-best-practices.md)
- [Resilience in Amazon S3](./disaster-recovery-resiliency.md)
