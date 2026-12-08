---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-grant-view.html
---

# View a grant

## Signature / Usage

You can view the details of an access grant in your Amazon S3 Access Grants instance by using the Amazon S3 console, the AWS Command Line Interface (AWS CLI), the Amazon S3 REST API, and the AWS SDKs.

### Using the S3 console

**To view the details of an access grant**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Access Grants**.

1. On the **S3 Access Grants** page, choose the Region that contains the S3 Access Grants instance that you want to work with.

1. Choose **View details** for the instance.

1. On the details page, choose the **Grants** tab.

1. In the **Grants** section, find the access grant that you want to view. To filter the list of grants, use the search box.

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

To use the following example commands, replace the `{{user input placeholders}}` with your own information.

**Example – Get the details of an access grant**

```
aws s3control get-access-grant \
--account-id {{111122223333}} \
--access-grant-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Response:

Adapted (not in the official docs): the grant ARN uses `access-grants/default/grant/<ID>`, as in the `list-access-grants` response on the same page.

```
{
    "CreatedAt": "{{2023-05-31T18:41:34.663000+00:00}}",
    "AccessGrantId": "{{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}",
    "AccessGrantArn": "arn:aws:s3:{{us-east-2}}:{{111122223333}}:access-grants/default/grant/{{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}",
    "Grantee": {
        "GranteeType": "{{IAM}}",
        "GranteeIdentifier": "arn:aws:iam::{{111122223333}}:user/{{data-consumer-3}}"
    },
    "Permission": "{{READ}}",
    "AccessGrantsLocationId": "{{12a6710f-5af8-41f5-b035-0bc795bf1a2b}}",
    "AccessGrantsLocationConfiguration": {
        "S3SubPrefix": "{{prefixB*}}"
    },
    "GrantScope": "s3://{{amzn-s3-demo-bucket}}/"
}
```

**Example – List all of the access grants in an S3 Access Grants instance**
You can optionally use the following parameters to restrict the results to an S3 prefix or AWS Identity and Access Management (IAM) identity:
- **Subprefix** – `--grant-scope s3://{{bucket-name/prefix*}}`
- **IAM identity** – `--grantee-type IAM` and `--grantee-identifier arn:aws:iam::{{123456789000}}:role/{{accessGrantsConsumerRole}}`

```
aws s3control list-access-grants \
--account-id {{111122223333}}
```
### Using the REST API

You can use Amazon S3 API operations to view the details of an access grant and list all access grants in an S3 Access Grants instance. For information about the REST API support for managing access grants, see the following sections in the *Amazon Simple Storage Service API Reference*:
- [GetAccessGrant](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessGrant.html)
- [ListAccessGrants](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListAccessGrants.html)

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-grant-view.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-grant-view.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the `get-access-grant` response writes the grant ARN as `.../access-grants/default/grant-<ID>`; the `list-access-grants` response on the same page (https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-grant-view.html, retrieved 2026-12-08) writes it as `.../access-grants/default/grant/<ID>`, which matches the `accessgrant` ARN `arn:${Partition}:s3:${Region}:${Account}:access-grants/default/grant/${Token}` in the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html, retrieved 2026-12-01; this skill's `references/iam-actions/s3-1.md` and `s3-2.md`).
- Omitted: the response of the `list-access-grants` example, because its JSON is not valid (a comma after the last entry of `AccessGrantsList`, also on the rendered page retrieved 2026-12-08).
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).

## Related

- [access-control](./README.md)
- [Managing access with S3 Access Grants](./access-grants.md)
- [Update a registered location](./access-grants-location-edit.md)
- [Delete a registered location](./access-grants-location-delete.md)
- [Create grants](./access-grants-grant-create.md)
- [Delete a grant](./access-grants-grant-delete.md)
- [Request access to Amazon S3 data through S3 Access Grants](./access-grants-credentials.md)
- [Accessing S3 data using credentials vended by S3 Access Grants](./access-grants-get-data.md)
