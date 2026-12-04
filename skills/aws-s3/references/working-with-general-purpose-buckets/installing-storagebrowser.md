---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/installing-storagebrowser.html
---

# Installing Storage Browser for S3

## Signature / Usage

The fastest way to get started with Storage Browser is to clone one of the sample projects on GitHub. These sample projects can help you deploy production ready web apps for Storage Browser with preset integrations of AWS services for AWS Identity and Access Management so you can quickly connect authorized end users to data in S3.

For more information, see [Quick start](https://ui.docs.amplify.aws/react/connected-components/storage/storage-browser#quick-start) in the *Amplify Dev Center*.

### Installing Storage Browser for S3 from GitHub

Alternatively, you can install Storage Browser for S3 from the latest version of `aws-amplify/ui-react-storage` and `aws-amplify` packages in the [`aws-amplify`](https://github.com/aws-amplify) GitHub repository to start integrating Storage Browser into your existing application. When installing Storage Browser for S3, make sure to add the following dependencies to your `package.json` file:

Adapted (not in the official docs): the package name `aws-amplify/ui-react-storage` was changed to `@aws-amplify/ui-react-storage` and the trailing comma was removed.

```
"dependencies": {
    "@aws-amplify/ui-react-storage": "latest",
    "aws-amplify": "latest"
  }
```

Alternatively, you can add the dependencies using Node Package Manager (NPM):

```
npm i --save @aws-amplify/ui-react-storage aws-amplify
```

### Using Storage Browser for S3

In Storage Browser for S3, a *location* is an S3 general purpose bucket or prefix, that you grant end users access to using [S3 Access Grants](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants.html), IAM policies, or your own managed authorization service. After you've authorized your end users to access a specific location, they can work with any data within that location.

The Storage Browser for S3 user interface has four main views:

- **Home page:** The home page lists the S3 locations that your users can access, as well as your permissions for each. This is the initial view for users that shows the root level S3 resources that your end users have access to and the permissions (READ/WRITE/READWRITE) for each S3 location.
- **Location details:** This view allows users to browse files and folders in S3, and upload or download files. (Note that in Storage Browser for S3, *objects* are known as files, and *prefixes* and *buckets* are known as folders.)
- **Location action:** After a user chooses an action (such as **Upload**) in Storage Browser, it opens up another view of the file location.
- **Vertical ellipsis:** The vertical ellipsis icon opens the drop-down list of actions.

When using Storage Browser for S3, be aware of the following limitations:

- Folders starting or ending with dots (.) aren’t supported.
- S3 Access Grants with WRITE only permission isn't supported.
- Storage Browser for S3 supports the `PUT` operation for files up to 160 GB in size.
- Storage Browser for S3 only supports the `COPY` operation for files smaller than 5 GB. If the file size exceeds 5 GB, Storage Browser fails the request.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/installing-storagebrowser.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/installing-storagebrowser.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-storagebrowser.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-storagebrowser.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Using Storage Browser for S3" (decision 2026-12-02).
- Adapted (not in the official docs): in the dependencies snippet the package name was `aws-amplify/ui-react-storage` (without `@`) and the last entry had a trailing comma; the name was changed to `@aws-amplify/ui-react-storage`, the form used by the npm command on the same page, and the comma was removed. The prose above the snippet keeps the source's wording.

## Related

- [working-with-general-purpose-buckets](./README.md)
- [mountpoint-troubleshooting](./mountpoint-troubleshooting.md)
- [setup-storagebrowser](./setup-storagebrowser.md)
- [s3config-storagebrowser](./s3config-storagebrowser.md)
