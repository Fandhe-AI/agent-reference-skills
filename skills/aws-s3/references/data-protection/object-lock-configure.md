---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock-configure.html
---

# Configuring S3 Object Lock

## Signature / Usage

With Amazon S3 Object Lock, you can store objects in Amazon S3 general purpose buckets by using a *write-once-read-many* (WORM) model. You can use S3 Object Lock to prevent an object from being deleted or overwritten for a fixed or variable amount of time, or indefinitely. For general information about Object Lock capabilities, see [Locking objects with Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html).

Before you lock any objects, you must enable S3 Versioning and Object Lock on a general purpose bucket. Afterward, you can set a fixed or variable retention period, a legal hold, or both. 

To work with Object Lock, you must have certain permissions. For a list of the permissions related to various Object Lock operations, see [Required permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html#object-lock-permissions).

> [!IMPORTANT]
> After you enable Object Lock on a bucket, you can't disable Object Lock or suspend versioning for that bucket.
> S3 buckets with Object Lock can't be used as destination buckets for server access logs. For more information, see [Logging requests with server access logging](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerLogs.html).

### Enable Object Lock when creating a new S3 general purpose bucket

You can enable Object Lock when creating a new S3 general purpose bucket by using the Amazon S3 console, AWS Command Line Interface (AWS CLI), AWS SDKs, or Amazon S3 REST API.

#### Using the S3 console

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **General purpose buckets**.

1. Choose **Create bucket**.

   The **Create bucket** page opens.

1. For **Bucket name**, enter a name for your bucket.

   > [!NOTE]
   > After you create a bucket, you can't change its name. For more information about naming buckets, see [General purpose bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html).

1. For **Region**, choose the AWS Region where you want the bucket to reside. 

1. Under **Object Ownership**, choose to disable or enable access control lists (ACLs) and control ownership of objects uploaded in your bucket.

1. Under **Block Public Access settings for this bucket**, choose the Block Public Access settings that you want to apply to the bucket. 

1. Under **Bucket Versioning**, choose **Enabled**.

   Object Lock works only with versioned buckets.

1. (Optional) Under **Tags**, you can choose to add tags to your bucket. Tags are key-value pairs that are used to categorize storage and allocate costs.

1. Under **Advanced settings**, find **Object Lock** and choose **Enable**.

   You must acknowledge that enabling Object Lock will permanently allow objects in this bucket to be locked.

1. Choose **Create bucket**.

#### Using the AWS CLI

The following `create-bucket` example creates a new S3 bucket named `{{amzn-s3-demo-bucket1}}` with Object Lock enabled:

```bash
aws s3api create-bucket --bucket {{{{amzn-s3-demo-bucket1}}}} --object-lock-enabled-for-bucket
```

For more information and examples, see [create-bucket](https://docs.aws.amazon.com/cli/latest/reference/s3api/create-bucket.html) in the *AWS CLI Command Reference*.

> [!NOTE]
> You can run AWS CLI commands from the console by using AWS CloudShell. AWS CloudShell is a browser-based, pre-authenticated shell that you can launch directly from the AWS Management Console. For more information, see [What is CloudShell?](https://docs.aws.amazon.com/cloudshell/latest/userguide/welcome.html) in the *AWS CloudShell User Guide*.

#### Using the REST API

You can use the REST API to create a new S3 bucket with Object Lock enabled. For more information, see [CreateBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html) in the *Amazon Simple Storage Service API Reference*.

#### Using the AWS SDKs

For examples of how to enable Object Lock when creating a new S3 bucket with the AWS SDKs, see [CreateBucket code examples](https://docs.aws.amazon.com/AmazonS3/latest/API/s3_example_s3_CreateBucket_section.html) in the *Amazon S3 API Reference*.

For examples of how to get the current Object Lock configuration with the AWS SDKs, see [GetObjectLockConfiguration code examples](https://docs.aws.amazon.com/AmazonS3/latest/API/s3_example_s3_GetObjectLockConfiguration_section.html) in the *Amazon S3 API Reference*.

For an interactive scenario demonstrating different Object Lock features using the AWS SDKs, see [Object Lock scenario code examples](https://docs.aws.amazon.com/AmazonS3/latest/API/s3_example_s3_Scenario_ObjectLock_section.html) in the *Amazon S3 API Reference*.

For general information about using different AWS SDKs, see [Developing with Amazon S3 using the AWS SDKs](https://docs.aws.amazon.com/AmazonS3/latest/API/sdk-general-information-section.html) in the *Amazon S3 API Reference*.

### Enable Object Lock on an existing S3 bucket

You can enable Object Lock for an existing S3 bucket by using the Amazon S3 console, the AWS CLI, AWS SDKs, or Amazon S3 REST API.

#### Using the S3 console

> [!NOTE]
> Object Lock works only with versioned buckets.

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Buckets**.

1. In the **Buckets** list, choose the name of the bucket that you want to enable Object Lock on.

1. Choose the **Properties** tab.

1. Under **Properties**, scroll down to the **Object Lock** section, and choose **Edit**.

1. Under **Object Lock**, choose **Enable**.

   You must acknowledge that enabling Object Lock will permanently allow objects in this bucket to be locked.

1. Choose **Save changes**.

#### Using the AWS CLI

The following `put-object-lock-configuration` example command sets a 50-day Object Lock retention period on a bucket named `{{amzn-s3-demo-bucket1}}`:

Adapted (not in the official docs): the extra `{{` `}}` around the JSON argument are removed so that the argument is valid JSON.

```bash
aws s3api put-object-lock-configuration --bucket {{{{amzn-s3-demo-bucket1}}}} --object-lock-configuration='{ "ObjectLockEnabled": "Enabled", "Rule": { "DefaultRetention": { "Mode": "COMPLIANCE", "Days": 50 }}}'
```

For more information and examples, see [put-object-lock-configuration](https://docs.aws.amazon.com/cli/latest/reference/s3api/put-object-lock-configuration.html) in the *AWS CLI Command Reference*.

> [!NOTE]
> You can run AWS CLI commands from the console by using AWS CloudShell. AWS CloudShell is a browser-based, pre-authenticated shell that you can launch directly from the AWS Management Console. For more information, see [What is CloudShell?](https://docs.aws.amazon.com/cloudshell/latest/userguide/welcome.html) in the *AWS CloudShell User Guide*.

#### Using the REST API

You can use the Amazon S3 REST API to enable Object Lock on an existing S3 bucket. For more information, see [PutObjectLockConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectLockConfiguration.html) in the *Amazon Simple Storage Service API Reference*.

#### Using the AWS SDKs

For examples of how to enable Object Lock for an existing S3 bucket with the AWS SDKs, see [PutObjectLockConfiguration code examples](https://docs.aws.amazon.com/AmazonS3/latest/API/s3_example_s3_PutObjectLockConfiguration_section.html) in the *Amazon S3 API Reference*.

For examples of how to get the current Object Lock configuration with the AWS SDKs, see [GetObjectLockConfiguration code examples](https://docs.aws.amazon.com/AmazonS3/latest/API/s3_example_s3_GetObjectLockConfiguration_section.html) in the *Amazon S3 API Reference*.

For an interactive scenario demonstrating different Object Lock features using the AWS SDKs, see [Object Lock scenario code examples](https://docs.aws.amazon.com/AmazonS3/latest/API/s3_example_s3_Scenario_ObjectLock_section.html) in the *Amazon S3 API Reference*.

For general information about using different AWS SDKs, see [Developing with Amazon S3 using the AWS SDKs](https://docs.aws.amazon.com/AmazonS3/latest/API/sdk-general-information-section.html) in the *Amazon S3 API Reference*.

### Set or modify a legal hold on an S3 object

You can set or remove a legal hold on an S3 object by using the Amazon S3 console, AWS CLI, AWS SDKs, or Amazon S3 REST API.

> [!IMPORTANT]
> If you want to set a legal hold on an object, the object's bucket must already have Object Lock enabled.
> When you `PUT` an object version that has an explicit individual retention mode and period in a bucket, the object version's individual Object Lock settings override any bucket property retention settings.

For more information, see [Legal holds](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html#object-lock-legal-holds).

#### Using the S3 console

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Buckets**.

1. In the **Buckets** list, choose the name of the bucket that contains the object that you want to set or modify a legal hold on.

1. In the **Objects** list, select the object that you want to set or modify a legal hold on.

1. On the **Object properties** page, find the **Object Lock legal hold** section, and choose **Edit**.

1. Choose **Enable** to set a legal hold or **Disable** to remove a legal hold.

1. Choose **Save changes**.

#### Using the AWS CLI

The following `put-object-legal-hold` example sets a legal hold on the object {{`my-image.fs`}} in the bucket named `{{amzn-s3-demo-bucket1}}`:

```bash
aws s3api put-object-legal-hold --bucket {{{{amzn-s3-demo-bucket1}}}} --key {{my-image.fs}} --legal-hold="Status=ON"
```

The following `put-object-legal-hold` example removes a legal hold on the object {{`my-image.fs`}} in the bucket named `{{amzn-s3-demo-bucket1}}`:

```bash
aws s3api put-object-legal-hold --bucket {{{{amzn-s3-demo-bucket1}}}} --key {{my-image.fs}} --legal-hold="Status=OFF"
```

For more information and examples, see [put-object-legal-hold](https://docs.aws.amazon.com/cli/latest/reference/s3api/put-object-legal-hold.html) in the *AWS CLI Command Reference*.

> [!NOTE]
> You can run AWS CLI commands from the console by using AWS CloudShell. AWS CloudShell is a browser-based, pre-authenticated shell that you can launch directly from the AWS Management Console. For more information, see [What is CloudShell?](https://docs.aws.amazon.com/cloudshell/latest/userguide/welcome.html) in the *AWS CloudShell User Guide*.

#### Using the REST API

You can use the REST API to set or modify a legal hold on an object. For more information, see [PutObjectLegalHold](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectLegalHold.html) in the *Amazon Simple Storage Service API Reference*.

#### Using the AWS SDKs

For examples of how to set a legal hold on an object with the AWS SDKs, see [PutObjectLegalHold code examples](https://docs.aws.amazon.com/AmazonS3/latest/API/s3_example_s3_PutObjectLegalHold_section.html) in the *Amazon S3 API Reference*.

For examples of how to get the current legal hold status with the AWS SDKs, see [GetObjectLegalHold code examples](https://docs.aws.amazon.com/AmazonS3/latest/API/s3_example_s3_GetObjectLegalHold_section.html) in the *Amazon S3 API Reference*.

For an interactive scenario demonstrating different Object Lock features using the AWS SDKs, see [Object Lock scenario code examples](https://docs.aws.amazon.com/AmazonS3/latest/API/s3_example_s3_Scenario_ObjectLock_section.html) in the *Amazon S3 API Reference*.

For general information about using different AWS SDKs, see [Developing with Amazon S3 using the AWS SDKs](https://docs.aws.amazon.com/AmazonS3/latest/API/sdk-general-information-section.html) in the *Amazon S3 API Reference*.

### Set or modify a fixed retention period on an S3 object

You can set or modify a retention period on an S3 object by using the Amazon S3 console, AWS CLI, AWS SDKs, or Amazon S3 REST API.

> [!IMPORTANT]
> If you want to set a retention period on an object, the object's bucket must already have Object Lock enabled.
> When you `PUT` an object version that has an explicit individual retention mode and period in a bucket, the object version's individual Object Lock settings override any bucket property retention settings.
> The only way to delete an object under the compliance mode before its retention date expires is to delete the associated AWS account.

For more information, see [Retention periods](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html#object-lock-retention-periods).

#### Using the S3 console

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Buckets**.

1. In the **Buckets** list, choose the name of the bucket that contains the object that you want to set or modify a retention period on.

1. In the **Objects** list, select the object that you want to set or modify a retention period on.

1. On the **Object properties** page, find the **Object Lock retention** section, and choose **Edit**.

1. Under **Retention**, choose **Enable** to set a retention period or **Disable** to remove a retention period.

1. If you chose **Enable**, under **Retention mode**, choose either **Governance mode** or **Compliance mode**. For more information, see [Retention modes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html#object-lock-retention-modes).

1. Under **Retain until date**, choose the date that you want to have the retention period end on. During this period, your object is WORM-protected and can't be overwritten or deleted. For more information, see [Retention periods](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html#object-lock-retention-periods).

1. Choose **Save changes**.

#### Using the AWS CLI

The following `put-object-retention` example sets a retention period on the object {{`my-image.fs`}} in the bucket named `{{amzn-s3-demo-bucket1}}` until January 1, 2025:

Adapted (not in the official docs): the past date `2025-01-01T00:00:00` is replaced with a placeholder for a future date, because a `RetainUntilDate` in the past is rejected.

```bash
aws s3api put-object-retention --bucket {{{{amzn-s3-demo-bucket1}}}} --key {{my-image.fs}} --retention='{ "Mode": "GOVERNANCE", "RetainUntilDate": "<future ISO 8601 date and time, e.g. 2030-01-01T00:00:00>" }'
```

For more information and examples, see [put-object-retention](https://docs.aws.amazon.com/cli/latest/reference/s3api/put-object-retention.html) in the *AWS CLI Command Reference*.

> [!NOTE]
> You can run AWS CLI commands from the console by using AWS CloudShell. AWS CloudShell is a browser-based, pre-authenticated shell that you can launch directly from the AWS Management Console. For more information, see [What is CloudShell?](https://docs.aws.amazon.com/cloudshell/latest/userguide/welcome.html) in the *AWS CloudShell User Guide*.

#### Using the REST API

You can use the REST API to set a retention period on an object. For more information, see [PutObjectRetention](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectRetention.html) in the *Amazon Simple Storage Service API Reference*.

#### Using the AWS SDKs

For examples of how to set a retention period on an object with the AWS SDKs, see [PutObjectRetention code examples](https://docs.aws.amazon.com/AmazonS3/latest/API/s3_example_s3_PutObjectRetention_section.html) in the *Amazon S3 API Reference*.

For examples of how to get the retention period on an object with the AWS SDKs, see [GetObjectRetention code examples](https://docs.aws.amazon.com/AmazonS3/latest/API/s3_example_s3_GetObjectRetention_section.html) in the *Amazon S3 API Reference*.

For an interactive scenario demonstrating different Object Lock features using the AWS SDKs, see [Object Lock scenario code examples](https://docs.aws.amazon.com/AmazonS3/latest/API/s3_example_s3_Scenario_ObjectLock_section.html) in the *Amazon S3 API Reference*.

For general information about using different AWS SDKs, see [Developing with Amazon S3 using the AWS SDKs](https://docs.aws.amazon.com/AmazonS3/latest/API/sdk-general-information-section.html) in the *Amazon S3 API Reference*.

### Set or modify a default fixed retention period on an S3 bucket

You can set or modify a default retention period on an S3 bucket by using the Amazon S3 console, AWS CLI, AWS SDKs, or Amazon S3 REST API. You specify a duration, in either days or years, for how long to protect every object version placed in the bucket.

> [!IMPORTANT]
> If you want to set a default retention period on a bucket, the bucket must already have Object Lock enabled.
> When you `PUT` an object version that has an explicit individual retention mode and period in a bucket, the object version's individual Object Lock settings override any bucket property retention settings.
> The only way to delete an object under the compliance mode before its retention date expires is to delete the associated AWS account.

For more information, see [Retention periods](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html#object-lock-retention-periods).

#### Using the S3 console

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Buckets**.

1. In the **Buckets** list, choose the name of the bucket that you want to set or modify a default retention period on.

1. Choose the **Properties** tab.

1. Under **Properties**, scroll down to the **Object Lock** section, and choose **Edit**.

1. Under **Default retention**, choose **Enable** to set a default retention or **Disable** to remove a default retention.

1. If you chose **Enable**, under **Retention mode**, choose either **Governance mode** or **Compliance mode**. For more information, see [Retention modes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html#object-lock-retention-modes).

1. Under **Default retention period**, choose the number of days or years that you want the retention period to last for. Objects placed in this bucket will be locked for this number of days or years. For more information, see [Retention periods](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html#object-lock-retention-periods).

1. Choose **Save changes**.

#### Using the AWS CLI

The following `put-object-lock-configuration` example command sets a 50-day Object Lock retention period on the bucket named `{{amzn-s3-demo-bucket1}}` by using compliance mode:

Adapted (not in the official docs): the extra `{{` `}}` around the JSON argument are removed so that the argument is valid JSON.

```bash
aws s3api put-object-lock-configuration --bucket {{{{amzn-s3-demo-bucket1}}}} --object-lock-configuration='{ "ObjectLockEnabled": "Enabled", "Rule": { "DefaultRetention": { "Mode": "COMPLIANCE", "Days": 50 }}}'
```

The following `put-object-lock-configuration` example removes the default retention configuration on a bucket:

Adapted (not in the official docs): the extra `{{` `}}` around the JSON argument are removed so that the argument is valid JSON.

```bash
aws s3api put-object-lock-configuration --bucket {{{{amzn-s3-demo-bucket1}}}} --object-lock-configuration='{ "ObjectLockEnabled": "Enabled"}'
```

For more information and examples, see [put-object-lock-configuration](https://docs.aws.amazon.com/cli/latest/reference/s3api/put-object-lock-configuration.html) in the *AWS CLI Command Reference*.

> [!NOTE]
> You can run AWS CLI commands from the console by using AWS CloudShell. AWS CloudShell is a browser-based, pre-authenticated shell that you can launch directly from the AWS Management Console. For more information, see [What is CloudShell?](https://docs.aws.amazon.com/cloudshell/latest/userguide/welcome.html) in the *AWS CloudShell User Guide*.

#### Using the REST API

You can use the REST API to set a default retention period on an existing S3 bucket. For more information, see [PutObjectLockConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectLockConfiguration.html) in the *Amazon Simple Storage Service API Reference*.

#### Using the AWS SDKs

For examples of how to set a default retention period on an existing S3 bucket with the AWS SDKs, see [PutObjectLockConfiguration code examples](https://docs.aws.amazon.com/AmazonS3/latest/API/s3_example_s3_PutObjectLockConfiguration_section.html) in the *Amazon S3 API Reference*.

For an interactive scenario demonstrating different Object Lock features using the AWS SDKs, see [Object Lock scenario code examples](https://docs.aws.amazon.com/AmazonS3/latest/API/s3_example_s3_Scenario_ObjectLock_section.html) in the *Amazon S3 API Reference*.

For general information about using different AWS SDKs, see [Developing with Amazon S3 using the AWS SDKs](https://docs.aws.amazon.com/AmazonS3/latest/API/sdk-general-information-section.html) in the *Amazon S3 API Reference*.

### Set or modify a variable retention period on an S3 object

You can set variable retention on an S3 object version by using the Amazon S3 console, AWS CLI, AWS SDKs, or Amazon S3 REST API. The object's bucket must already have Object Lock enabled.

You specify the event hold duration in either days or years, but not both. You can specify 1 to 36,500 days, or 1 to 100 years.

#### Using the S3 console

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **General purpose buckets**, and choose the bucket that contains the object.

1. In the **Objects** list, choose the object.

1. On the **Object properties** page, under **S3 Object Lock retention**, choose **Edit**.

1. Choose a **Retention mode** (Compliance or Governance).

1. Under **Retention type**, choose **Variable retention with event hold**.

1. For **Event hold duration**, enter the number of days or years.

1. (Optional) To set a minimum retain-until-date, select **Set an explicit Retain until date in addition to the event hold**, and choose a **Retain until date**. The object stays protected until at least this date even if the event hold is released earlier.

1. Choose **Save changes**.

#### Using the AWS CLI

The following `put-object-retention` example sets variable retention with Compliance mode and a 30-day duration on the object `my-document.pdf` in the bucket named `{{amzn-s3-demo-bucket1}}`:

```bash
aws s3api put-object-retention \
  --bucket {{amzn-s3-demo-bucket1}} \
  --key my-document.pdf \
  --retention '{"Mode":"COMPLIANCE","EventHold":"ON","EventHoldDuration":{"Days":30}}'
```

The following `put-object-retention` example sets variable retention with a minimum retain-until-date:

```bash
aws s3api put-object-retention \
  --bucket {{amzn-s3-demo-bucket1}} \
  --key my-document.pdf \
  --retention '{"Mode":"COMPLIANCE","EventHold":"ON","EventHoldDuration":{"Days":30},"RetainUntilDate":"2027-01-01T00:00:00Z"}'
```

The following `put-object` example sets variable retention at upload time:

```bash
aws s3api put-object \
  --bucket {{amzn-s3-demo-bucket1}} \
  --key my-document.pdf \
  --body my-document.pdf \
  --object-lock-mode COMPLIANCE \
  --object-lock-event-hold ON \
  --object-lock-event-hold-duration-days 30
```

For more information and examples, see [put-object-retention](https://docs.aws.amazon.com/cli/latest/reference/s3api/put-object-retention.html) in the *AWS CLI Command Reference*.

> [!NOTE]
> You can run AWS CLI commands from the console by using AWS CloudShell. AWS CloudShell is a browser-based, pre-authenticated shell that you can launch directly from the AWS Management Console. For more information, see [What is CloudShell?](https://docs.aws.amazon.com/cloudshell/latest/userguide/welcome.html) in the *AWS CloudShell User Guide*.

#### Using the REST API

You can use the REST API to set variable retention on an object. For more information, see [PutObjectRetention](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectRetention.html) in the *Amazon Simple Storage Service API Reference*.

#### Using the AWS SDKs

For examples of how to set variable retention on an object with the AWS SDKs, see [PutObjectRetention code examples](https://docs.aws.amazon.com/AmazonS3/latest/API/s3_example_s3_PutObjectRetention_section.html) in the *Amazon S3 API Reference*.

For an interactive scenario demonstrating different Object Lock features using the AWS SDKs, see [Object Lock scenario code examples](https://docs.aws.amazon.com/AmazonS3/latest/API/s3_example_s3_Scenario_ObjectLock_section.html) in the *Amazon S3 API Reference*.

### Release an event hold on an S3 object

You can release an event hold on an S3 object by using the Amazon S3 console, AWS CLI, AWS SDKs, or Amazon S3 REST API. The object's bucket must already have Object Lock enabled.

When you release an event hold, Amazon S3 sets the final retain-until-date to the release time plus the configured duration. The object remains WORM-protected for the full duration after release.

#### Using the S3 console

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **General purpose buckets**, and choose the bucket that contains the object.

1. In the **Objects** list, choose the object.

1. On the **Object properties** page, under **S3 Object Lock retention**, choose **Edit**.

1. Under **Event hold**, choose **Turn off event hold** and confirm.

Alternatively, if you want to release the event hold and set a later retain-until-date, under **Retention type** choose **Fixed retention**, specify a retain-until-date, and choose **Save changes**.

#### Using the AWS CLI

The following `put-object-retention` example releases the event hold on the object `my-document.pdf`:

```bash
aws s3api put-object-retention \
  --bucket {{amzn-s3-demo-bucket1}} \
  --key my-document.pdf \
  --retention '{"Mode":"COMPLIANCE","EventHold":"OFF"}'
```

For more information and examples, see [put-object-retention](https://docs.aws.amazon.com/cli/latest/reference/s3api/put-object-retention.html) in the *AWS CLI Command Reference*.

> [!NOTE]
> You can run AWS CLI commands from the console by using AWS CloudShell. AWS CloudShell is a browser-based, pre-authenticated shell that you can launch directly from the AWS Management Console. For more information, see [What is CloudShell?](https://docs.aws.amazon.com/cloudshell/latest/userguide/welcome.html) in the *AWS CloudShell User Guide*.

#### Using the REST API

You can use the REST API to release an event hold on an object. For more information, see [PutObjectRetention](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectRetention.html) in the *Amazon Simple Storage Service API Reference*.

#### Using the AWS SDKs

For examples of how to release an event hold on an object with the AWS SDKs, see [PutObjectRetention code examples](https://docs.aws.amazon.com/AmazonS3/latest/API/s3_example_s3_PutObjectRetention_section.html) in the *Amazon S3 API Reference*.

### Set or modify a default variable retention period on an S3 bucket

You can set or modify a default variable retention period on an S3 bucket by using the Amazon S3 console, AWS CLI, AWS SDKs, or Amazon S3 REST API. You specify a duration, in either days or years, for how long to protect every object version placed in the bucket after the event hold is released.

#### Using the S3 console

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Buckets**.

1. In the **Buckets** list, choose the name of the bucket that you want to set or modify a default retention period on.

1. Choose the **Properties** tab.

1. Under **Properties**, scroll down to the **Object Lock** section, and choose **Edit**.

1. Under **Default retention**, choose **Enable**.

1. Under **Retention mode**, choose either **Governance mode** or **Compliance mode**.

1. Under **Retention type**, choose **Variable retention with event hold**.

1. Under **Event hold duration**, enter the number of days or years. New objects uploaded without explicit retention settings receive this default mode, event hold, and duration.

1. (Optional) To set a minimum retention period for new objects, select **Add extra retention protection**, and enter a **Default retention period**. Each new object stays protected for at least this period, even if its event hold is released earlier.

1. Choose **Save changes**.

#### Using the AWS CLI

The following `put-object-lock-configuration` example configures a bucket default with Compliance mode, a default event hold duration of 90 days, and a default retention period of 365 days:

```bash
aws s3api put-object-lock-configuration \
  --bucket {{amzn-s3-demo-bucket1}} \
  --object-lock-configuration '{
    "ObjectLockEnabled": "Enabled",
    "Rule": {
      "DefaultRetention": {
        "Mode": "COMPLIANCE",
        "Days": 365,
        "DefaultEventHold": {"Days": 90}
      }
    }
  }'
```

For more information and examples, see [put-object-lock-configuration](https://docs.aws.amazon.com/cli/latest/reference/s3api/put-object-lock-configuration.html) in the *AWS CLI Command Reference*.

> [!NOTE]
> You can run AWS CLI commands from the console by using AWS CloudShell. AWS CloudShell is a browser-based, pre-authenticated shell that you can launch directly from the AWS Management Console. For more information, see [What is CloudShell?](https://docs.aws.amazon.com/cloudshell/latest/userguide/welcome.html) in the *AWS CloudShell User Guide*.

#### Using the REST API

You can use the REST API to set a default variable retention period on an existing S3 bucket. For more information, see [PutObjectLockConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectLockConfiguration.html) in the *Amazon Simple Storage Service API Reference*.

#### Using the AWS SDKs

For examples of how to set a default retention period on an existing S3 bucket with the AWS SDKs, see [PutObjectLockConfiguration code examples](https://docs.aws.amazon.com/AmazonS3/latest/API/s3_example_s3_PutObjectLockConfiguration_section.html) in the *Amazon S3 API Reference*.

For an interactive scenario demonstrating different Object Lock features using the AWS SDKs, see [Object Lock scenario code examples](https://docs.aws.amazon.com/AmazonS3/latest/API/s3_example_s3_Scenario_ObjectLock_section.html) in the *Amazon S3 API Reference*.

For general information about using different AWS SDKs, see [Developing with Amazon S3 using the AWS SDKs](https://docs.aws.amazon.com/AmazonS3/latest/API/sdk-general-information-section.html) in the *Amazon S3 API Reference*.

## Notes

- Corrected from the official docs: the source says "[GetObjectLockConfiguration code examples](https://docs.aws.amazon.com/AmazonS3/latest/API/s3_example_s3_GetObjectLockConfiguration_section.html)"; https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3/service/2006-03-01/s3-2006-03-01.json (api-models-aws commit `5f67801`, retrieved 2026-11-30) shows that `GetObjectRetention` "Retrieves an object's retention settings" while `GetObjectLockConfiguration` "Gets the Object Lock configuration for a bucket", and https://docs.aws.amazon.com/AmazonS3/latest/developerguide/service_code_examples_s3_actions.html (retrieved 2026-12-02) lists `GetObjectRetention` code examples, so the link for getting the retention period on an object points to `GetObjectRetention`.
- Corrected from the official docs: the source says "[GetObjectLegalHoldConfiguration code examples](https://docs.aws.amazon.com/AmazonS3/latest/API/s3_example_s3_GetObjectLegalHoldConfiguration_section.html)"; https://docs.aws.amazon.com/AmazonS3/latest/developerguide/service_code_examples_s3_actions.html (retrieved 2026-12-02) lists the code examples as `GetObjectLegalHold`, and https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3/service/2006-03-01/s3-2006-03-01.json (api-models-aws commit `5f67801`, retrieved 2026-11-30) names the operation `GetObjectLegalHold` ("Gets an object's current legal hold status").
- Corrected from the official docs: the source says "s3_example_s3_LCreateBucket_section.html"; https://docs.aws.amazon.com/AmazonS3/latest/userguide/create-bucket-overview.html (retrieved 2026-12-02) links the CreateBucket code examples as `https://docs.aws.amazon.com/AmazonS3/latest/API/s3_example_s3_CreateBucket_section.html`.
- Corrected from the official docs: the source wraps the `--object-lock-configuration` JSON in `{{'...'}}`, which makes the JSON invalid; the extra braces are removed in the three examples.
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock-configure.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock-configure.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the **Topics** list, which only links to headings of this page.
- The source marks user input placeholders with `{{...}}` (and `{{{{...}}}}` where the value sits inside another placeholder); they are kept verbatim.
- Caution: after you enable Object Lock on a bucket you cannot disable it or suspend versioning for that bucket. The `put-object-lock-configuration` examples that use `"Mode": "COMPLIANCE"` (a 50-day default retention, and a default retention of 365 days with a 90-day event hold) and the `put-object-retention` examples with `COMPLIANCE` apply compliance mode: as [Locking objects with Object Lock](./object-lock.md) states, no user, including the root user, can delete or shorten such a lock, and the only way to delete an object before its retention date is to delete the AWS account.
- The `put-object-retention` example sets `RetainUntilDate` to `2025-01-01T00:00:00`, which is earlier than the retrieval date of this page (2026-12-02) and would be rejected; the example uses a future-date placeholder instead (Adapted).
- Caution: the `aws s3api create-bucket` example in "Enable Object Lock when creating a new S3 general purpose bucket" is kept as in the source and has no `--create-bucket-configuration LocationConstraint=...`; https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3/service/2006-03-01/s3-2006-03-01.json (api-models-aws commit `5f67801`, retrieved 2026-11-30) states for `LocationConstraint`: "If you don't specify a Region, the bucket is created in the US East (N. Virginia) Region (us-east-1) by default."
- Distance: this page is about S3 Object Lock; for Cloudflare R2 see cloudflare-storage, for Google Cloud Storage see gcp-storage, and for Supabase Storage see supabase.

## Related

- [data-protection](./README.md)
- [Locking objects with Object Lock](./object-lock.md)
- [Object Lock considerations](./object-lock-managing.md)
- [Retaining multiple versions of objects with S3 Versioning](./versioning.md)
