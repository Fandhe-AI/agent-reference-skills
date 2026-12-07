---
source: https://docs.aws.amazon.com/lambda/latest/dg/configuration-codesigning.html
---

# Using code signing to verify code integrity with Lambda

## Signature / Usage

Code signing helps ensure that only trusted code is deployed to your Lambda functions. Using AWS Signer, you can create digitally signed code packages for your functions. When you [add a code signing configuration to a function](https://docs.aws.amazon.com/lambda/latest/dg/configuration-codesigning-create.html), Lambda verifies that all new code deployments are signed by a trusted source. Because code signing validation checks run at deployment time, there is no impact on function execution. For information about managing code signing policies, see [Configuring IAM policies for Lambda code signing configurations](https://docs.aws.amazon.com/lambda/latest/dg/config-codesigning-policies.html).

> [!NOTE]
> Code signing applies to Lambda Event Functions deployed as .zip file archives. It isn't used by Lambda Web Functions or Lambda MicroVMs.

> [!IMPORTANT]
> Code signing configurations only prevent new deployments of unsigned code. If you add a code signing configuration to an existing function that has unsigned code, that code keeps running until you deploy a new code package.

When you enable code signing for a function, any [layers](https://docs.aws.amazon.com/lambda/latest/dg/chapter-layers.html) that you add to the function must also be signed by an allowed signing profile.

There is no additional charge for using AWS Signer or code signing for AWS Lambda.

### Signature validation

Lambda performs the following validation checks when you deploy a signed code package to your function:

1. **Integrity**: Validates that the code package has not been modified since it was signed. Lambda compares the hash of the package with the hash from the signature.

1. **Expiry**: Validates that the signature of the code package has not expired.

1. **Mismatch**: Validates that the code package is signed with an allowed signing profile

1. **Revocation**: Validates that the signature of the code package has not been revoked.

When you create a code signing configuration, you can use the [UntrustedArtifactOnDeployment](https://docs.aws.amazon.com/lambda/latest/api/API_CodeSigningPolicies.html#lambda-Type-CodeSigningPolicies-UntrustedArtifactOnDeployment) parameter to specify how Lambda should respond if the expiry, mismatch, or revocation checks fail. You can choose one of these actions:
- `Warn`: This is the default setting. Lambda allows the deployment of the code package, but issues a warning. Lambda issues a new Amazon CloudWatch metric (`SignatureValidationErrors`) and also stores the warning in the CloudTrail log.
- `Enforce` Lambda issues a warning (the same as for the `Warn` action) and blocks the deployment of the code package.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/governance-code-signing.html

```
aws signer start-signing-job \
--source 's3={bucketName={{your-versioned-bucket}},key={{your-prefix/your-zip-artifact.zip}},version={{QyaJ3c4qa50LXV.9VaZgXHlsGbvCXxpT}}}' \
--destination 's3={bucketName={{your-versioned-bucket}},prefix={{your-prefix}}/}' \
--profile-name {{your-signer-id}}
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/configuration-codesigning.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/configuration-codesigning.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/governance-code-signing.html (retrieved 2026-12-02): the `aws signer start-signing-job` command that signs a code package for Lambda.
- Omitted: the Topics link list (page navigation).

## Related

- [security-governance-and-compliance](./README.md)
- [security-public-endpoints](./security-public-endpoints.md)
- [configuration-codesigning-create](./configuration-codesigning-create.md)
