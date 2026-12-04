---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-services-that-work-with-iam.html
---

# AWS services that work with IAM (part 4 of 4)

## Signature / Usage

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/reference-arns.html

```
arn:{{partition}}:{{service}}:{{region}}:{{account-id}}:{{resource-id}}
arn:{{partition}}:{{service}}:{{region}}:{{account-id}}:{{resource-type}}/{{resource-id}}
arn:{{partition}}:{{service}}:{{region}}:{{account-id}}:{{resource-type}}:{{resource-id}}
```

## Options / Props

### Services that work with IAM

|  **Service**  |  **Actions**  |  **Resource-level permissions**  | **Resource-based policies** |  **ABAC**  |  **Temporary credentials**  |  **Service-linked roles**  | 
| --- | --- | --- | --- | --- | --- | --- | 
|  [AWS SQL Workbench](https://docs.aws.amazon.com/redshift/latest/mgmt/connecting-using-workbench.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [AWS Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/security.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) [Yes](https://docs.aws.amazon.com/step-functions/latest/dg/tag-based-policies.html) | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [AWS Storage Gateway](https://docs.aws.amazon.com/filegateway/latest/files3/security-iam.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
| [AWS Supply Chain](https://docs.aws.amazon.com/aws-supply-chain/latest/adminguide/security-iam.html) | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [AWS Support](https://docs.aws.amazon.com/awssupport/latest/user/getting-started.html#accessing-support)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) [Yes](https://docs.aws.amazon.com/awssupport/latest/user/using-service-linked-roles-sup.html) | 
|  [AWS Support App in Slack](https://docs.aws.amazon.com/awssupport/latest/user/aws-support-app-for-slack.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [AWS Support Console](https://docs.aws.amazon.com/awssupport/latest/user/support-console-access-control.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [AWS Support Plans](https://docs.aws.amazon.com/awssupport/latest/user/security-support-plans.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [AWS Sustainability](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/what-is-ccft.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [AWS Systems Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/auth-and-access-control.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-maybe.png) Partial | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) [Yes](https://docs.aws.amazon.com/systems-manager/latest/userguide/using-service-linked-roles.html) | 
|  [AWS Systems Manager for SAP](https://docs.aws.amazon.com/systems-manager/index.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [AWS Systems Manager GUI Connect](https://docs.aws.amazon.com/systems-manager/latest/userguide/fleet-rdp.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [AWS Systems Manager Incident Manager](https://docs.aws.amazon.com/incident-manager/latest/userguide/what-is-incident-manager.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) [Yes](https://docs.aws.amazon.com/incident-manager/latest/userguide/security_iam_resource-based-policy-examples.html) | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) [Yes](https://docs.aws.amazon.com/incident-manager/latest/userguide/using-service-linked-roles.html) | 
|  [AWS Systems Manager Incident Manager Contacts](https://docs.aws.amazon.com/incident-manager/latest/userguide/contacts.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) [Yes](https://docs.aws.amazon.com/incident-manager/latest/userguide/security_iam_resource-based-policy-examples.html) | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [AWS Systems Manager Quick Setup](https://docs.aws.amazon.com/systems-manager/latest/userguide/quick-setup-getting-started.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [Tag Editor](https://docs.aws.amazon.com/ARG/latest/userguide/supported-resources.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [AWS Tax Settings](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/control-access-billing.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [AWS Telco Network Builder](https://docs.aws.amazon.com/tnb/latest/ug/security-iam.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [Amazon Textract](https://docs.aws.amazon.com/textract/latest/dg/)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [Amazon Timestream](https://docs.aws.amazon.com/timestream/latest/developerguide/what-is-timestream.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [Amazon Timestream Influxdb](https://docs.aws.amazon.com/timestream/latest/developerguide/security-iam-for-influxdb.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) [Yes](https://docs.aws.amazon.com/timestream/latest/developerguide/using-service-linked-roles.html) | 
|  [AWS Tiros API (for Reachability Analyzer)](https://docs.aws.amazon.com/vpc/latest/reachability/security_iam_required-API-permissions.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
| [Amazon Transcribe](https://docs.aws.amazon.com/transcribe/latest/dg/auth-and-access-control.html) | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [AWS Transfer Family](https://docs.aws.amazon.com/transfer/latest/userguide/security-iam.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [AWS Transform](https://docs.aws.amazon.com/transform/latest/userguide/security-iam.html#security_iam_access-manage)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
| [Amazon Translate](https://docs.aws.amazon.com/translate/latest/dg/security-iam.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
| [AWS Trusted Advisor](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html) | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-maybe.png) Partial ([Info](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-services-that-work-with-iam.html#swwiam_footnotes_trustedadvisor)) | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-maybe.png) Partial | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) [Yes](https://docs.aws.amazon.com/awssupport/latest/user/using-service-linked-roles-ta.html) | 
| [AWS User Notifications](https://docs.aws.amazon.com/notifications/latest/userguide/security-iam.html) | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) [Yes](https://docs.aws.amazon.com/notifications/latest/userguide/using-service-linked-roles.html) | 
| [AWS User Notifications Contacts](https://docs.aws.amazon.com/notifications/latest/userguide/security-iam.html) | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [AWS User Subscriptions](https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/security-iam-service-with-iam.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [AWS Verified Access](https://docs.aws.amazon.com/verified-access/latest/ug/security_iam_id-based-policy-examples.html#security_iam_id-based-policy-examples-create-instance)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [Amazon Verified Permissions](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/security-iam.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [Amazon Virtual Private Cloud (Amazon VPC)](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_IAM.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-maybe.png) Partial ([Info](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-services-that-work-with-iam.html#swwiam_footnotes_vpc)) | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-maybe.png) Partial ([Info](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-services-that-work-with-iam.html#swwiam_footnotes_vpc)) | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-maybe.png) [Partial ([Info](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-services-that-work-with-iam.html#swwiam_footnotes_vpc))](https://docs.aws.amazon.com/vpc/latest/tgw/service-linked-roles.html) | 
|  [Amazon VPC Lattice](https://docs.aws.amazon.com/vpc-lattice/latest/ug/security_iam_service-with-iam.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) [Yes](https://docs.aws.amazon.com/vpc-lattice/latest/ug/using-service-linked-roles.html) | 
|  [Amazon VPC Lattice Services](https://docs.aws.amazon.com/vpc-lattice/latest/ug/security_iam_service-with-iam.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [AWS WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-auth-and-access-control.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) [Yes](https://docs.aws.amazon.com/waf/latest/developerguide/using-service-linked-roles.html) | 
|  [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-auth-and-access-control.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) [Yes](https://docs.aws.amazon.com/waf/latest/developerguide/classic-using-service-linked-roles.html) | 
|  [AWS WAF Regional](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-auth-and-access-control.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) [Yes](https://docs.aws.amazon.com/waf/latest/developerguide/classic-using-service-linked-roles.html) | 
| [AWS Well-Architected Tool](https://docs.aws.amazon.com/wellarchitected/latest/userguide/security_iam_service-with-iam.html) | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [AWS Wickr](https://docs.aws.amazon.com/wickr/latest/adminguide/security-iam.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [Amazon WorkMail](https://docs.aws.amazon.com/workmail/latest/adminguide/security-iam.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) [Yes](https://docs.aws.amazon.com/workmail/latest/adminguide/using-service-linked-roles.html) | 
|  [Amazon WorkMail Message Flow](https://docs.aws.amazon.com/workmail/latest/adminguide/lambda-content.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [Amazon WorkSpaces](https://docs.aws.amazon.com/workspaces/latest/adminguide/wsp_iam.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [AWS WorkSpaces Managed Instances](https://docs.aws.amazon.com/workspaces/latest/userguide/workspaces-instances-access-control.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
|  [Amazon WorkSpaces Secure Browser](https://docs.aws.amazon.com/workspaces-web/latest/adminguide/security-iam.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) [Yes](https://docs.aws.amazon.com/workspaces-web/latest/adminguide/using-service-linked-roles.html) | 
|  [Amazon WorkSpaces Thin Client](https://docs.aws.amazon.com/workspaces-thin-client/latest/ag/security-iam.html)  | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 
| [AWS X-Ray](https://docs.aws.amazon.com/xray/latest/devguide/xray-permissions.html) | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-maybe.png) [Partial ([Info](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-services-that-work-with-iam.html#swwiam_footnotes_xray))](https://docs.aws.amazon.com/xray/latest/devguide/security_iam_id-based-policy-examples.html#xray-permissions-resources)) | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-maybe.png) Partial ([Info](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-services-that-work-with-iam.html#swwiam_footnotes_xray)) | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/icon-no.png) No | 

### More information

#### Amazon CloudSearch

Amazon CloudSearch does not support credentials vended from `GetScopedCredentials`. For more information, see [Services not supported by GetScopedCredentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_getscopedcredentials.html#id_credentials_temp_control-access_getscopedcredentials_unsupported-services).

#### AWS CloudTrail

CloudTrail supports resource-based policies on CloudTrail Lake event data stores, dashboards, and channels used for integrations with event sources outside of AWS.

#### Amazon CloudWatch

CloudWatch service-linked roles cannot be created using the AWS Management Console, and support only the [Alarm Actions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/UsingAlarmActions.html) feature.

#### AWS CodeBuild

CodeBuild supports cross-account resource sharing using AWS RAM.

CodeBuild supports ABAC for project-based actions.

#### AWS Config

AWS Config supports resource-level permissions for multi-account multi-Region data aggregation and AWS Config Rules. For a list of supported resources, see the **Multi-Account Multi-Region Data Aggregation** section and **AWS Config Rules** section of the [AWS Config API Guide](https://docs.aws.amazon.com/config/latest/APIReference/Welcome.html).

#### AWS Database Migration Service

You can create and modify policies that are attached to AWS KMS encryption keys you create to encrypt data migrated to supported target endpoints. The supported target endpoints include Amazon Redshift and Amazon S3. For more information, see [Creating and Using AWS KMS Keys to Encrypt Amazon Redshift Target Data](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.Redshift.html#CHAP_Target.Redshift.KMSKeys) and [Creating AWS KMS Keys to Encrypt Amazon S3 Target Objects](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.S3.html#CHAP_Target.S3.KMSKeys) in the *AWS Database Migration Service User Guide*.

#### Amazon Elastic Compute Cloud

Amazon EC2 service-linked roles can be used only for the following features: [Spot Instance Requests](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-requests.html#service-linked-roles-spot-instance-requests), [Spot Fleet Requests](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-fleet-requests.html#service-linked-roles-spot-fleet-requests), [Amazon EC2 Fleets](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/manage-ec2-fleet.html#ec2-fleet-service-linked-role), and [Fast launching for Windows instances](https://docs.aws.amazon.com/AWSEC2/latest/WindowsGuide/windows-ami-version-history.html#win-ami-config-fast-launch).

#### Amazon Elastic Container Service

Only some Amazon ECS actions [support resource-level permissions](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security_iam_service-with-iam.html#ecs-supported-iam-actions-resources).

#### AWS Elemental MediaPackage

MediaPackage supports service-linked roles for publishing customer access logs to CloudWatch but not for other API actions.

#### AWS Identity and Access Management

IAM supports only one type of resource-based policy called a role *trust policy*, which is attached to an IAM role. For more information, see [Grant a user permissions to switch roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_permissions-to-switch.html).

IAM supports tag-based access control for most IAM resources. For more information, see [Tags for AWS Identity and Access Management resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html).

Only some of the API actions for IAM can be called with temporary credentials. For more information, see [Comparing your API options](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_request.html).

#### AWS IoT

Devices connected to AWS IoT are authenticated by using X.509 certificates or using Amazon Cognito Identities. You can attach AWS IoT policies to an X.509 certificate or Amazon Cognito Identity to control what the device is authorized to do. For more information, see [Security and Identity for AWS IoT](https://docs.aws.amazon.com/iot/latest/developerguide/iot-security-identity.html) in the *AWS IoT Developer Guide*. 

#### AWS Lambda

Lambda supports attribute-based access control (ABAC) for functions, event source mappings, and code signing configurations. Layers are not supported. For more information, see [Using attribute-based access control in Lambda](https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control.html).

Lambda doesn't have service-linked roles, but Lambda@Edge does. For more information, see [Service-Linked Roles for Lambda@Edge](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/lambda-edge-permissions.html#using-service-linked-roles) in the *Amazon CloudFront Developer Guide*.

#### Amazon Lightsail

Lightsail partially supports resource-level permissions and ABAC. For more information, see [Actions, resources, and condition keys for Amazon Lightsail](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazonlightsail.html).

#### Amazon Managed Streaming for Apache Kafka (MSK)

You can attach a cluster policy to an Amazon MSK cluster that has been configured for [multi-VPC connectivity](https://docs.aws.amazon.com/msk/latest/developerguide/aws-access-mult-vpc.html).

#### Amazon MemoryDB

Amazon MemoryDB does not support credentials vended from `GetScopedCredentials`. For more information, see [Services not supported by GetScopedCredentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_getscopedcredentials.html#id_credentials_temp_control-access_getscopedcredentials_unsupported-services).

#### Amazon Neptune

Some older versions of Amazon Neptune Database do not support credentials vended from `GetScopedCredentials`. For more information, see [Services not supported by GetScopedCredentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_getscopedcredentials.html#id_credentials_temp_control-access_getscopedcredentials_unsupported-services).

#### Multi-party approval

For Multi-party approval identity sources and approval teams, you can use all three ABAC condition keys: `aws:ResourceTag/{{key-name}}`, `aws:RequestTag/{{key-name}}`, and `aws:TagKeys`.

For sessions, you can only use the `aws:ResourceTag/{{key-name}}` condition key because:
- Sessions are not directly taggable resources.
- Sessions inherit tags from the approval team associated with them.

#### AWS Network Manager

AWS Cloud WAN also supports service-linked roles. For more information, see [AWS Cloud WAN service-linked roles](https://docs.aws.amazon.com/vpc/latest/cloudwan/cwan-using-service-linked-roles.html) in the *Amazon VPC AWS Cloud WAN Guide*.

#### Amazon OpenSearch

Some older versions of Amazon OpenSearch Service do not support credentials vended from `GetScopedCredentials`. For more information, see [Services not supported by GetScopedCredentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_getscopedcredentials.html#id_credentials_temp_control-access_getscopedcredentials_unsupported-services).

#### AWS Quick

Credentials vended from `GetScopedCredentials` may not work with AWS Quick APIs. For more information, see [Services not supported by GetScopedCredentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_getscopedcredentials.html#id_credentials_temp_control-access_getscopedcredentials_unsupported-services).

#### Amazon Redshift Serverless

Redshift Serverless supports resource-based policies to share snapshots.

#### Amazon Relational Database Service

Amazon Aurora is a fully managed relational database engine that's compatible with MySQL and PostgreSQL. You can choose the Aurora MySQL or Aurora PostgreSQL as the DB engine option when setting up new database servers through Amazon RDS. For more information, see [Identity and access management for Amazon Aurora](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.IAM.html) in the *Amazon Aurora User Guide*.

#### Amazon Rekognition

Resource-based policies are only supported for copying Amazon Rekognition Custom Labels models.

#### AWS Resource Groups

Users can assume a role with a policy that allows Resource Groups operations.

#### Amazon SageMaker AI

Service-linked roles are currently available for SageMaker AI Studio and SageMaker AI training jobs.

#### AWS Security Token Service

AWS STS does not have "resources," but does allow restricting access in a similar way to users. For more information, see [Denying Access to Temporary Security Credentials by Name](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_disable-perms.html#denying-access-to-credentials-by-name).

Only some of the API operations for AWS STS support calling with temporary credentials. For more information, see [Comparing your API options](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_request.html).

#### Amazon Simple Email Service

You can only use resource-level permissions in policy statements that refer to actions related to sending email, such as `ses:SendEmail` or `ses:SendRawEmail`. For policy statements that refer to any other actions, the Resource element can only contain `*`.

Only the Amazon SES API supports temporary security credentials. The Amazon SES SMTP interface does not support SMTP credentials that are derived from temporary security credentials.

#### Amazon Simple Storage Service

Amazon S3 supports tag-based authorization for [directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-tagging.html), object resources, [Amazon S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-manage-tags-dashboard.html), [Storage Lens groups](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-manage-tags.html), and [access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#using-tags-for-abac).

Amazon S3 supports service-linked roles for Amazon S3 Storage Lens.

#### AWS Trusted Advisor

API access to Trusted Advisor is through the Support API and is controlled by Support IAM policies.

#### Amazon Virtual Private Cloud

Amazon VPC supports attaching a single resource policy to a VPC endpoint to restrict what can be accessed through that endpoint. For more information about using resource-based policies to control access to resources from specific Amazon VPC endpoints, see [Control access to services using endpoint policies](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-access.html) in the *AWS PrivateLink Guide*.

#### AWS X-Ray

X-Ray does not support resource-level permissions for all actions. 

X-Ray supports tag-based access control for groups and sampling rules.

## Notes

- Part 4 of 4 of https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-services-that-work-with-iam.html
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-services-that-work-with-iam.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-services-that-work-with-iam.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/reference-arns.html (retrieved 2026-12-02): the source page has no code; the "Resource-level permissions" column refers to specifying individual resources by ARN, and this is the ARN format.
- The service icon images in the table cells are kept as in the source so the row-split table rows stay verbatim; MD045 is therefore disabled for this file. The `([Info](#swwiam_footnotes_<id>))` links in the table cells point to the footnotes on the official page by absolute URL (`https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-services-that-work-with-iam.html#swwiam_footnotes_<id>`; the source uses same-page anchors, which do not resolve inside this file). The footnote text is reproduced below in More information (the official page's `## More information` section, one `####` per service).

<!-- markdownlint-disable-file MD045 MD051 -->

## Related

- [reference](./README.md)
- [AWS services that work with IAM (part 1 of 4)](./reference-aws-services-that-work-with-iam-part-1.md)
- [AWS services that work with IAM (part 2 of 4)](./reference-aws-services-that-work-with-iam-part-2.md)
- [AWS services that work with IAM (part 3 of 4)](./reference-aws-services-that-work-with-iam-part-3.md)
