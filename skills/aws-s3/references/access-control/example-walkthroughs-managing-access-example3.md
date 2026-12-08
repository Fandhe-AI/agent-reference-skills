---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-walkthroughs-managing-access-example3.html
---

# Example 3: Bucket owner granting permissions to objects it does not own

## Signature / Usage

> [!IMPORTANT]
> Granting permissions to IAM roles is a better practice than granting permissions to individual users. To learn how to do this, see [Understanding cross-account permissions and using IAM roles](https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-walkthroughs-managing-access-example4.html#access-policies-walkthrough-example4-overview).

The scenario for this example is that a bucket owner wants to grant permission to access objects, but the bucket owner doesn't own all objects in the bucket. For this example, the bucket owner is trying to grant permission to users in its own account.

If the bucket owner applies the bucket owner enforced setting for S3 Object Ownership for the bucket, the bucket owner will own all objects in the bucket, including objects written by another AWS account. This approach resolves the issue that objects are not owned by the bucket owner. Then, you can delegate permission to users in your own account or to other AWS accounts.

> [!NOTE]
> S3 Object Ownership is an Amazon S3 bucket-level setting that you can use to both control ownership of the objects that are uploaded to your bucket and to disable or enable ACLs. By default, Object Ownership is set to the Bucket owner enforced setting, and all ACLs are disabled. When ACLs are disabled, the bucket owner owns all the objects in the bucket and manages access to them exclusively by using access-management policies.
> A majority of modern use cases in Amazon S3 no longer require the use of ACLs. We recommend that you keep ACLs disabled, except in circumstances where you need to control access for each object individually. With ACLs disabled, you can use policies to control access to all objects in your bucket, regardless of who uploaded the objects to your bucket. For more information, see [Controlling ownership of objects and disabling ACLs for your bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html).

In this example, we assume the bucket owner has not applied the bucket owner enforced setting for Object Ownership. The bucket owner delegates permission to users in its own account.

For this example, you need two accounts. The following table shows how we refer to these accounts and the administrator users in these accounts. In this walkthrough, you don't use the account root user credentials, according to the recommended IAM guidelines. For more information, see [About using an administrator user to create resources and grant permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-walkthroughs-managing-access.html#about-using-root-credentials). Instead, you create an administrator in each account and use those credentials in creating resources and granting them permissions.

| AWS account ID | Account referred to as | Administrator in the account  | 
| --- | --- | --- | 
| {{1111-1111-1111}} | Account A | AccountAadmin | 
| {{2222-2222-2222}} | Account B | AccountBadmin | 

### Step 0: Preparing for the walkthrough

1. Make sure that you have two AWS accounts and each account has one administrator as shown in the table in the preceding section.

   1. Sign up for an AWS account, if needed. 

   1. Using Account A credentials, sign in to the [IAM Console](https://console.aws.amazon.com/iam/) and do the following to create an administrator user:
      - Create user **AccountAadmin** and note the user's security credentials. For more information about adding users, see [Creating an IAM user in your AWS account](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_create.html) in the *IAM User Guide*. 
      - Grant administrator permissions to **AccountAadmin** by attaching a user policy that gives full access. For instructions, see [Managing IAM policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage.html) in the *IAM User Guide*. 
      - In the [IAM Console](https://console.aws.amazon.com/iam/) **Dashboard**, note the** IAM User Sign-In URL**. Users in this account must use this URL when signing in to the AWS Management Console. For more information, see [How users sign in to your account](https://docs.aws.amazon.com/IAM/latest/UserGuide/getting-started_how-users-sign-in.html) in *IAM User Guide*. 

   1. Repeat the preceding step using Account B credentials and create administrator user **AccountBadmin**.

1. Set up either the AWS CLI or the Tools for Windows PowerShell. Make sure that you save the administrator credentials as follows:
   - If using the AWS CLI, create two profiles, `AccountAadmin` and `AccountBadmin`, in the config file.

   For instructions, see [Setting up the tools for the walkthroughs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/policy-eval-walkthrough-download-awscli.html). 

### Step 1: Do the Account A tasks

Perform the following steps for Account A:

#### Step 1.1: Sign in to the console

Using the IAM user sign-in URL for Account A, sign in to the AWS Management Console as **AccountAadmin** user.

#### Step 1.2: Create a bucket and user, and add a bucket policy to grant user permissions

1. In the [IAM Console](https://console.aws.amazon.com/iam/), create a user **Dave**. 

   For step-by-step instructions, see [Creating IAM users (console)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_create.html#id_users_create_console) in the *IAM User Guide*. 

1. Note the user Dave credentials. 

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-walkthroughs-managing-access-example2.html

```json
{
   "Version": "2012-10-17",
   "Statement": [
      {
         "Sid": "Example permissions",
         "Effect": "Allow",
         "Principal": {
            "AWS": "arn:aws:iam::{{2222-2222-2222}}:root"
         },
         "Action": [
            "s3:GetLifecycleConfiguration",
            "s3:ListBucket"
         ],
         "Resource": [
            "arn:aws:s3:::{{amzn-s3-demo-bucket}}"
         ]
      }
   ]
}
```

### Step 4: Clean up

1. After you're done testing, you can do the following to clean up:

   1. Sign in to the [AWS Management Console](https://console.aws.amazon.com/) using Account A credentials, and do the following:
     - In the [IAM Console](https://console.aws.amazon.com/iam/), remove the **AccountAadmin** user. For step-by-step instructions, see [Deleting an IAM user](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_manage.html#id_users_deleting) in the *IAM User Guide*.

1. Sign in to the [AWS Management Console](https://console.aws.amazon.com/) using Account B credentials. In the [IAM Console](https://console.aws.amazon.com/iam/), delete the user **AccountBadmin**.

## Notes

<!-- markdownlint-disable-file MD037 -->

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-walkthroughs-managing-access-example3.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-walkthroughs-managing-access-example3.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the ACL-dependent part of the walkthrough: item 1 of "Step 1.2" (create the bucket), "Step 2: Do the Account B tasks" (`put-object` and `put-object-acl`) and "Step 3: Test permissions" (Dave's `get-object`). New general purpose buckets use the Bucket owner enforced Object Ownership setting by default, which disables ACLs (https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html and https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-ownership-new-bucket.html, retrieved 2026-12-08), and the source's bucket creation step has no setting that changes it, so the ACL steps cannot be completed as written.
- Omitted: the bucket-dependent steps that remain after the omission above, because the bucket they use is not created: the instruction in item 3 of "Step 1.2" to attach the bucket policy, the sentence in "Step 1.1" saying that the user will create a bucket and attach a policy, and the two "Step 4: Clean up" items that remove the bucket policy and delete the bucket.
- Omitted: the summary of the walkthrough steps (the bucket policy item and the sentence that introduces it), the summary items for uploading the object, updating the object ACL and verifying access, and the paragraph saying that the walkthrough verifies permissions with the command line tools, because the steps they describe are omitted.
- Omitted: the paragraph that begins "A bucket owner can enable other AWS accounts to upload objects. By default, the bucket owner doesn't own objects written to a bucket by another AWS account." https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html (retrieved 2026-12-08) states that Bucket owner enforced is the default setting, under which the bucket owner owns every object in the bucket.
- Omitted: the bucket policy of item 3 of "Step 1.2" and the sentence that describes it ("The policy grants Account B the `s3:PutObject` and `s3:ListBucket` permissions. The policy also grants user `Dave` the `s3:GetObject` permission."). Its `Statement3` grants Dave `s3:GetObject` on objects that Account B owns; https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-walkthroughs-managing-access-example4.html (retrieved 2026-12-08) states that "For the bucket owner to grant permissions on objects it doesn't own, the object owner must first grant permission to the bucket owner", and in this walkthrough that grant is the object ACL step omitted above. The block is omitted so that the page does not present the bucket policy alone as granting that access, without adding an explanation that is not in the source.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-walkthroughs-managing-access-example2.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-walkthroughs-managing-access-example2.md; retrieved 2026-12-08): the bucket policy of "Step 1.3" of Example 2 in the same walkthrough series, kept as a bucket policy example because this page has no code left after the omissions above.
- Omitted: the AWS Tools for Windows PowerShell procedures and their cmdlet code blocks (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The source page includes a figure (A bucket owner granting permissions to objects it does not own.) that is not reproduced here.

## Related

- [README](./README.md)
- [Walkthroughs that use policies to manage access to your Amazon S3 resources](./example-walkthroughs-managing-access.md)
- [Setting up the tools for the walkthroughs](./policy-eval-walkthrough-download-awscli.md)
- [Example 1: Bucket owner granting its users bucket permissions](./example-walkthroughs-managing-access-example1.md)
- [Example 2: Bucket owner granting cross-account bucket permissions](./example-walkthroughs-managing-access-example2.md)
- [Example 4 - Bucket owner granting cross-account permission to objects it does not own](./example-walkthroughs-managing-access-example4.md)
- [Controlling access to a bucket with user policies](./walkthrough1.md)
