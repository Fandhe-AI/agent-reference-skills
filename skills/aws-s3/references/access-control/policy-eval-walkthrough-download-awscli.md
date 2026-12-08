---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/policy-eval-walkthrough-download-awscli.html
---

# Setting up the tools for the walkthroughs

## Signature / Usage

The introductory examples (see [Walkthroughs that use policies to manage access to your Amazon S3 resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-walkthroughs-managing-access.html)) use the AWS Management Console to create resources and grant permissions. To test permissions, the examples use the command line tools, AWS Command Line Interface (AWS CLI) and AWS Tools for Windows PowerShell, so you don't need to write any code. To test permissions, you must set up one of these tools. 

**To set up the AWS CLI**

1. Download and configure the AWS CLI. For instructions, see the following topics in the *AWS Command Line Interface User Guide*: 

    [Install or update to the latest version of the AWS Command Line Interface](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-getting-set-up.html) 

    [Get started with the AWS Command Line Interface](https://docs.aws.amazon.com/cli/latest/userguide/installing.html) 

1. Set the default profile. 

   You store user credentials in the AWS CLI config file. Create a default profile in the config file using your AWS account credentials. For instructions on finding and editing your AWS CLI config file, see [Configuration and credential file settings](https://docs.aws.amazon.com/cli/latest/userguide/cli-config-files.html).

   ```
   [default]
   aws_access_key_id = {{access key ID}}
   aws_secret_access_key = {{secret access key}}
   region = us-west-2
   ```

1. Verify the setup by entering the following command at the command prompt. Both these commands don't provide credentials explicitly, so the credentials of the default profile are used.
   - Try the `help` command.

     ```bash
     aws help
     ```
   - To get a list of buckets on the configured account, use the `aws s3 ls` command.

     ```bash
     aws s3 ls
     ```

As you go through the walkthroughs, you will create users, and you will save user credentials in the config files by creating profiles, as the following example shows. These profiles have the names of `AccountAadmin` and `AccountBadmin`.

```
[profile AccountAadmin]
aws_access_key_id = {{User AccountAadmin access key ID}}
aws_secret_access_key = {{User AccountAadmin secret access key}}
region = us-west-2

[profile AccountBadmin]
aws_access_key_id = {{Account B access key ID}}
aws_secret_access_key = {{Account B secret access key}}
region = us-east-1
```

To run a command using these user credentials, you add the `--profile` parameter specifying the profile name. The following AWS CLI command retrieves a listing of objects in {{`examplebucket`}} and specifies the `AccountBadmin` profile. 

```bash
aws s3 ls s3://{{examplebucket}} --profile AccountBadmin
```

Alternatively, you can configure one set of user credentials as the default profile by changing the `AWS_DEFAULT_PROFILE` environment variable from the command prompt. After you've done this, whenever you perform AWS CLI commands without the `--profile` parameter, the AWS CLI uses the profile you set in the environment variable as the default profile.

```
$ export AWS_DEFAULT_PROFILE=AccountAadmin
```

Now you're ready to try the walkthroughs. Follow the links provided at the beginning of each section.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/policy-eval-walkthrough-download-awscli.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/policy-eval-walkthrough-download-awscli.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the AWS Tools for Windows PowerShell procedures and their cmdlet code blocks (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The credentials in the `[profile ...]` examples are the page's own placeholders (`{{...}}`); do not replace them with real keys, and keep real keys out of shared files.

## Related

- [README](./README.md)
- [Walkthroughs that use policies to manage access to your Amazon S3 resources](./example-walkthroughs-managing-access.md)
- [Example 1: Bucket owner granting its users bucket permissions](./example-walkthroughs-managing-access-example1.md)
- [Example 2: Bucket owner granting cross-account bucket permissions](./example-walkthroughs-managing-access-example2.md)
- [Example 3: Bucket owner granting permissions to objects it does not own](./example-walkthroughs-managing-access-example3.md)
- [Example 4 - Bucket owner granting cross-account permission to objects it does not own](./example-walkthroughs-managing-access-example4.md)
- [Controlling access to a bucket with user policies](./walkthrough1.md)
