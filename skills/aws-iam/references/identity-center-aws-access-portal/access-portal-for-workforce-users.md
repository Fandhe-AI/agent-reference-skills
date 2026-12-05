---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/access-portal-for-workforce-users.html
---

# Use the AWS access portal

## Signature / Usage

You can launch multiple applications by choosing the AWS account or application tab in the portal. The presence of application icons in your AWS access portal means that an administrator from your company has granted you access to those AWS accounts or applications. It also means that you can access all these accounts or applications from the AWS access portal without additional sign-in prompts.

### How to use the AWS access portal

To use the AWS access portal:

1. **Get your portal URL** from your administrator (typically looks like `https://your-company.awsapps.com/start`).

1. **Sign in** using the credentials provided by your administrator.

1. **Choose the accounts and applications** in your portal that you want to access.

Your administrator controls what you see in the portal based on your role and permissions. Contact your administrator to request additional access in the these situations:

- You do not see an AWS account or application that you need to access.
- The access that you have to a given account or application isn't what you expected.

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

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/access-portal-for-workforce-users.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/access-portal-for-workforce-users.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/understanding-sso-entries.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; it is the CloudTrail log entry of a `ListApplications` action performed by an IAM Identity Center user within the AWS access portal.
- The `Topics` link list of the source is not reproduced.

## Related

- [identity-center-aws-access-portal](./README.md)
- [Setting up and using the AWS access portal](./using-the-portal.md)
- [Signing in to the AWS access portal](./howtosignin.md)
- [Resetting your AWS access portal user password](./resetpassword-accessportal.md)
- [Getting IAM Identity Center user credentials for the AWS CLI or AWS SDKs](./howtogetcredentials.md)
- [Creating shortcut links to AWS Management Console destinations](./createshortcutlink.md)
- [Registering your device for MFA](./user-device-registration.md)
- [Viewing and ending your active session](./end-user-how-to-end-active-sessions-accessportal.md)
