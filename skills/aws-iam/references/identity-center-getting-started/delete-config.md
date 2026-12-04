---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/delete-config.html
---

# Delete your IAM Identity Center instance

## Signature / Usage

When an IAM Identity Center instance is deleted, all the data in that instance is deleted and cannot be recovered. The following table describes what data is deleted based on the directory type that is configured in IAM Identity Center.

| What data gets deleted | Connected directory - AWS Managed Microsoft AD, AD Connector, or external identity provider | IAM Identity Center identity store | 
| --- | --- | --- | 
| All permission sets you have configured for AWS accounts | Yes  | Yes  | 
| All applications you have configured in IAM Identity Center | Yes  | Yes  | 
| All user assignments you have configured for AWS accounts and applications | Yes  | Yes  | 
| All users and groups in the directory or store | N/A | Yes  | 

If you replicated your IAM Identity Center instance to additional Regions, you must remove those Regions before deleting the instance.

Use the following procedure to delete your IAM Identity Center instance.

**To delete your IAM Identity Center instance**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. In the left navigation pane, choose **Settings**.

1. On the **Settings** page, choose the **Management** tab.

1. In the **Delete IAM Identity Center configuration** section, choose **Delete**.

1. In the **Delete IAM Identity Center configuration** dialog, select each checkbox to acknowledge you understand that your data will be deleted. Type your IAM Identity Center instance in the text box, and then choose **Confirm**.

Adapted (not in the official docs): the official page has no code; this command removes an additional Region (the precondition above) and is built from the `RemoveRegion` operation (`InstanceArn`, `RegionName`) in the sso-admin API reference page of this skill, mirroring the official `add-region` example. Run it from the primary Region; the primary Region cannot be removed.

```bash
aws sso-admin remove-region \
    --instance-arn arn:aws:sso:::instance/ssoins-1234567890abcdef \
    --region-name eu-west-1
```

## Notes

<!-- markdownlint-disable MD045 -->

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/delete-config.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/delete-config.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Adapted (not in the official docs): the source says "| ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source page has no code, so the `remove-region` command is derived from the `RemoveRegion` operation in `references/api/sso-admin/operations-2.md` (this skill; Smithy model, retrieved 2026-12-02) and mirrors the official `add-region` example at https://docs.aws.amazon.com/singlesignon/latest/userguide/replicate-to-additional-region.html. `RemoveRegion` is asynchronous (the Region status is REMOVING until the workflow completes); wait for it to finish before deleting the instance.

## Related

- [identity-center-getting-started](./README.md)
- [Use Service Control Policies to control account instance creation](./control-account-instance.md)
- [Enable IAM Identity Center](./enable-identity-center.md)
