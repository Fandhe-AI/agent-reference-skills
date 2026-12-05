---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/using-the-portal.html
---

# Setting up and using the AWS access portal

## Signature / Usage

The AWS access portal connects your workforce to AWS accounts and cloud applications through IAM Identity Center. Administrators configure the portal and manage user access, while end users sign in once to seamlessly access all their authorized resources.

The AWS access portal provides single sign-on access to:

- AWS accounts in your organization.
- AWS managed applications such as AWS Quick and Kiro.
- Cloud applications like Office 365, Concur, Salesforce, and others.

When users sign in to the portal, they find the AWS accounts and applications they're authorized to access without additional sign-in.

The AWS access portal also provides access to the AWS account access application — where users can view and access IAM roles assigned to them through [account access manager](https://docs.aws.amazon.com/IAM/latest/UserGuide/account-access-manager.html).

### Getting started with the AWS access portal

**For administrators:**

You need administrative access to your [organization instance](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html) or [account instance](https://docs.aws.amazon.com/singlesignon/latest/userguide/account-instances-identity-center.html) of IAM Identity Center to configure the AWS access portal and manage user access.

1. Optionally customize the AWS access portal URL.

1. Assign user access to AWS accounts and applications. Assigned AWS resources display in the portal.

**For end users:**

Your administrator must have completed the AWS access portal setup and provided you with your portal URL and sign-in credentials.

1. Get your portal URL from your administrator (typically `https://your-company.awsapps.com/start`).

1. Sign in using the credentials provided by your administrator.

1. Access your resources in your portal.

### Configure the AWS access portal

As an administrator, you can customize the AWS access portal to meet your organization's needs and ensure users can easily access their authorized resources.

#### What you can configure

**AWS access portal activation**: Set up initial user access to the AWS access portal, including user credential activation and first-time sign-in processes.

**Custom AWS access portal URL (optional)**: Personalize your organization's AWS access portal URL from the default format (`d-xxxxxxxxxx.awsapps.com/start`) to a more recognizable subdomain (`your-company.awsapps.com/start`).

**Before you begin**  
Ensure you have administrative access to IAM Identity Center, verify that IAM Identity Center is set up as either an [organization instance](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html) or [account instance](https://docs.aws.amazon.com/singlesignon/latest/userguide/account-instances-identity-center.html), and plan your custom subdomain name (this is a one-time configuration that cannot be changed later).

Once configured, users can access the AWS access portal using the custom URL and follow the activation process you've established for your organization.

### Activating the AWS access portal for first-time IAM Identity Center users

If this is your first time attempting to sign in to the AWS access portal, check your email for instructions on how to activate your user credentials.

**To activate your user credentials**

1. Depending on the email you received from your company, choose one of the following methods to activate your user credentials so that you can start using the AWS access portal.

   1. If you received an email with the subject **Invitation to join AWS IAM Identity Center**, open it and choose **Accept invitation**. On the **New user sign up** page, enter and confirm a password, and then choose **Set new password**. You'll use that password each time you sign in to the portal.

   1. If you were sent an email from your company's IT support or IT administrator, follow the instructions they provided to activate your user credentials.

1. After you activate your user credentials by providing a new password, the AWS access portal signs you in automatically. If this doesn't occur, you can manually sign in to the AWS access portal by using the instructions provided in [Signing in to the AWS access portal](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtosignin.html).

### Customizing the AWS access portal URL

By default, you can access the AWS access portal by using a URL that follows this format: `d-{{xxxxxxxxxx}}.awsapps.com/start`. You can customize the URL as follows: `{{your_subdomain}}.awsapps.com/start`.

> [!IMPORTANT]
> If you change the AWS access portal URL, you cannot edit it later.

**To customize your URL**

1. Open the AWS IAM Identity Center console at [https://console.aws.amazon.com/singlesignon/](https://console.aws.amazon.com/singlesignon/).

1. In the IAM Identity Center console, choose **Dashboard** in the navigation pane and locate the **Settings summary** section.

1. Choose the **Customize** button below your AWS access portal URL.

   > [!NOTE]
   > If the **Customize** button doesn't display, it means that the AWS access portal has already been customized. Customizing the AWS access portal URL is a one-time operation that cannot be reversed.

1. Enter your desired subdomain name and choose **Save**.

You can now sign in to the AWS Console through your AWS access portal with your customized URL.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/understanding-sso-entries.html

```
{
   "Records":[
      {
         "eventVersion":"1.05",
         "userIdentity":{
            "type":"IdentityCenterUser",
            "accountId":"111122223333",
            "onBehalfOf": {
              "userId": "94d00cd8-e9e6-4810-b177-b08e84775435",
              "identityStoreArn": "arn:aws:identitystore::111122223333:identitystore/d-1234567890"
            },
            "credentialId" : "cdee2490-82ed-43b3-96ee-b75fbf0b97a5"
         },
         "eventTime":"2017-11-29T18:48:28Z",
         "eventSource":"sso.amazonaws.com",
         "eventName":"ListApplications",
         "awsRegion":"us-east-1",
         "sourceIPAddress":"203.0.113.0",
         "userAgent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_11_6) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/62.0.3202.94 Safari/537.36",
         "requestParameters":null,
         "responseElements":null,
         "requestID":"de6c0435-ce4b-49c7-9bcc-bc5ed631ce04",
         "eventID":"e6e1f3df-9528-4c6d-a877-6b2b895d1f91",
         "eventType":"AwsApiCall",
         "recipientAccountId":"111122223333"
      }
   ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/using-the-portal.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/using-the-portal.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/configure-the-access-portal.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/configure-the-access-portal.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Configure the AWS access portal" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/howtoactivateaccount.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/howtoactivateaccount.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Activating the AWS access portal for first-time IAM Identity Center users" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/howtochangeURL.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/howtochangeURL.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Customizing the AWS access portal URL" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/understanding-sso-entries.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; it is the CloudTrail log entry of a `ListApplications` action performed by an IAM Identity Center user within the AWS access portal.
- The `Topics` link list of the merged "Configure the AWS access portal" page is not reproduced.

## Related

- [identity-center-aws-access-portal](./README.md)
- [Confirm users can sign in to the AWS access portal](./howtosigninprocedure.md)
- [Use the AWS access portal](./access-portal-for-workforce-users.md)
- [Signing in to the AWS access portal](./howtosignin.md)
