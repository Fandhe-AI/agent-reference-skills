---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-server-access-logging.html
---

# Enabling Amazon S3 server access logging

## Signature / Usage

Server access logging provides detailed records for the requests that are made to an Amazon S3 bucket. Server access logs are useful for many applications. For example, access log information can be useful in security and access audits. This information can also help you learn about your customer base and understand your Amazon S3 bill.

> [!NOTE]
> This page covers delivering server access logs to an Amazon S3 general purpose bucket. You can also deliver logs to Amazon CloudWatch Logs for structured querying, cross-account aggregation, and optional mirroring to S3 Tables. For more information, see [Delivering server access logs to CloudWatch Logs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/sal-cw-enabling.html).

By default, Amazon S3 doesn't collect server access logs. When you enable logging, Amazon S3 delivers access logs for a source bucket to a destination bucket (also known as a *target bucket*) that you choose. The destination bucket must be in the same AWS Region and AWS account as the source bucket. 

An access log record contains details about the requests that are made to a bucket. This information can include the request type, the resources that are specified in the request, and the time and date that the request was processed. For more information about logging basics, see [Logging requests with server access logging](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerLogs.html). 

> [!IMPORTANT]
> There is no extra charge for enabling server access logging on an Amazon S3 bucket. However, any log files that the system delivers to you will accrue the usual charges for storage. (You can delete the log files at any time.) We do not assess data-transfer charges for log file delivery, but we do charge the normal data-transfer rate for accessing the log files.
> Your destination bucket should not have server access logging enabled. You can have logs delivered to any bucket that you own that is in the same Region as the source bucket, including the source bucket itself. However, delivering logs to the source bucket will cause an infinite loop of logs and is not recommended. For simpler log management, we recommend that you save access logs in a different bucket.
> S3 buckets that have S3 Object Lock enabled can't be used as destination buckets for server access logs. Your destination bucket must not have a default retention period configuration.
> The destination bucket must not have Requester Pays enabled.

You can enable or disable server access logging by using the Amazon S3 console, Amazon S3 API, the AWS Command Line Interface (AWS CLI), or AWS SDKs. 

### Permissions for log delivery

Amazon S3 uses a special log delivery account to write server access logs. These writes are subject to the usual access control restrictions. For access log delivery, you must grant the logging service principal (`logging.s3.amazonaws.com`) access to your destination bucket.

To grant permissions to Amazon S3 for log delivery, you can use either a bucket policy or bucket access control lists (ACLs), depending on your destination bucket's S3 Object Ownership settings. However, we recommend that you use a bucket policy instead of ACLs. 

> [!NOTE]
> Granting `s3:PutObject` to the logging service principal is not sufficient if the destination bucket uses SSE-KMS default encryption. The destination bucket must use Amazon S3 managed keys (SSE-S3). If the destination bucket uses SSE-KMS, Amazon S3 might deliver log objects that are encrypted with a key that you can't access.

**Bucket owner enforced setting for S3 Object Ownership**  
If the destination bucket uses the Bucket owner enforced setting for Object Ownership, ACLs are disabled and no longer affect permissions. In this case, you must update the bucket policy for the destination bucket to grant access to the logging service principal. You can't update your bucket ACL to grant access to the S3 log delivery group. You also can't include destination grants (also known as *target grants*) in your [PutBucketLogging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketLogging.html) configuration. 

For information about migrating existing bucket ACLs for access log delivery to a bucket policy, see [Grant access to the S3 log delivery group for server access logging](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-ownership-migrating-acls-prerequisites.html#object-ownership-server-access-logs). For more information about Object Ownership, see [Controlling ownership of objects and disabling ACLs for your bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html). When you create new buckets, ACLs are disabled by default.

**Granting access by using a bucket policy**  
To grant access by using the bucket policy on the destination bucket, update the bucket policy to grant the `s3:PutObject` permission to the logging service principal. If you use the Amazon S3 console to enable server access logging, the console automatically updates the bucket policy on the destination bucket to grant this permission to the logging service principal. If you enable server access logging programmatically, you must manually update the bucket policy for the destination bucket to grant access to the logging service principal. 

For an example bucket policy that grants access to the logging service principal, see [Grant permissions to the logging service principal by using a bucket policy](https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-server-access-logging.html#grant-log-delivery-permissions-bucket-policy).

**Granting access by using bucket ACLs**  
You can alternately use bucket ACLs to grant access for access log delivery. You add a grant entry to the bucket ACL that grants `WRITE` and `READ_ACP` permissions to the S3 log delivery group. However, granting access to the S3 log delivery group by using bucket ACLs is not recommended. For more information, see [Controlling ownership of objects and disabling ACLs for your bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html). For information about migrating existing bucket ACLs for access log delivery to a bucket policy, see [Grant access to the S3 log delivery group for server access logging](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-ownership-migrating-acls-prerequisites.html#object-ownership-server-access-logs). For an example ACL that grants access to the logging service principal, see [Grant permissions to the log delivery group by using a bucket ACL](https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-server-access-logging.html#grant-log-delivery-permissions-acl).

#### Grant permissions to the logging service principal by using a bucket policy

This example bucket policy grants the `s3:PutObject` permission to the logging service principal (`logging.s3.amazonaws.com`). To use this bucket policy, replace the `{{user input placeholders}}` with your own information. In the following policy, `{{amzn-s3-demo-destination-bucket}}` is the destination bucket where server access logs will be delivered, and `{{amzn-s3-demo-source-bucket}}` is the source bucket. `{{EXAMPLE-LOGGING-PREFIX}}` is the optional destination prefix (also known as a *target prefix*) that you want to use for your log objects. `{{SOURCE-ACCOUNT-ID}}` is the AWS account that owns the source bucket. 

> [!NOTE]
> If there are `Deny` statements in your bucket policy, make sure that they don't prevent Amazon S3 from delivering access logs.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "S3ServerAccessLogsPolicy",
            "Effect": "Allow",
            "Principal": {
                "Service": "logging.s3.amazonaws.com"
            },
            "Action": [
                "s3:PutObject"
            ],
            "Resource": "arn:aws:s3:::amzn-s3-demo-destination-bucket/{{EXAMPLE-LOGGING-PREFIX}}*",
            "Condition": {
                "ArnLike": {
                    "aws:SourceArn": "arn:aws:s3:::amzn-s3-demo-source-bucket"
                },
                "StringEquals": {
                    "aws:SourceAccount": "{{SOURCE-ACCOUNT-ID}}"
                }
            }
        }
    ]
}
```

#### Grant permissions to the log delivery group by using a bucket ACL

> [!NOTE]
> As a security best practice, Amazon S3 disables access control lists (ACLs) by default in all new buckets. For more information about ACL permissions in the Amazon S3 console, see [Configuring ACLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/managing-acls.html).

Although we do not recommend this approach, you can grant permissions to the log delivery group by using a bucket ACL. However, if the destination bucket uses the Bucket owner enforced setting for Object Ownership, you can't set bucket or object ACLs. You also can't include destination grants (also known as *target grants*) in your [PutBucketLogging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketLogging.html) configuration. Instead, you must use a bucket policy to grant access to the logging service principal (`logging.s3.amazonaws.com`). For more information, see [Permissions for log delivery](https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-server-access-logging.html#grant-log-delivery-permissions-general).

In the bucket ACL, the log delivery group is represented by the following URL:

```http
http://acs.amazonaws.com/groups/s3/LogDelivery
```

To grant `WRITE` and `READ_ACP` (ACL read) permissions, add the following grants to the destination bucket ACL:

```xml
<Grant>
    <Grantee xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"  xsi:type="Group">
        <URI>http://acs.amazonaws.com/groups/s3/LogDelivery</URI> 
    </Grantee>
    <Permission>WRITE</Permission>
</Grant>
<Grant>
    <Grantee xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"  xsi:type="Group">
        <URI>http://acs.amazonaws.com/groups/s3/LogDelivery</URI> 
    </Grantee>
    <Permission>READ_ACP</Permission>
</Grant>
```

For examples of adding ACL grants programmatically, see [Configuring ACLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/managing-acls.html).

> [!IMPORTANT]
> When you enable Amazon S3 server access logging by using AWS CloudFormation on a bucket and you're using ACLs to grant access to the S3 log delivery group, you must also add "`AccessControl": "LogDeliveryWrite"` to your CloudFormation template. Doing so is important because you can grant those permissions only by creating an ACL for the bucket, but you can't create custom ACLs for buckets in CloudFormation. You can use only canned ACLs with CloudFormation.

### To enable server access logging

To enable server access logging by using the Amazon S3 console, Amazon S3 REST API, AWS SDKs, and AWS CLI, use the following procedures.

#### Using the S3 console

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **General purpose buckets**.

1. In the buckets list, choose the name of the bucket that you want to enable server access logging for.

1. Choose **Properties**.

1. In the **Server access logging** section, choose **Edit**.

1. Under **Server access logging**, choose **Enable**. 

1. Under **Destination bucket**, specify a bucket and an optional prefix. If you specify a prefix, we recommend including a forward slash (`/`) after the prefix to make it easier to find your logs. 

> [!NOTE]
> Specifying a prefix with a slash (`/`) makes it simpler for you to locate the log objects. For example, if you specify the prefix value `logs/`, each log object that Amazon S3 creates begins with the `logs/` prefix in its key, as follows:

   ```
   logs/2013-11-01-21-32-16-E568B2907131C0C0
   ```
If you specify the prefix value `logs`, the log object appears as follows:  

   ```
   logs2013-11-01-21-32-16-E568B2907131C0C0
   ```

1. Under **Log object key format**, do one of the following:
   - To choose non-date-based partitioning, choose **[DestinationPrefix]\[YYYY]-[MM]-[DD]-[hh]-[mm]-[ss]-[UniqueString]**.
   - To choose date-based partitioning, choose **[DestinationPrefix]\[SourceAccountId]/[SourceRegion]/[SourceBucket]/[YYYY]/[MM]/[DD]/[YYYY]-[MM]-[DD]-[hh]-[mm]-[ss]-[UniqueString]**, then choose **S3 event time** or **Log file delivery time**.

1. Choose **Save changes**.

   When you enable server access logging on a bucket, the console both enables logging on the source bucket and updates the bucket policy for the destination bucket to grant the `s3:PutObject` permission to the logging service principal (`logging.s3.amazonaws.com`). For more information about this bucket policy, see [Grant permissions to the logging service principal by using a bucket policy](https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-server-access-logging.html#grant-log-delivery-permissions-bucket-policy).

   You can view the logs in the destination bucket. After you enable server access logging, it might take a few hours before the logs are delivered to the target bucket.

For more information, see [Viewing the properties for an S3 general purpose bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/view-bucket-properties.html).

#### Using the REST API

To enable logging, you submit a [PutBucketLogging](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTBucketPUTlogging.html) request to add the logging configuration on the source bucket. The request specifies the destination bucket (also known as a *target bucket*) and, optionally, the prefix to be used with all log object keys. 

The following example identifies `{{amzn-s3-demo-destination-bucket}}` as the destination bucket and {{`logs/`}} as the prefix. 

```xml
<BucketLoggingStatus xmlns="http://doc.s3.amazonaws.com/2006-03-01">
  <LoggingEnabled>
    <TargetBucket>{{amzn-s3-demo-destination-bucket}}</TargetBucket>
    <TargetPrefix>{{logs/}}</TargetPrefix>
  </LoggingEnabled>
</BucketLoggingStatus>
```

The following example identifies `{{amzn-s3-demo-destination-bucket}}` as the destination bucket, {{`logs/`}} as the prefix, and `EventTime` as the log object key format. 

```xml
<BucketLoggingStatus xmlns="http://doc.s3.amazonaws.com/2006-03-01">
  <LoggingEnabled>
    <TargetBucket>{{amzn-s3-demo-destination-bucket}}</TargetBucket>
    <TargetPrefix>{{logs/}}</TargetPrefix>
    <TargetObjectKeyFormat>
      <PartitionedPrefix>
         <PartitionDateSource>EventTime</PartitionDateSource>
      </PartitionedPrefix>
  </TargetObjectKeyFormat>
  </LoggingEnabled>
</BucketLoggingStatus>
```

The log objects are written and owned by the S3 log delivery account, and the bucket owner is granted full permissions on the log objects. You can optionally use destination grants (also known as *target grants*) to grant permissions to other users so that they can access the logs. For more information, see [PutBucketLogging](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTBucketPUTlogging.html). 

> [!NOTE]
> If the destination bucket uses the Bucket owner enforced setting for Object Ownership, you can't use destination grants to grant permissions to other users. To grant permissions to others, you can update the bucket policy on the destination bucket. For more information, see [Permissions for log delivery](https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-server-access-logging.html#grant-log-delivery-permissions-general).

To retrieve the logging configuration on a bucket, use the [GetBucketLogging](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTBucketGETlogging.html) API operation. 

To delete the logging configuration, you send a `PutBucketLogging` request with an empty `BucketLoggingStatus`: 

```xml
<BucketLoggingStatus xmlns="http://doc.s3.amazonaws.com/2006-03-01">
</BucketLoggingStatus>
```

To enable logging on a bucket, you can use either the Amazon S3 API or the AWS SDK wrapper libraries.

#### Using the AWS CLI

We recommend that you create a dedicated logging bucket in each AWS Region that you have S3 buckets in. Then have your Amazon S3 access logs delivered to that S3 bucket. For more information and examples, see [put-bucket-logging](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/put-bucket-logging.html) in the *AWS CLI Reference*.

If the destination (target) bucket uses the Bucket owner enforced setting for Object Ownership, you can't set bucket or object ACLs. You also can't include destination (target) grants in your [PutBucketLogging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketLogging.html) configuration. You must use a bucket policy to grant access to the logging service principal (`logging.s3.amazonaws.com`). For more information, see [Permissions for log delivery](https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-server-access-logging.html#grant-log-delivery-permissions-general).

**Example — Enable access logs with five buckets across two Regions**  
In this example, you have the following five buckets:   
- `{{amzn-s3-demo-source-bucket}}-us-east-1`
- `{{amzn-s3-demo-source-bucket1}}-us-east-1`
- `{{amzn-s3-demo-source-bucket2}}-us-east-1`
- `{{amzn-s3-demo-bucket1}}-us-west-2`
- `{{amzn-s3-demo-bucket2}}-us-west-2`

> [!NOTE]
> The final step of the following procedure provides example bash scripts that you can use to create your logging buckets and enable server access logging on these buckets. To use those scripts, you must create the `policy.json` and `logging.json` files, as described in the following procedure.

1. Create two logging destination buckets in the US West (Oregon) and US East (N. Virginia) Regions and give them the following names:
   - `{{amzn-s3-demo-destination-bucket}}-logs-us-east-1`
   - `{{amzn-s3-demo-destination-bucket1}}-logs-us-west-2`

1. Later in these steps, you will enable server access logging as follows:
   - `{{amzn-s3-demo-source-bucket}}-us-east-1` logs to the S3 bucket `{{amzn-s3-demo-destination-bucket}}-logs-us-east-1` with the prefix `{{amzn-s3-demo-source-bucket}}-us-east-1`
   - `{{amzn-s3-demo-source-bucket1}}-us-east-1` logs to the S3 bucket `{{amzn-s3-demo-destination-bucket}}-logs-us-east-1` with the prefix `{{amzn-s3-demo-source-bucket1}}-us-east-1`
   - `{{amzn-s3-demo-source-bucket2}}-us-east-1` logs to the S3 bucket `{{amzn-s3-demo-destination-bucket}}-logs-us-east-1` with the prefix `{{amzn-s3-demo-source-bucket2}}-us-east-1`
   - `{{amzn-s3-demo-bucket1}}-us-west-2` logs to the S3 bucket `{{amzn-s3-demo-destination-bucket1}}-logs-us-west-2` with the prefix `{{amzn-s3-demo-bucket1}}-us-west-2`
   - `{{amzn-s3-demo-bucket2}}-us-west-2` logs to the S3 bucket `{{amzn-s3-demo-destination-bucket1}}-logs-us-west-2` with the prefix `{{amzn-s3-demo-bucket2}}-us-west-2`

1. For each destination logging bucket, grant permissions for server access log delivery by using a bucket ACL *or* a bucket policy:
   - **Update the bucket policy** (Recommended) – To grant permissions to the logging service principal, use the following `put-bucket-policy` command. Replace `{{amzn-s3-demo-destination-bucket}}-logs` with the name of your destination bucket.

     ```bash
     aws s3api put-bucket-policy --bucket {{amzn-s3-demo-destination-bucket}}-logs --policy file://policy.json
     ```

     `Policy.json` is a JSON document in the current folder that contains the following bucket policy. To use this bucket policy, replace the `{{user input placeholders}}` with your own information. In the following policy, {{`{{amzn-s3-demo-destination-bucket}}-logs`}} is the destination bucket where server access logs will be delivered, and `{{amzn-s3-demo-source-bucket}}` is the source bucket. `{{SOURCE-ACCOUNT-ID}}` is the AWS account that owns the source bucket.

     Adapted (not in the official docs): `aws:SourceArn` lists every source bucket that logs to this destination bucket (the three `-us-east-1` source buckets here), so each source can deliver logs. For the `-us-west-2` destination bucket, create a separate `policy.json` that lists its own two source buckets (`{{amzn-s3-demo-bucket1}}-us-west-2` and `{{amzn-s3-demo-bucket2}}-us-west-2`) and apply it to that bucket.

     ```json
     {
         "Version":"2012-10-17",
         "Statement": [
             {
                 "Sid": "S3ServerAccessLogsPolicy",
                 "Effect": "Allow",
                 "Principal": {
                     "Service": "logging.s3.amazonaws.com"
                 },
                 "Action": [
                     "s3:PutObject"
                 ],
                 "Resource": "arn:aws:s3:::amzn-s3-demo-destination-bucket{{-logs}}/*",
                 "Condition": {
                     "ArnLike": {
                         "aws:SourceArn": [
                             "arn:aws:s3:::{{amzn-s3-demo-source-bucket}}-us-east-1",
                             "arn:aws:s3:::{{amzn-s3-demo-source-bucket1}}-us-east-1",
                             "arn:aws:s3:::{{amzn-s3-demo-source-bucket2}}-us-east-1"
                         ]
                     },
                     "StringEquals": {
                         "aws:SourceAccount": "{{SOURCE-ACCOUNT-ID}}"
                     }
                 }
             }
         ]
     }
     ```

   - **Update the bucket ACL** – To grant permissions to the S3 log delivery group, use the following `put-bucket-acl` command. Replace {{`{{amzn-s3-demo-destination-bucket}}-logs`}} with the name of your destination (target) bucket.

     ```bash
     aws s3api put-bucket-acl --bucket {{{{amzn-s3-demo-destination-bucket}}-logs}}  --grant-write URI=http://acs.amazonaws.com/groups/s3/LogDelivery --grant-read-acp URI=http://acs.amazonaws.com/groups/s3/LogDelivery 
     ```

1. Then, create a `logging.json` file that contains your logging configuration (based on one of the three examples that follow). After you create the `logging.json` file, you can apply the logging configuration by using the following `put-bucket-logging` command. Replace {{`{{amzn-s3-demo-source-bucket}}`}} with the name of the source bucket that you want to log. The destination (target) bucket is set by `TargetBucket` in `logging.json`.

   Adapted (not in the official docs): `--bucket` names the source bucket (the bucket whose requests are logged), not the destination bucket, so that the source and `TargetBucket` are not the same bucket.

   ```bash
   aws s3api put-bucket-logging --bucket {{amzn-s3-demo-source-bucket}} --bucket-logging-status file://logging.json 
   ```

> [!NOTE]
> Instead of using this `put-bucket-logging` command to apply the logging configuration on each source bucket, you can use one of the bash scripts provided in the next step. To use those scripts, you must create the `policy.json` and `logging.json` files, as described in this procedure.

   The `logging.json` file is a JSON document in the current folder that contains your logging configuration. If a destination bucket uses the Bucket owner enforced setting for Object Ownership, your logging configuration can't contain destination (target) grants. For more information, see [Permissions for log delivery](https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-server-access-logging.html#grant-log-delivery-permissions-general).  
**Example – `logging.json` without destination (target) grants**  

   The following example `logging.json` file doesn't contain destination (target) grants. Therefore, you can apply this configuration to a destination (target) bucket that uses the Bucket owner enforced setting for Object Ownership.

   ```json
     {
         "LoggingEnabled": {
             "TargetBucket": "{{amzn-s3-demo-destination-bucket}}{{-logs}}",
             "TargetPrefix": "{{amzn-s3-demo-destination-bucket}}/"
          }
      }
   ```  
**Example – `logging.json` with destination (target) grants**  

   The following example `logging.json` file contains destination (target) grants.

   If the destination bucket uses the Bucket owner enforced setting for Object Ownership, you can't include destination (target) grants in your [PutBucketLogging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketLogging.html) configuration. For more information, see [Permissions for log delivery](https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-server-access-logging.html#grant-log-delivery-permissions-general).

   ```json
     {
         "LoggingEnabled": {
             "TargetBucket": "{{amzn-s3-demo-destination-bucket}}{{-logs}}",
             "TargetPrefix": "{{amzn-s3-demo-destination-bucket}}/",
             "TargetGrants": [
                  {
                     "Grantee": {
                         "Type": "CanonicalUser",
                         "ID": "{{79a59df900b949e55d96a1e698fbacedfd6e09d98eacf8f8d5218e7cd47ef2be}}"
                      },
                     "Permission": "FULL_CONTROL"
                  }
              ]
          }
      }
   ```

**Grantee values**  
You can specify the person (grantee) to whom you're assigning access rights (by using request elements) in the following ways:
- By the person's ID:

     ```json
     {
       "Grantee": {
         "Type": "CanonicalUser",
         "ID": "{{ID}}"
       }
     }
     ```
- By URI:

     ```json
     {
       "Grantee": {
         "Type": "Group",
         "URI": "{{http://acs.amazonaws.com/groups/global/AuthenticatedUsers}}"
       }
     }
     ```  
**Example – `logging.json` with the log object key format set to S3 event time**  

   The following `logging.json` file changes the log object key format to S3 event time. 

   ```json
     { 
       "LoggingEnabled": {
           "TargetBucket": "{{amzn-s3-demo-destination-bucket}}{{-logs}}",
           "TargetPrefix": "{{amzn-s3-demo-destination-bucket}}/",
           "TargetObjectKeyFormat": { 
               "PartitionedPrefix": { 
                   "PartitionDateSource": "EventTime" 
               }
            }
       }
   }
   ```

1. Use one of the following bash scripts to add access logging for all the buckets in your account. Replace {{`{{amzn-s3-demo-destination-bucket}}-logs`}} with the name of your destination (target) bucket, and replace `{{us-west-2}}` with the name of the Region that your buckets are located in.

> [!NOTE]
> This script works only if all of your buckets are in the same Region. If you have buckets in multiple Regions, you must adjust the script.

Adapted (not in the official docs): the variables are quoted as `"${var}"`, the loop reads bucket names line by line, `logging.json` is written to a dedicated `mktemp` file that is the only file removed, and `set -euo pipefail` stops the script on the first error instead of printing "Complete". For the policy variant, `policy.json` must allow every source bucket that the script configures.

**Example – Grant access with bucket policies and add logging for the buckets in your account**

   For this script, set `aws:SourceArn` in `policy.json` to cover every bucket that the script configures (for example `arn:aws:s3:::*` together with the `aws:SourceAccount` condition shown earlier), not a single source bucket.

   ```bash
   set -euo pipefail

   loggingBucket='{{amzn-s3-demo-destination-bucket}}{{-logs}}'
   region='{{us-west-2}}'

   tmpfile="$(mktemp)"
   trap 'rm -f "${tmpfile}"' EXIT

   # Create the logging bucket.
   aws s3 mb "s3://${loggingBucket}" --region "${region}"

   aws s3api put-bucket-policy --bucket "${loggingBucket}" --policy file://policy.json

   # Put a bucket logging configuration on each bucket in this account.
   aws s3 ls | awk '{print $3}' | while IFS= read -r bucket; do
       # This if statement excludes the logging bucket.
       if [ "${bucket}" = "${loggingBucket}" ]; then
           continue
       fi
       printf '{
     "LoggingEnabled": {
       "TargetBucket": "%s",
       "TargetPrefix": "%s/"
     }
   }' "${loggingBucket}" "${bucket}" > "${tmpfile}"
       aws s3api put-bucket-logging --bucket "${bucket}" --bucket-logging-status "file://${tmpfile}"
       echo "${bucket} done"
   done

   echo "Complete"
   ```

**Example – Grant access with bucket ACLs and add logging for the buckets in your account**

   Adapted (not in the official docs): a bucket created by `aws s3 mb` has ACLs disabled (Bucket owner enforced), so `put-bucket-acl` would fail. This script first sets `BucketOwnerPreferred` object ownership on the logging bucket; with `set -e` it stops if any step fails.

   ```bash
   set -euo pipefail

   loggingBucket='{{amzn-s3-demo-destination-bucket}}{{-logs}}'
   region='{{us-west-2}}'

   tmpfile="$(mktemp)"
   trap 'rm -f "${tmpfile}"' EXIT

   # Create the logging bucket.
   aws s3 mb "s3://${loggingBucket}" --region "${region}"

   # ACLs are disabled on new buckets; enable them before calling put-bucket-acl.
   aws s3api put-bucket-ownership-controls --bucket "${loggingBucket}" \
       --ownership-controls 'Rules=[{ObjectOwnership=BucketOwnerPreferred}]'

   aws s3api put-bucket-acl --bucket "${loggingBucket}" --grant-write URI=http://acs.amazonaws.com/groups/s3/LogDelivery --grant-read-acp URI=http://acs.amazonaws.com/groups/s3/LogDelivery

   # Put a bucket logging configuration on each bucket in this account.
   aws s3 ls | awk '{print $3}' | while IFS= read -r bucket; do
       # This if statement excludes the logging bucket.
       if [ "${bucket}" = "${loggingBucket}" ]; then
           continue
       fi
       printf '{
     "LoggingEnabled": {
       "TargetBucket": "%s",
       "TargetPrefix": "%s/"
     }
   }' "${loggingBucket}" "${bucket}" > "${tmpfile}"
       aws s3api put-bucket-logging --bucket "${bucket}" --bucket-logging-status "file://${tmpfile}"
       echo "${bucket} done"
   done

   echo "Complete"
   ```

### Verifying your server access logs setup

After you enable server access logging, complete the following steps: 
- Access the destination bucket and verify that the log files are being delivered. After the access logs are set up, Amazon S3 immediately starts capturing requests and logging them. However, it might take a few hours before the logs are delivered to the destination bucket. For more information, see [Bucket logging status changes take effect over time](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerLogs.html#BucketLoggingStatusChanges) and [Best-effort server log delivery](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerLogs.html#LogDeliveryBestEffort).

  You can also automatically verify log delivery by using Amazon S3 request metrics and setting up Amazon CloudWatch alarms for these metrics. For more information, see [Monitoring metrics with Amazon CloudWatch](https://docs.aws.amazon.com/AmazonS3/latest/userguide/cloudwatch-monitoring.html).
- Verify that you are able to open and read the contents of the log files.

For server access logging troubleshooting information, see [Troubleshoot server access logging](https://docs.aws.amazon.com/AmazonS3/latest/userguide/troubleshooting-server-access-logging.html).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-server-access-logging.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-server-access-logging.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: .NET, Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Caution: the grantee example that uses the URI `http://acs.amazonaws.com/groups/global/AuthenticatedUsers` refers to the group of all authenticated AWS users and is intentionally broad; grant access only to the specific grantee that needs it (a canonical user ID, as in the other grantee example, is narrower).
- Caution: the ACL examples (the `LogDelivery` group grants and `aws s3api put-bucket-acl --grant-write ... --grant-read-acp ...`) are the older approach that the source says is not recommended; the source recommends a bucket policy that grants `s3:PutObject` to the logging service principal `logging.s3.amazonaws.com`.
- Caution: the two bash scripts at the end of the page apply a logging configuration to every bucket in the account (replacing any existing logging configuration on those buckets), create the logging bucket with `aws s3 mb`, (the quoting, the `mktemp` file, the policy scope and the ownership-controls step were adapted; see the Adapted lines). Review them and run them only against buckets that you intend to change.
- Adapted from the official docs: in the manual `policy.json` the `aws:SourceArn` condition is an array of all source bucket ARNs that log to the destination bucket (the source has a single source bucket ARN), because five source buckets log to two destination buckets; one policy per destination bucket.
- The two bash scripts are tagged `bash` here (the source tags them `json`). Adapted from the official docs: the scripts' quoting, temporary file, policy scope and ACL ownership step differ from the source; the source's `put-bucket-logging --bucket` value named the destination bucket and is changed to the source bucket.
- Corrected from the official docs: the leading `1.` / `2.` line-number prefixes that the Markdown twin placed inside code fences are removed (also in `cloudwatch-monitoring-accessing`, `metrics-dimensions`, `serverlogs`), and CLI fences tagged `xml` are tagged `bash`.
- Corrected from the official docs: the source says "Prefix][YYYY"; the second bracket group is escaped as `\[YYYY]` so that Markdown does not read the placeholder pair as a reference link (markdownlint MD052). The text shown is the same.
- Corrected from the official docs: the source says "Prefix][SourceAccountId"; the second bracket group is escaped as `\[SourceAccountId]` so that Markdown does not read the placeholder pair as a reference link (markdownlint MD052). The text shown is the same.

## Related

- [README](./README.md)
- [sal-cw-querying-s3tables](./sal-cw-querying-s3tables.md)
- [sal-cw-troubleshooting](./sal-cw-troubleshooting.md)
- [logformat](./logformat.md)
- [using-s3-access-logs-to-identify-requests](./using-s3-access-logs-to-identify-requests.md)
