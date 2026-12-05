---
source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/logging-using-cloudtrail.html
---

# Logging IAM Roles Anywhere API calls using AWS CloudTrail

## Signature / Usage

AWS Identity and Access Management Roles Anywhere is integrated with AWS CloudTrail, a service that provides a record of actions taken by a user, role, or an AWS service in IAM Roles Anywhere. CloudTrail captures all API calls for IAM Roles Anywhere as events. The calls captured include calls from the IAM Roles Anywhere console and code calls to the IAM Roles Anywhere API operations. If you create a trail, you can enable continuous delivery of CloudTrail events to an Amazon S3 bucket, including events for IAM Roles Anywhere. If you don't configure a trail, you can still view the most recent events in the CloudTrail console in **Event history**. Using the information collected by CloudTrail, you can determine the request that was made to IAM Roles Anywhere, the IP address from which the request was made, who made the request, when it was made, and additional details.

To learn more about CloudTrail, see the [AWS CloudTrail User Guide](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html).

### IAM Roles Anywhere information in CloudTrail

CloudTrail is enabled on your AWS account when you create the account. When activity occurs in IAM Roles Anywhere, that activity is recorded in a CloudTrail event along with other AWS service events in **Event history**. You can view, search, and download recent events in your AWS account. For more information, see [Viewing events with CloudTrail Event history](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html).

For an ongoing record of events in your AWS account, including events for IAM Roles Anywhere, create a trail. A *trail* enables CloudTrail to deliver log files to an Amazon S3 bucket. By default, when you create a trail in the console, the trail applies to all AWS Regions. The trail logs events from all Regions in the AWS partition and delivers the log files to the Amazon S3 bucket that you specify. Additionally, you can configure other AWS services to further analyze and act upon the event data collected in CloudTrail logs. For more information, see the following:
- [Overview for creating a trail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-create-and-update-a-trail.html)
- [CloudTrail supported services and integrations](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-aws-service-specific-topics.html)
- [Configuring Amazon SNS notifications for CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/configure-sns-notifications-for-cloudtrail.html)
- [Receiving CloudTrail log files from multiple regions](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/receive-cloudtrail-log-files-from-multiple-regions.html) and [Receiving CloudTrail log files from multiple accounts](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-receive-logs-from-multiple-accounts.html)

All IAM Roles Anywhere actions are logged by CloudTrail and are documented in the [IAM Roles Anywhere API Reference](https://docs.aws.amazon.com/rolesanywhere/latest/APIReference/Welcome.html). For example, calls to the `CreateTrustAnchor`, `ListProfiles`, and `CreateSession` operations generate entries in the CloudTrail log files. In addition, the userIdentity element's Role Session Name property is the hex-encoded serial number of the certificate the session was created with and can be used to track a session back to it.

If you assign aliases to trust anchors, profiles, or certificate revocation lists (CRLs), the alias names and alias ARNs appear in the CloudTrail events for the operations that set or change them, and in the events for `CreateSession` requests that use an alias ARN. For more information, see [Aliases in CloudTrail logs](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/resource-aliases.html#resource-aliases-cloudtrail).

Every event or log entry contains information about who generated the request. The identity information helps you determine the following:
- Whether the request was made with root or AWS Identity and Access Management (IAM) user credentials.
- Whether the request was made with temporary security credentials for a role or federated user.
- Whether the request was made by another AWS service.

For more information, see the [CloudTrail userIdentity element](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-event-reference-user-identity.html).

### Understanding IAM Roles Anywhere log file entries

A trail is a configuration that enables delivery of events as log files to an Amazon S3 bucket that you specify. CloudTrail log files contain one or more log entries. An event represents a single request from any source and includes information about the requested action, the date and time of the action, request parameters, and so on. CloudTrail log files aren't an ordered stack trace of the public API calls, so they don't appear in any specific order. 

The following example shows a CloudTrail log entry that demonstrates the `UpdateProfile` operation.

```json
{
  "eventVersion": "1.08",
  "userIdentity": {
    "type": "AssumedRole",
    "principalId": "AROAZR5EMTJKE753U4ZDS:test-session",
    "arn": "arn:aws:sts::111122223333:assumed-role/Admin/test-session",
    "accountId": "111122223333",
    "accessKeyId": "AKIAIOSFODNN7EXAMPLE",
    "sessionContext": {
      "sessionIssuer": {
        "type": "Role",
        "principalId": "AROAZR5EMTJKE753U4ZDS",
        "arn": "arn:aws:iam::111122223333:role/Admin",
        "accountId": "111122223333",
        "userName": "Admin"
      },
      "webIdFederationData": {},
      "attributes": {
        "creationDate": "2022-03-21T22:40:46Z",
        "mfaAuthenticated": "false"
      }
    }
  },
  "eventTime": "2022-07-01T18:11:27Z",
  "eventSource": "rolesanywhere.amazonaws.com",
  "eventName": "UpdateProfile",
  "awsRegion": "us-east-1",
  "sourceIPAddress": "1.1.1.1",
  "userAgent": "test-agent",
  "requestParameters": {
    "durationSeconds": 3600,
    "managedPolicyArns": [
        "arn:aws:iam::aws:policy/AdministratorAccess",
        "arn:aws:iam::aws:policy/AmazonS3ReadOnlyAccess"
    ],
    "name": "Updated Test Profile",
    "profileId": "0ace5b12-24b9-427e-a483-c55884852fbf",
    "sessionPolicy": "{\n  \"Version\":\"2012-10-17\",\n  \"Statement\":[\n    {\n      \"Effect\":\"Allow\",\n      \"Action\":\"s3:ListObjects\",\n      \"Resource\":\"*\"\n    }\n  ]\n}\n"
},
"responseElements": {
  "profile": {
      "createdAt": "2022-07-01T18:11:27.380711Z",
      "createdBy": "arn:aws:sts::111122223333:assumed-role/Admin/test-session",
      "durationSeconds": 3600,
      "enabled": false,
      "managedPolicyArns": [
          "arn:aws:iam::aws:policy/AdministratorAccess",
          "arn:aws:iam::aws:policy/AmazonS3ReadOnlyAccess"
      ],
      "name": "Updated Test Profile",
      "profileArn": "arn:aws:rolesanywhere:us-east-1:111122223333:profile/0ace5b12-24b9-427e-a483-c55884852fbf",
      "profileId": "0ace5b12-24b9-427e-a483-c55884852fbf",
      "requireInstanceProperties": false,
      "roleArns": [
          "arn:aws:iam::111122223333:role/test-role"
      ],
      "sessionPolicy": "{\n  \"Version\":\"2012-10-17\",\n  \"Statement\":[\n    {\n      \"Effect\":\"Allow\",\n      \"Action\":\"s3:ListObjects\",\n      \"Resource\":\"*\"\n    }\n  ]\n}\n",
      "updatedAt": "2022-07-01T18:11:27.936687Z"
  }
},
  "requestID": "ca28860f-504a-4f2d-9f3f-f9cfb4ba0491",
  "eventID": "a7bb90c3-c47b-4832-88e7-aeaccda21f1a",
  "readOnly": false,
  "eventType": "AwsApiCall",
  "managementEvent": true,
  "recipientAccountId": "111122223333",
  "eventCategory": "Management",
  "tlsDetails": {
    "clientProvidedHostHeader": "rolesanywhere.us-east-1.amazonaws.com"
  }
}
```

### CreateSession `additionalEventData`

CloudTrail events for the `CreateSession` action include an `additionalEventData` object. This object records signing characteristics that IAM Roles Anywhere detected while authenticating the request. Use these fields to audit whether the clients in your fleet sign requests in a way that conforms to the IAM Roles Anywhere authentication signing process. Each field describes what IAM Roles Anywhere detected.

The `additionalEventData` object appears only on `CreateSession` events for requests that authenticated successfully. IAM Roles Anywhere omits the object when it rejects a request because of an invalid signature, an untrusted signing certificate, or a revoked certificate.

`missingSignedHeaders`  
Lists the HTTP headers that are relevant to authentication and that appeared on the request. These headers were not included in the `SignedHeaders` portion of the `Authorization` header.  
IAM Roles Anywhere checks a fixed set of headers that must be covered by the signature: `host`, `x-amz-x509`, `x-amz-x509-chain`, `x-amz-date`, and `content-type`. IAM Roles Anywhere checks `host` on every request and checks the other four only when they appear on the request.  
IAM Roles Anywhere does not evaluate infrastructure headers that intermediaries add after signing the request—for example, `X-Amzn-Trace-Id`, `X-Amz-Cf-Id`, or `X-Forwarded-For`. Those headers never appear in this list.  
An empty list means the signature covered every checked header.

`postEmptyBody`  
Specifies whether the request combines a `POST` method, a non-empty query string, and an empty request body. That combination exercises a canonicalization code path that does not conform to the SigV4 specification. A `true` value identifies a client that sends `CreateSession` parameters in the query string instead of the JSON body. To clear the flag, move the parameters into the JSON body.

`algorithmMismatch`  
Specifies whether the signing algorithm declared in the `Authorization` header is unsupported for the signing certificate. The value is `true` when the declared algorithm implies a key type that does not match the certificate's public key—for example, `AWS4-X509-RSA-SHA256` declared with an ECDSA certificate. The value is also `true` when the declared digest is not `SHA-256`. IAM Roles Anywhere supports only `SHA-256`. For more information about the supported algorithm strings, see [Task 2: Create a string to sign](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/authentication-sign-process.html#authentication-task2).

A request that conforms to the IAM Roles Anywhere authentication signing process produces an `additionalEventData` block with an empty `missingSignedHeaders` list and `false` for both boolean fields, as shown in the following example:

```json
"additionalEventData": {
  "missingSignedHeaders": [],
  "postEmptyBody": false,
  "algorithmMismatch": false
}
```

The following example shows the `additionalEventData` block for a request flagged for two non-conforming behaviors: two required headers were not covered by the signature, and the request sent parameters in the query string with an empty body:

```json
"additionalEventData": {
  "missingSignedHeaders": ["host", "x-amz-date"],
  "postEmptyBody": true,
  "algorithmMismatch": false
}
```

### Monitoring authentications with IAM Roles Anywhere subjects

You can use the **Subject Activity** tab in the IAM Roles Anywhere console to visualize and audit activities for certificates that are authenticated with IAM Roles Anywhere. A *subject* represents a unique identity defined by the X.509 subject of any certificates you use to authenticate with IAM Roles Anywhere. IAM Roles Anywhere creates a subject for you at the time of authentication if there isn't one already for the X.509 subject. Each subject contains the most recent certificates you have used with IAM Roles Anywhere.

**To view the history of an X.509 subject**

1. Sign in to the [IAM Roles Anywhere console](https://console.aws.amazon.com/rolesanywhere/home). 

1. Navigate to the **Subject activity** tab. 

1. In the list of certificates records grouped by X.509 **Subject**, choose the **Subject** record that you want to check. 

1. On the **Subject details** page, view the details of the subject record. 

1. In the **Certificates** section, you can see the most recent record for certificates authenticated with IAM Roles Anywhere that have the same certificate subject. 

1. Choose the **Serial number** record to view or copy the certificate body. 

## Notes

- Source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/logging-using-cloudtrail.html (Markdown twin https://docs.aws.amazon.com/rolesanywhere/latest/userguide/logging-using-cloudtrail.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-04)
- Source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/monitoring-subjects.html (Markdown twin https://docs.aws.amazon.com/rolesanywhere/latest/userguide/monitoring-subjects.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-04): merged as "Monitoring authentications with IAM Roles Anywhere subjects" (decision 2026-12-02).
- Caution: the CloudTrail log example records a profile with the AdministratorAccess managed policy and a session policy with "Resource":"*"; it is an intentionally broad official example of a log entry, so narrow managed policies and session policies before using such a profile outside a sandbox account.

## Related

- [roles-anywhere](./README.md)
- [Using aliases for trust anchors, profiles, and CRLs](./resource-aliases.md)
- [The IAM Roles Anywhere authentication signing process](./authentication-sign-process.md)
- [Customize notification settings in IAM Roles Anywhere](./customize-notification-settings.md)
