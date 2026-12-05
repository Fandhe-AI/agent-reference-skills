---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/how-to-manage-device.html
---

# Renaming and deleting MFA devices in IAM Identity Center

## Signature / Usage

IAM Identity Center administrators can use the following procedures to rename or delete a user's MFA device.

**To rename an MFA device**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. In the left navigation pane, choose **Users**. Choose the user in the list. Don't select the checkbox next to the user for this step.

1. On the user details page, choose the **MFA devices** tab, select the device, and then choose **Rename**.

1. When prompted, enter the new name and then choose **Rename**.

**To delete an MFA device**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. In the left navigation pane, choose **Users**. Choose the user in the list.

1. On the user details page, choose the **MFA devices** tab, select the device, and then choose **Delete**.

1. To confirm, type **DELETE**, and then choose **Delete**.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/sign-in-events-examples.html

```
{
   "eventVersion":"1.08",
   "userIdentity":{
      "type":"IdentityCenterUser",
      "arn":"",
      "accountId":"111122223333",
      "accessKeyId":"",
      "onBehalfOf": {
         "userId": "94d00cd8-e9e6-4810-b177-b08e84725435",
         "identityStoreArn": "arn:aws:identitystore::111122223333:identitystore/d-1234567890" 
      },
      "credentialId" : "8f761cae-883d-4a3d-af67-3abf46488f71"
   },
   "eventTime":"2020-12-08T20:40:27Z",
   "eventSource":"signin.amazonaws.com",
   "eventName":"CredentialVerification",
   "awsRegion":"us-east-1",
   "sourceIPAddress":"203.0.113.0",
   "userAgent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/87.0.4280.66 Safari/537.36",
   "requestParameters":null,
   "responseElements":null,
   "additionalEventData":{
      "AuthWorkflowID":"303486b5-fce1-4d59-ba1d-eb3acb790729",
      "CredentialType":"TOTP"
   },
   "requestID":"c40a691f-eeb1-4352-b286-5e909f96f318",
   "eventID":"e889ff1d-fcaf-454f-805d-7132cf2362a4",
   "readOnly":false,
   "eventType":"AwsServiceEvent",
   "managementEvent":true,
   "eventCategory":"Management",
   "recipientAccountId":"111122223333",
   "serviceEventDetails":{
      "CredentialVerification":"Success"
   }
}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/how-to-manage-device.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/how-to-manage-device.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/sign-in-events-examples.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed sign-in event records a successful verification with a managed virtual authenticator app (TOTP).

## Related

- [identity-center-workforce-access](./README.md)
- [Register an MFA device for users](./how-to-register-device.md)
- [Available MFA types for IAM Identity Center](./mfa-types.md)
