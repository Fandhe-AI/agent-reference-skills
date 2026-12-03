---
source: https://docs.aws.amazon.com/cli/latest/reference/deploy/push.html
---

# push

## Signature / Usage

### Description

Bundles and uploads to Amazon Simple Storage Service (Amazon S3) an application revision, which is a zip archive file that contains deployable content and an accompanying Application Specification file (AppSpec file). If the upload is successful, a message is returned that describes how to call the create-deployment command to deploy the application revision from Amazon S3 to target Amazon Elastic Compute Cloud (Amazon EC2) instances.

### Synopsis

```
  push
--application-name <app-name>
--s3-location s3://<bucket>/<key>
[--ignore-hidden-files | --no-ignore-hidden-files]
[--source <path>]
[--description <description>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

### Examples

**To bundle and deploy an AWS CodeDeploy compatible application revision to Amazon S3**

The following `push` example bundles and deploys an application revision to Amazon S3 and then associates the application revision with the specified application.

```bash
aws deploy push \
    --application-name WordPress_App \
    --description "This is my deployment" \
    --ignore-hidden-files \
    --s3-location s3://CodeDeployDemoBucket/WordPressApp.zip \
    --source /tmp/MyLocalDeploymentFolder/
```

The output describes how to use the `create-deployment` command to create a deployment that uses the uploaded application revision.

Output:

```
To deploy with this revision, run:
aws deploy create-deployment --application-name WordPress_App --deployment-config-name <deployment-config-name> --deployment-group-name <deployment-group-name> --s3-location bucket=CodeDeployDemoBucket,key=WordPressApp.zip,bundleType=zip,eTag="cecc9b8EXAMPLE50a6e71fdb88EXAMPLE",version=LFsJAUdEXAMPLEfvKtvi79L8EXAMPLE
```

For more information, see [Push a revision for CodeDeploy to Amazon S3 (EC2/On-Premises deployments only)](https://docs.aws.amazon.com/codedeploy/latest/userguide/application-revisions-push.html) in the *AWS CodeDeploy User Guide*.

## Options / Props

### Options

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--application-name` | string | yes | Required. The name of the AWS CodeDeploy application to be associated with the application revision. |
| `--s3-location` | string | yes | Required. Information about the location of the application revision to be uploaded to Amazon S3. You must specify both a bucket and a key that represent the Amazon S3 bucket name and the object key name. Content will be zipped before uploading. Use the format s3:/// |
| `--ignore-hidden-files` \| `--no-ignore-hidden-files` | boolean | no | Optional. Set the –ignore-hidden-files flag to not bundle and upload hidden files to Amazon S3; otherwise, set the –no-ignore-hidden-files flag (the default) to bundle and upload hidden files to Amazon S3. |
| `--source` | string | no | Optional. The location of the deployable content and the accompanying AppSpec file on the development machine to be zipped and uploaded to Amazon S3. If not specified, the current directory is used. |
| `--description` | string | no | Optional. A comment that summarizes the application revision. If not specified, the default string “Uploaded by AWS CLI ‘time’ UTC” is used, where ‘time’ is the current system time in Coordinated Universal Time (UTC). |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/deploy/push.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/deploy/push.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in `## Options / Props` as a table; the source lists them as prose, so the text is kept verbatim in the Description column (extra lines joined with `<br>`) and the syntax blocks follow the table.

## Related

- [cli-service-customizations](./README.md)
- [deploy-deregister](./deploy-deregister.md)
- [deploy-install](./deploy-install.md)
- [deploy-register](./deploy-register.md)
- [deploy-uninstall](./deploy-uninstall.md)
