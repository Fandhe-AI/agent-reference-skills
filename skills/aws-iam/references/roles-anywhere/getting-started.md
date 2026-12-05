---
source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/getting-started.html
---

# Getting started with IAM Roles Anywhere

## Signature / Usage

 To use AWS Identity and Access Management Roles Anywhere for authentication to AWS from your workloads that run outside of AWS such as servers, containers, and applications, you first create a trust anchor and profile through the IAM Roles Anywhere console. 

 You establish trust between IAM Roles Anywhere and your certificate authority (CA) by creating a *trust anchor*. A trust anchor is a reference to either [AWS Private Certificate Authority (AWS Private CA)](https://docs.aws.amazon.com/acm-pca/latest/userguide/PcaWelcome.html) or  an external CA certificate. You can create trust anchors for each certificate authority you want to trust. 

 To specify which roles IAM Roles Anywhere assumes and what your workloads can do with the temporary credentials, you create a profile. In a profile, you can define permissions with IAM managed policies. 

**Topics**
- [Step 1: Establish trust](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/getting-started.html#getting-started-step1)
- [Step 2: Configure roles](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/getting-started.html#getting-started-step2)
- [Next steps](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/getting-started.html#getting-started-step3)

### Step 1: Establish trust

 The first step of using IAM Roles Anywhere is creating a trust anchor, which requires you to reference a certificate authority (CA) that IAM Roles Anywhere will use to validate your authentication requests. Both root and intermediate CAs can be used as trust anchors. You will have to use either a AWS Private CA resource in your account or upload your external CA certificate. Note that CA certificates that are used as trust anchors have to satisfy certain constraints. For more information, see [Signature validation](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/trust-model.html#signature-verification). 

**To set up a certificate authority (CA)**
- Do one of the following:
  - To use a AWS Private CA resource, open the [AWS Private CA console](https://console.aws.amazon.com/acm-pca/home). Follow the instructions in the [AWS Private CA User Guide](https://docs.aws.amazon.com/acm-pca/latest/userguide/PcaWelcome.html).
> [!IMPORTANT]
> For AWS Private CA trust anchors, only the validity period can be modified after creation. When the validity period changes, you must call UpdateTrustAnchor to register this change. IAM Roles Anywhere honors certificates based on the validity period found during the most recent TrustAnchor Create/Update event.
> -  To use an external CA, follow the instructions provided by the CA. You provide the certificate body in a later step.
> **Important**
> Certificates issued from public CAs cannot be used as trust anchors.

**To create a trust anchor**

1. Sign in to the [IAM Roles Anywhere console](https://console.aws.amazon.com/rolesanywhere/home). 

1. Choose **Create a trust anchor**. 

1. In **Trust anchor name**, enter a name for the trust anchor. 

1. (Optional) In **Alias**, enter an alias for the trust anchor. You can use the trust anchor's alias ARN in place of its canonical ARN, for example in your credential helper configuration. For more information, see [Resource aliases](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/resource-aliases.html).

1. For **Certificate authority (CA) source**, do one of the following: 
   - To use an AWS Private CA resource, choose **AWS Private CA**. In the **AWS Private CA** table, choose the AWS Private CA resource. 
   - To use another CA, choose **External certificate bundle**. In **External certificate bundle**, paste your CA certificate body. The certificate must be in Privacy Enhanced Mail (PEM) format.

1.  (Optional) Customize notification settings based on your public key infrastructure. For more information, see [customize notification settings](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/customize-notification-settings.html) 

1. (Optional) Add metadata to the trust anchor by attaching tags as key-value pairs. For more information, see [Tagging AWS resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). 

1. Choose **Create a trust anchor**. 

### Step 2: Configure roles

Before you can create an IAM Roles Anywhere profile, you need at least one IAM role that trusts the IAM Roles Anywhere service principal. Then you can create a profile that lists the roles IAM Roles Anywhere assumes. In a profile, you can also limit the permissions for a created session with IAM managed policies.

**To configure a role to trust IAM Roles Anywhere**

1. Sign in to the AWS Management Console and open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. On the IAM roles page, choose the role you want to use.

1. On the **Trust relationships** tab, choose **Edit trust policy**. 

1. Update the trust policy to include `rolesanywhere.amazonaws.com` as shown below. 

*JSON*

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

> [!IMPORTANT]
> Without a `Condition` statement present in a role trust policy, any valid certificate from the CA used as the trust anchor, or CAs subordinate to that trust anchor may be used to assume a role via IAM roles anywhere. We recommend you use `Condition` statements on both the subject and issuer attributes to ensure that only certificates that you intend to be able to assume a role can do so. For examples, see [Trust policy](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/trust-model.html#trust-policy).

   For information about editing role trust policies, see [Modifying a role (console)](https://docs.aws.amazon.com/IAM/latest/UserGuide/roles-managingrole-editing-console.html#roles-managingrole_edit-trust-policy) in the *IAM User Guide*.

**To create a profile**

1. Sign in to the [IAM Roles Anywhere console](https://console.aws.amazon.com/rolesanywhere/home). 

1. Choose **Create a profile**. 

1. In **Profile name**, enter a name for the profile. 

1. (Optional) In **Alias**, enter an alias for the profile. For more information, see [Resource aliases](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/resource-aliases.html).

1. Under **Role**, choose the role you updated the trust policy for. 

1. (Optional) Configure session policies by choosing up to 10 managed policies or write an inline policy. 

   Session policies limit the permissions for a created session, but do not grant permissions. For more information, see [Session policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session). 

1. (Optional) Add metadata to the profile by attaching tags as key–value pairs. For more information, see [Tagging AWS resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). 

1. Choose **Create a profile**. 

### Next steps

You can now authenticate with IAM Roles Anywhere. Follow the instructions in [Get temporary security credentials](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/credential-helper.html), or, for Java applications on the AWS SDK for Java v2, use the [IAM Roles Anywhere Java plugin](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/java-plugin.html). Also consider [Monitoring with IAM Roles Anywhere subjects](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/monitoring-subjects.html).

## Notes

- Source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/getting-started.html (Markdown twin https://docs.aws.amazon.com/rolesanywhere/latest/userguide/getting-started.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-04)
- Caution: the role trust policy in step 2 is an official example. Without a `Condition` statement, any valid certificate from the CA used as the trust anchor (or from CAs subordinate to it) can assume the role; keep the conditions on the subject and issuer attributes.
- The source shows the trust policy in a JSON tab; the tab label is kept as the italic label `*JSON*`.

<!-- markdownlint-disable-file MD030 -->

## Related

- [roles-anywhere](./README.md)
- [What is AWS Identity and Access Management Roles Anywhere?](./introduction.md)
- [The IAM Roles Anywhere trust model](./trust-model.md)
- [Get temporary security credentials from IAM Roles Anywhere](./credential-helper.md)
- [Using aliases for trust anchors, profiles, and CRLs](./resource-aliases.md)
