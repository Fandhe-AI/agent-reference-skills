---
source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/introduction.html
---

# What is AWS Identity and Access Management Roles Anywhere?

## Signature / Usage

You can use AWS Identity and Access Management Roles Anywhere to obtain [temporary security credentials in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp.html) for workloads such as servers, containers, and applications that run outside of AWS. Your workloads can use the same [IAM policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) and [IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html) that you use with AWS applications to access AWS resources. Using IAM Roles Anywhere means you don't need to manage long-term AWS credentials for workloads running outside of AWS. 

To use IAM Roles Anywhere, your workloads must use X.509 certificates issued by your [certificate authority (CA)](https://docs.aws.amazon.com/privateca/latest/userguide/PcaTerms.html#terms-ca). You register the CA with IAM Roles Anywhere as a trust anchor to establish trust between your public-key infrastructure (PKI) and IAM Roles Anywhere. You can also use AWS Private Certificate Authority (AWS Private CA) to create a CA and then use that to establish trust with IAM Roles Anywhere. AWS Private CA is a managed private CA service for managing your CA infrastructure and your private certificates. For more information, see [What is AWS Private CA](https://docs.aws.amazon.com/acm-pca/latest/userguide/PcaWelcome.html).

**Topics**
- [IAM Roles Anywhere concepts](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/introduction.html#first-time-user)
- [Accessing IAM Roles Anywhere](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/introduction.html#access)

### IAM Roles Anywhere concepts

Learn the basic terms and concepts used in IAM Roles Anywhere.
- **Trust anchors**

   You establish trust between IAM Roles Anywhere and your certificate authority (CA) by creating a *trust anchor*. A trust anchor is a reference to either [AWS Private CA](https://docs.aws.amazon.com/acm-pca/latest/userguide/PcaWelcome.html) or  an external CA certificate. Your workloads outside of AWS authenticate with the trust anchor using certificates issued by the trusted CA in exchange for temporary AWS credentials. There can be several trust anchors in one AWS account. For more information, see [IAM Roles Anywhere trust model](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/trust-model.html). 
- **Roles**

  An [IAM role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html) is an IAM identity that you can create in your account that has specific permissions. A role is intended to be assumable by anyone who needs it. For IAM Roles Anywhere to be able to assume a role and deliver temporary AWS credentials, the role must trust the IAM Roles Anywhere service principal. A trust anchor is tied to the IAM role via the `aws:SourceArn` condition key that uses the trust anchor's ARN as its value in the role's trust policy. For more information, see [Role trusts](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/trust-model.html#role-trusts).
- **Profiles**

  To specify which roles IAM Roles Anywhere assumes and what your workloads can do with the temporary credentials, you create a profile. In a profile, you can define IAM session policies, which can be managed or inline, to limit the permissions created for a session. A profile can have many IAM roles, but only one session policy. Any session returned by a CreateSession call that references the profile will have its permissions limited by the session policy.
- **Aliases**

  An *alias* is an optional, readable name that you set on a trust anchor, profile, or certificate revocation list (CRL). An alias isn't a separate resource. It's a property of the resource that holds it, and you set it with the operations that create, import, and update that resource. A resource with an alias also has an alias ARN, which you can use in place of the resource ID or canonical ARN in many operations, for example in your credential helper configuration. For more information, see [Resource aliases](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/resource-aliases.html).

> [!NOTE]
> All IAM Roles Anywhere resources are regional and they must be created in the same account and region to be used together.

#### Account trust boundary

For IAM Roles Anywhere, the trust boundary is established at the account level. This means:
- Certificates issued by any trust anchor in the account can be used to assume any target role in that same account, unless you specify conditions in the role's trust policy.
- There is no automatic integration with organization-wide controls.

#### Multi-account setups

For information on setting up multi-account access, see: [Access for an IAM user in another AWS account that you own.](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_aws-accounts.html)

### Accessing IAM Roles Anywhere

 **AWS Management Console** 

You can manage your IAM Roles Anywhere resources using the [IAM Roles Anywhere console](https://console.aws.amazon.com/rolesanywhere/home).

 **AWS Command Line Tools**

You can use the AWS command line tools to issue commands at your system command line to perform IAM Roles Anywhere and other AWS tasks. This can be faster and more convenient than using the console. The command line tools can be useful if you want to build scripts to perform AWS tasks.

AWS provides the [AWS Command Line Interface (AWS CLI)](http://aws.amazon.com/cli/). For information about installing and using the AWS CLI, see the AWS [Command Line Interface User Guide](https://docs.aws.amazon.com/cli/latest/userguide/).

 **AWS SDKs**

The AWS software development kits (SDKs) consist of libraries and sample code for various programming languages and platforms including Java, Python, Ruby, .NET, iOS and Android, and others. The SDKs include tasks such as cryptographically signing requests, managing errors, and retrying requests automatically. For more information about the AWS SDKs, including how to download and install them, see [Tools for Amazon Web Services](https://aws.amazon.com/tools/).

### Public key infrastructure in IAM Roles Anywhere

 AWS Identity and Access Management Roles Anywhere relies on public key infrastructure (PKI) to establish trust between your AWS account and certificate authorities that issue certificates to workloads running in your data centers. PKI involves the generation, distribution, and verification of digital certificates through public key encryption. Trust requires either uploading your CA's digital certificate as a trust anchor or referencing an existing [AWS Private Certificate Authority (AWS Private CA)](https://docs.aws.amazon.com/privateca/latest/userguide/PcaWelcome.html). Once a trust anchor is created, you can use client certificates issued by that certificate to authenticate and receive temporary credentials from IAM Roles Anywhere. 

#### Certificate authorities

*Certificate authorities* are entities that are trusted to issue certificates. The CA issues signed digital certificates that affirm the identity of the certificate subject and bind that identity to the public key contained in the certificate. The CA signs a certificate by hashing the contents and then encrypting the hash with the private key related to the public key in the certificate. A client application such as a web browser that needs to affirm the identity of a subject uses the public key to verify the certificate signature. It then hashes the certificate contents and compares the hashed value to the decrypted signature to determine whether they match. Certificates can have constraints on the uses of the keys associated with the certificate. For more information about trust path validation, see [RFC 5280](https://datatracker.ietf.org/doc/html/rfc5280).

#### Certificates

 Certificates, specifically X.509 certificates, bind an identity to public key, using a signature generated from a corresponding private key. 

#### Key management

PKI uses a pair of keys to perform cryptographic operations such as encryption and generating digital signatures. One of the keys is public and is typically made available in an X.509 certificate. The other key is private and should be stored securely. Take care to ensure that your private keys are not shared.

Snippet taken from https://docs.aws.amazon.com/rolesanywhere/latest/userguide/getting-started.html

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "Service": [
                    "rolesanywhere.amazonaws.com"
                ]
            },
            "Action": [
                "sts:AssumeRole",
                "sts:TagSession",
                "sts:SetSourceIdentity"
            ],
            "Condition": {
                "ArnEquals": {
                    "aws:SourceArn": [
                        "arn:aws:rolesanywhere:{{us-east-1}}:{{123456789012}}:trust-anchor/{{TA_ID}}"
                    ]
                },
                "StringEquals": {
                    "aws:PrincipalTag/x509Issuer/CN": "{{YourCN}}"
                }
            }
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/introduction.html (Markdown twin https://docs.aws.amazon.com/rolesanywhere/latest/userguide/introduction.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-04)
- Source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/public-key-infrastructure.html (Markdown twin https://docs.aws.amazon.com/rolesanywhere/latest/userguide/public-key-infrastructure.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-04): merged as "Public key infrastructure in IAM Roles Anywhere" (decision 2026-12-02).
- Corrected from the official docs: the source says "*Certificate authorities *are"; the closing emphasis marker is moved so that the emphasis does not end with a space (MD037).
- Snippet taken from https://docs.aws.amazon.com/rolesanywhere/latest/userguide/getting-started.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the introduction describes the role trust policy that trusts the IAM Roles Anywhere service principal and ties a trust anchor to the role with the `aws:SourceArn` condition key, and the borrowed policy is that trust policy.
- Caution: the borrowed trust policy is an official example. Keep the `Condition` statements on the trust anchor ARN and on the certificate attributes; without them any valid certificate from the trusted CA can assume the role.
- The merged "Public key infrastructure in IAM Roles Anywhere" page is a short conceptual page about certificate authorities, certificates, and private-key handling.

<!-- markdownlint-disable-file MD037 -->

## Related

- [roles-anywhere](./README.md)
- [Getting started with IAM Roles Anywhere](./getting-started.md)
- [The IAM Roles Anywhere trust model](./trust-model.md)
- [Using aliases for trust anchors, profiles, and CRLs](./resource-aliases.md)
- [Get temporary security credentials from IAM Roles Anywhere](./credential-helper.md)
