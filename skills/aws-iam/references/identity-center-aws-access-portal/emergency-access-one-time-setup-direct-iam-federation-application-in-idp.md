---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-one-time-setup-direct-IAM-federation-application-in-idp.html
---

# One-time setup of a direct IAM federation application in Okta

## Signature / Usage

1. Sign in to your Okta account as a user with administrative permissions.

1. In the Okta Admin Console, under **Applications**, choose **Applications.**

1. Choose **Browse App Catalog**. Search for and choose **AWS Account Federation**. Then choose **Add integration**.

1. Set up direct IAM federation with AWS by following the steps in [How to Configure SAML 2.0 for AWS Account Federation](https://saml-doc.okta.com/SAML_Docs/How-to-Configure-SAML-2.0-for-Amazon-Web-Service.html). To handle regional failure scenarios, when you configure the sign-in endpoint, we recommend that you enable both the non-regional endpoint and multiple regional endpoints for all Regions you operate in to improve federation resiliency. When configuring the ACS URL for this emergency access, we recommend that you use the regional endpoint of a different Region than the one that your IAM Identity Center is deployed in. Refer to [Sign-in endpoints](https://docs.aws.amazon.com/general/latest/gr/signin-service.html) in the *AWS General Reference* for the list of regional endpoints.

1. On the **Sign-On Options** tab, select SAML 2.0 and enter **Group Filter** and **Role Value Pattern** settings. The name of the group for the user directory depends on the filter that you configure.

   The figure of the Group Filter and Role Value Pattern options is shown at step 5 of the official page: https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-one-time-setup-direct-IAM-federation-application-in-idp.html (the figure is not reproduced here, and its values are not given in the page text).

   In the figure above, the `role` variable is for the emergency operations role in your emergency access account. For example, if you create the `EmergencyAccess_Role1_RO` role (as described in the mapping table) in AWS account `123456789012`, and if your group filter setting is configured as shown in the figure above, your group name should be `aws#EmergencyAccess_Role1_RO#123456789012`.

1. In your directory (for example, your directory in Active Directory), create the emergency access group and specify a name for the directory (for example, `aws#EmergencyAccess_Role1_RO#123456789012`). Assign your users to this group by using your existing provisioning mechanism.

1. In the emergency access account, [configure a custom trust policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-custom.html) that provides the permissions required for the emergency access role to be assumed during a disruption. Following is an example statement for a custom **trust policy** that is attached to the `EmergencyAccess_Role1_RO` role. For an illustration, see the emergency account in the diagram under [How to design emergency role, account, and group mapping](https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-mapping-design.html). Replace the sample SAML provider ARN with the correct one you have created in the emergency access account. Replace the regional endpoints in the example with those regions of your choice.

   *JSON*

   ```json
   {
       "Version":"2012-10-17",
       "Statement": [
         {
            "Effect":"Allow",
            "Principal":{
               "Federated":"arn:aws:iam::123456789012:saml-provider/[SAML PROVIDER NAME]"
            },
            "Action":[
               "sts:AssumeRoleWithSAML",
               "sts:TagSession"
            ],
            "Condition":{
               "StringEquals":{
                  "SAML:aud": [
                           "https://signin.aws.amazon.com/saml",
                           "https://us-west-2.signin.aws.amazon.com/saml",
                           "https://us-west-1.signin.aws.amazon.com/saml",
                           "https://us-east-2.signin.aws.amazon.com/saml"
                  ]
               }
            }
         },
         {
            "Effect":"Allow",
            "Principal":{
            "Federated":"arn:aws:iam::123456789012:saml-provider/Okta"
            },
            "Action":"sts:SetSourceIdentity"
          }
      ]
   }
   ```

1. The following is an example statement for a **permissions policy** that is attached to the `EmergencyAccess_Role1_RO` role. For an illustration, see the emergency account in the diagram under [How to design emergency role, account, and group mapping](https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-mapping-design.html).

   *JSON*

   ```json
   {
       "Version":"2012-10-17",
       "Statement": [
           {
               "Effect": "Allow",
               "Action": "sts:AssumeRole",
               "Resource": [
                   "arn:aws:iam::111122223333:role/EmergencyAccess_RO",
                   "arn:aws:iam::444455556666:role/EmergencyAccess_RO"
               ]
           }
       ]
   }
   ```

1. On the workload accounts, configure a custom trust policy. Following is an example statement for a **trust policy** that is attached to the `EmergencyAccess_RO` role. In this example, account `123456789012` is the emergency access account. For an illustration, see workload account in the diagram under [How to design emergency role, account, and group mapping](https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-mapping-design.html).

   *JSON*

   ```json
   {
       "Version":"2012-10-17",
       "Statement":[
         {
            "Effect":"Allow",
            "Principal":{
               "AWS":"arn:aws:iam::123456789012:root"
            },
            "Action":"sts:AssumeRole"
         }
      ]
   }
   ```

> [!NOTE]
> Most IdPs enable you to keep an application integration deactivated until required. We recommend that you keep the direct IAM federation application deactivated in your IdP until required for emergency access.

### Return to normal operations

Check the [AWS Health Dashboard](https://health.aws.amazon.com/health/status) to confirm when the health of the IAM Identity Center service is restored. To return to normal operations, perform the following steps.

1. After the status icon for the IAM Identity Center service indicates that the service is healthy, sign in to IAM Identity Center.

1. If you can sign in to IAM Identity Center successfully, communicate to emergency access users that IAM Identity Center is available. Instruct these users to sign out and use the AWS access portal to sign back in to IAM Identity Center.

1. After all emergency access users sign out, in the IdP, disable the IdP federation application. We recommend that you perform this task after working hours.

1. Remove all users from the emergency access group in the IdP.

Your emergency access role infrastructure remains in place as a backup access plan, but it is now disabled.

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-one-time-setup-direct-IAM-federation-application-in-idp.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-one-time-setup-direct-IAM-federation-application-in-idp.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-return-to-normal-operations.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-return-to-normal-operations.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Return to normal operations" (decision 2026-12-02).
- The figure of step 5 (group filter and role value pattern options) is an image in the source and is not reproduced (see the official page URL above for the figure; no values are added here beyond the page text); the sentence that refers to it ("In the figure above, ...") is kept verbatim.
- The policy examples use the placeholder account IDs `123456789012`, `111122223333` and `444455556666` and the placeholder `[SAML PROVIDER NAME]`; the second statement of the first trust policy names an Okta provider (`saml-provider/Okta`), so replace the provider names and account IDs with the values of your own environment before real use.
- The trust policy of the workload accounts names the root of the emergency access account (`arn:aws:iam::123456789012:root`) as principal. This is an intentionally broad official example, so narrow it before real use.
- Distance: this page covers SAML 2.0 direct IAM federation from an external IdP into AWS accounts; GitHub Actions OIDC federation is covered by the `github-docs` skill, and other vendors' organization administration by the `anthropic-admin-platform` / `openai-platform-ops` skills.

## Related

- [identity-center-aws-access-portal](./README.md)
- [Set up emergency access to the AWS Management Console](./emergency-access.md)
- [One-time setup of a direct IAM federation application with ADFS](./emergency-access-one-time-setup-direct-iam-federation-application-in-adfs.md)
- [Resiliency design and Regional behavior](./resiliency-regional-behavior.md)
