---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-manage-scope.html
---

# Manage the scope of your access points for directory buckets

## Signature / Usage

This section explains how to view and modify the scope of your access points for directory buckets using the AWS Command Line Interface, REST API, or AWS SDKs. You can use the access point scope to restrict access to specific prefixes or API operations.

### View the scope of your access points for directory buckets

You can use the AWS Management Console, AWS Command Line Interface, REST API, or AWS SDKs to view the scope of your access point for directory buckets.

#### Using the S3 console

**To view the scope of your access point for directory buckets**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation bar on the top of the page, choose the name of the currently displayed AWS Region. Next, choose the Region that you want to list access points for.

1. In the navigation pane on the left side of the console, choose **Access points for directory buckets**.

1. (Optional) Search for access points by name. Only access points in your selected AWS Region will appear here.

1. Choose the name of the access point you want to manage.

1. Choose the **Permissions** tab.

1. In the **Access point scope**, you can see the prefixes and permissions applied to the access point.

#### Using the AWS CLI

The following `get-access-point-scope` example command shows how you can use the AWS CLI to view the scope of your access point.

The following command shows the scope of the access point {{{{my-access-point}}}}--{{zoneID}}--xa-s3 for AWS account {{111122223333}}.

```bash,sh,zsh
aws s3control get-access-point-scope --name {{{{my-access-point}}}}--{{zoneID}}--xa-s3 --account-id {{111122223333}}      
```

For more information and examples, see [get-access-point-scope](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3control/get-access-point-scope.html) in the AWS CLI Command Reference.

**Example result of `get-access-point-scope`**

Adapted (not in the official docs): `Prefixes` is written as a string array and the comma after the `Permissions` array is added.

```JSON
{
    "Scope": {
        "Permissions": [
            "ListBucket",
            "PutObject"
        ],
  "Prefixes": [
            "MyPrefix1*",
            "MyObjectName.csv"
        ]
    }
}
```

#### Using the REST API

The following `GetAccessPointScope` example request shows how you can use the REST API to view the scope of your access point.

The following request shows the scope of the access point {{{{my-access-point}}}}--{{zoneID}}--xa-s3 for AWS account {{111122223333}}.

```http
GET /v20180820/accesspoint/{{{{my-access-point}}}}--{{zoneID}}--xa-s3/scope HTTP/1.1 
Host: s3express-control.{{region}}.amazonaws.com 
x-amz-account-id: {{111122223333}}
```

**Example result of `GetAccessPointScope`**

Adapted (not in the official docs): the `Scope` element is closed with `</Scope>`.

```JSON
      HTTP/1.1 200
      <?xml version="1.0" encoding="UTF-8"?>
      <GetAccessPointScopeResult>    
          <Scope>            
              <Prefixes>                
                  <Prefix>MyPrefix1*</Prefix>
                  <Prefix>MyObjectName.csv</Prefix>
              </Prefixes>            
              <Permissions>                 
                  <Permission>ListBucket</Permission>                 
                  <Permission>PutObject</Permission>
              </Permissions>     
              </Scope>
      </GetAccessPointScopeResult>
```

#### Using the AWS SDKs

You can use the AWS SDKs to view the scope of your access point. For more information, see [list of supported SDKs](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessPointScope.html#API_control_GetAccessPointScope_SeeAlso) in the Amazon Simple Storage Service API Reference.

### Modify the scope of your access point for directory buckets

You can use the AWS Management Console, AWS Command Line Interface, REST API, or AWS SDKs to modify the scope of your access points for directory buckets. Access point scope is used to restrict access to specific prefixes, API operations, or a combination of both.

You can include one or more of the following API operations as permissions:
- `PutObject`
- `GetObject`
- `DeleteObject`
- `ListBucket` (required for `ListObjectsV2`)
- `GetObjectAttributes`
- `AbortMultipartUpload`
- `ListBucketMultipartUploads`
- `ListMultipartUploadParts`

> [!NOTE]
> You can specify any amount of prefixes, but the total length of characters of all prefixes must be less than 256 bytes in size.

#### Using the S3 console

**To modify access point scope**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation bar on the top of the page, choose the name of the currently displayed AWS Region. Next, choose the Region that you want to list access points for.

1. In the navigation pane on the left side of the console, choose **Access points for directory buckets**.

1. (Optional) Search for access points by name. Only access points in your selected AWS Region will appear here.

1. Choose the name of the access point you want to manage.

1. Choose the **Permissions** tab.

1. In the **Access point scope** section, choose **Edit**.

1. To add or remove prefixes:

   1. To add a prefix, choose **Add prefix**. In the **Prefix** field, enter a prefix of the directory bucket. Repeat to add more prefixes.

   1. To remove a prefix, choose **Remove**.

1. To add or remove permissions:

   1. To add a permission, in the **Choose data operations** field, choose the permission.

   1. To remove a permission, choose the **X** next to the permission.

1. Choose **Save changes**.

#### Using the AWS CLI

The following `put-access-point-scope` example command shows how you can use the AWS CLI to modify the scope of your access point.

The following command modifies the access point scope of {{{{my-access-point}}}}--{{zoneID}}--xa-s3 for AWS account {{111122223333}}.

> [!NOTE]
> You can use wildcards in prefixes by using the asterisk (\*) character. If you want to use the asterisk character as a literal, add a backslash character (\\) before it to escape it.
> All prefixes have an implicit '\*' ending, meaning all paths withing the prefix will be included.
> When you modify the scope of an access point with the AWS CLI, you replace the existing scope.

```bash,sh,zsh
aws s3control put-access-point-scope --name {{{{my-access-point}}}}--{{zoneID}}--xa-s3 --account-id {{111122223333}} --scope Prefixes={{string}},Permissions={{string}}
```

For more information and examples, see [put-access-point-scope](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3control/put-access-point-scope.html) in the AWS CLI Command Reference.

#### Using the REST API

The following `PutAccessPointScope` example request shows how you can use the REST API to modify the scope of your access point.

The following request modifies the access point scope of {{{{my-access-point}}}}--{{zoneID}}--xa-s3 for AWS account {{111122223333}}.

> [!NOTE]
> You can use wildcards in prefixes by using the asterisk (\*) character. If you want to use the asterisk character as a literal, add a backslash character (\\) before it to escape it.
> All prefixes have an implicit '\*' ending, meaning all paths withing the prefix will be included.
> When you modify the scope of an access point with the API, you replace the existing scope.

Adapted (not in the official docs): the `Scope` element is closed with `</Scope>`.

```http
PUT /v20180820/accesspoint/{{{{my-access-point}}}}--{{zoneID}}--xa-s3/scope HTTP/1.1 
Host: s3express-control.{{region}}.amazonaws.com 
x-amz-account-id: {{111122223333}}
<?xml version="1.0" encoding="UTF-8"?>
<PutAccessPointScopeRequest>   
        <Scope>        
            <Prefixes>        
                <Prefix>Jane/*</Prefix>              
            </Prefixes>       
            <Permissions>        
                <Permission>PutObject</Permission>
                <Permission>GetObject</Permission>
            </Permissions>   
            </Scope>
    </PutAccessPointScopeRequest>
```

#### Using the AWS SDKs

You can use the AWS CLI, AWS SDKs, or REST API to modify the scope of your access point. For more information, see [list of supported SDKs](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutAccessPointScope.html#API_control_PutAccessPointScope_SeeAlso) in the Amazon Simple Storage Service API Reference.

### Delete the scope of your access points for directory buckets

You can use the AWS Management Console, AWS Command Line Interface, REST API, or AWS SDKs to delete the scope of your access points for directory buckets.

> [!NOTE]
> When you delete the scope of an access point, all prefixes and permissions are deleted.

#### Using the S3 console

**To delete access point scope**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation bar on the top of the page, choose the name of the currently displayed AWS Region. Next, choose the Region that you want to list access points for.

1. In the navigation pane on the left side of the console, choose **Access points for directory buckets**.

1. (Optional) Search for access points by name. Only access points in your selected AWS Region will appear here.

1. Choose the name of the access point you want to manage.

1. Choose the **Permissions** tab.

1. In **Access point scope**, choose **Delete**.

1. In the **to confirm this deletion, type "confirm".** field, enter **confirm**.

1. Choose **Delete**.

#### Using the AWS CLI

The following `delete-access-point-scope` example command shows how you can use the AWS CLI to delete the scope of your access point.

The following command deletes the scope of the access point {{{{my-access-point}}}}--{{zoneID}}--xa-s3 for AWS account {{111122223333}}.

Adapted (not in the official docs): the access point name is written `{{{{my-access-point}}}}--{{zoneID}}--xa-s3` here (the source has `{{{{my-access-point}}}}--{{region}}-{{zoneID}}--xa-s3`), the name format used by the other examples on this page.

```bash,sh,zsh
aws s3control delete-access-point-scope --name {{{{my-access-point}}}}--{{zoneID}}--xa-s3 --account-id {{111122223333}}
```

For more information and examples, see [delete-access-point-scope](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3control/delete-access-point-scope.html) in the AWS CLI Command Reference.

#### Using the REST API

The following request deletes the scope of the access point {{{{my-access-point}}}}--{{zoneID}}--xa-s3 for AWS account {{111122223333}}.

```http
DELETE /v20180820/accesspoint/{{{{my-access-point}}}}--{{zoneID}}--xa-s3/scope HTTP/1.1 
Host: s3express-control.{{region}}.amazonaws.com 
x-amz-account-id: {{111122223333}}
```

#### Using the AWS SDKs

You can use the AWS SDKs to delete the scope of your access point. For more information, see [list of supported SDKs](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessPointScope.html#API_control_DeleteAccessPointScope_SeeAlso) in the Amazon Simple Storage Service API Reference.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-manage-scope.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-manage-scope.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the source writes the access point name in the `delete-access-point-scope` example as `{{{{my-access-point}}}}--{{region}}-{{zoneID}}--xa-s3`; the Managing access to shared datasets in directory buckets with access points page (https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets.html, retrieved 2026-12-02) states that an access point name consists of a base name, the Zone ID, "and then `--xa-s3`", so the Region is not part of the name and the example uses `{{{{my-access-point}}}}--{{zoneID}}--xa-s3`.
- Corrected from the official docs: the source says "{{region}}-{{zoneID}}"; the Managing access to shared datasets in directory buckets with access points page (https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets.html, retrieved 2026-12-02) states that an access point name consists of a base name, the Zone ID, "and then `--xa-s3`", so the Region is not part of the name; written as "{{zoneID}}".
- The `delete-access-point-scope` command and the `DELETE` scope request delete all prefixes and permissions of the access point scope; keep the access point name and account ID targets when adapting them.
- Adapted (not in the official docs): the source's example results do not parse as written: the JSON example of `get-access-point-scope` lists `"Prefix"` entries as key-value pairs inside an array without a comma after the `Permissions` array, and the XML examples close the `Scope` element with `<Scope>`; the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30; `references/api/s3-control/shapes-2.md`) defines `Scope` `Prefixes` as `list<string>`, so `Prefixes` is a string array, and the XML examples use `</Scope>`.
- Corrected from the official docs: the source says "AbortMultipartUploads"; the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30; `references/api/s3-control/shapes-2.md`) lists `AbortMultipartUpload` in the `ScopePermission` enum, and the Configuring IAM policies for using access points for directory buckets page (https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-policies.html, retrieved 2026-12-02) lists `AbortMultipartUpload` for the `s3express:Permissions` condition key.

## Related

- [working-with-directory-buckets](./README.md)
- [Managing access to shared datasets in directory buckets with access points](./access-points-directory-buckets.md)
- [Creating access points for directory buckets](./creating-access-points-directory-buckets.md)
- [List your access points for directory buckets](./access-points-directory-buckets-list.md)
- [View details for your access points for directory buckets](./access-points-directory-buckets-details.md)
- [Viewing, editing or deleting access point policies](./access-points-directory-buckets-policy.md)
- [Delete your access point for directory buckets](./access-points-directory-buckets-delete.md)
