---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-limitations.html
---

# S3 Access Grants limitations

## Signature / Usage

[S3 Access Grants](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants.html) has the following limitations:

> [!NOTE]
> If your use case exceeds these limitations, [contact AWS support](https://aws.amazon.com/contact-us/?cmpid=docs_headercta_contactus) to request higher limits.

**S3 Access Grants instance**
You can create **1 S3 Access Grants instance** per AWS Region per account. See [Create an S3 Access Grants instance](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance-create.html).

**S3 Access Grants location**
You can register **1,000 S3 Access Grants locations** per S3 Access Grants instance. See [Working with S3 Access Grants locations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-location.html).

**Grant**
You can create **100,000 grants** per S3 Access Grants instance. See [Create a grant](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-grant.html).

**Attribute grant**
Each attribute grant contains **1 key and 1 value**. S3 Access Grants matches the key and value exactly, and the comparison is case sensitive. The claim in the identity provider token must contain a single value. Attribute grants match only users who sign in through IAM federation. See [Create grants](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-grant-create.html).

**Grantee identifier**
User names and group names can each be up to **128 characters** long, and attribute keys and values can each be up to 128 characters long. The allowed characters depend on the grantee type.
- Directory user name: letters, digits, spaces, and the characters `_ . : / = + - @`.
- Directory group name: any characters that AWS IAM Identity Center allows in a group display name, such as `R&D` or `Finance (EU)`.
- Attribute key and value: up to 128 characters each. A key can contain letters, digits, and the characters `_ . : / + - @`. A value can also contain spaces and `=`.

### S3 Access Grants AWS Regions

S3 Access Grants is currently available in the following AWS Regions:

| AWS Region code | AWS Region name |
| --- | --- |
| us-east-1 | US East (N. Virginia) |
| us-east-2 | US East (Ohio) |
| us-west-1 | US West (N. California) |
| us-west-2 | US West (Oregon) |
| af-south-1 | Africa (Cape Town) |
| ap-east-1 | Asia Pacific (Hong Kong) |
| ap-east-2 | Asia Pacific (Taipei) |
| ap-northeast-1 | Asia Pacific (Tokyo) |
| ap-northeast-2 | Asia Pacific (Seoul) |
| ap-northeast-3 | Asia Pacific (Osaka) |
| ap-south-1 | Asia Pacific (Mumbai) |
| ap-south-2 | Asia Pacific (Hyderabad) |
| ap-southeast-1 | Asia Pacific (Singapore) |
| ap-southeast-2 | Asia Pacific (Sydney) |
| ap-southeast-3 | Asia Pacific (Jakarta) |
| ap-southeast-4 | Asia Pacific (Melbourne) |
| ap-southeast-5 | Asia Pacific (Malaysia) |
| ap-southeast-6 | Asia Pacific (New Zealand) |
| ap-southeast-7 | Asia Pacific (Thailand) |
| ca-central-1 | Canada (Central) |
| ca-west-1 | Canada West (Calgary) |
| eu-central-1 | Europe (Frankfurt) |
| eu-central-2 | Europe (Zurich) |
| eu-north-1 | Europe (Stockholm) |
| eu-south-1 | Europe (Milan) |
| eu-south-2 | Europe (Spain) |
| eu-west-1 | Europe (Ireland) |
| eu-west-2 | Europe (London) |
| eu-west-3 | Europe (Paris) |
| eusc-de-east-1 | AWS European Sovereign Cloud (Germany) |
| il-central-1 | Israel (Tel Aviv) |
| me-central-1 | Middle East (UAE) |
| me-south-1 | Middle East (Bahrain) |
| mx-central-1 | Mexico (Central) |
| sa-east-1 | South America (São Paulo) |
| us-gov-east-1 | AWS GovCloud (US-East) |
| us-gov-west-1 | AWS GovCloud (US-West) |
| cn-north-1 | China (Beijing) |
| cn-northwest-1 | China (Ningxia) |

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance-create.html.

```
aws s3control create-access-grants-instance \
--account-id {{111122223333}} \
--region {{us-east-2}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-limitations.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-limitations.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the source says "A grantee identifier can have up to **128 characters**. The allowed characters depend on the grantee type."; the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a` of 2026-11-30; this skill's `references/api/s3-control/`) states for `GranteeIdentifier` "User names can be up to 128 characters long", "Group names can be up to 128 characters long" and "Attribute keys and values can each be up to 128 characters long"; an attribute identifier has the form `aws:TransactionContext/IdentityProvider/key=value`, so the limit applies to each part, not to the whole identifier.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance-create.html (retrieved 2026-12-02): the source page has no code block of its own; it shows the command that creates an S3 Access Grants instance, the resource limited to one per AWS Region per account.

## Related

- [access-control](./README.md)
- [Managing access with S3 Access Grants](./access-grants.md)
- [List the caller's access grants](./access-grants-list-grants.md)
- [S3 Access Grants cross-account access](./access-grants-cross-accounts.md)
- [Managing tags for S3 Access Grants](./access-grants-tagging.md)
- [S3 Access Grants integrations](./access-grants-integrations.md)
