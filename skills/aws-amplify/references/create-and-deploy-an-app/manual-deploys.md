---
source: https://docs.aws.amazon.com/amplify/latest/userguide/manual-deploys.html
---

# Deploy without Git

## Signature / Usage

> [!NOTE]
> **Welcome to the new AWS Amplify**  
> Amplify now puts hosting, a Postgres database, and sign-in in one AWS account. Deploy from your terminal or from Git, check every change in a preview first, and roll back in one step if something breaks.  
> Looking for Amplify Hosting? See the [Amplify Hosting User Guide](https://docs.aws.amazon.com/amplify/hosting/userguide/welcome.html).

You can deploy an app without connecting a Git repository. You can upload a .zip file of your source code, or upload a prebuilt app. You can do this in the AWS Amplify console or with the CLI.

By default, Amplify runs your install and build commands to create the deployment. This is a source-code deploy. Even on a source-code deploy, Amplify optimizes artifacts for performance. Amplify counts this optimization as build minutes.

To skip the build and upload your files as is, deploy a prebuilt app. When you deploy a prebuilt app, Amplify runs no install or build commands. Amplify always leaves out `.git`. A `.gitignore` or `.amplifyignore` file inside the directory still applies, except to `node_modules`, which is always uploaded, so a server bundle ships with the dependencies it needs at runtime. A `.zip` file is uploaded as is. Include everything your app needs at runtime.

### Package your code into a .zip file

After you’ve prepared your code, package it into a .zip file.

To package your code into a .zip file, do the following:

macOS or Linux (terminal)  

Adapted (not in the official docs): the command runs inside the app folder, so that the files are at the top level of the `.zip` file.

```bash
(cd my-app && zip -r ../my-app.zip .)
```

macOS or Windows Explorer desktop  
When you create a `.zip` file using the desktop, make sure you zip the files and subfolders themselves, rather than zipping the parent folder. The desktop view does not display files and folders with names that begin with a period (.). If your app code has a hidden folder, such as `./build`, use the command line to create a .zip file.

### Upload your code using the console

After you create a .zip file, you can upload your code to Amplify.

To upload your code:

1. Sign in to the Amplify console.

1. For create app, choose **Upload code**.

1. For **Upload file**, either drag and drop your .zip file from your desktop to the drop zone, or use **Choose file** to select the file from your computer.

1. For **App name**, enter a name for your app.

1. For **Root directory**, enter the root directory. Keep the directory as `./` unless you have a reason to change it.

1. (Optional) If you want to configure optional settings, use the dropdown buttons to configure the optional settings.
   - To add environment variables, enter them in this section.
   - To configure advanced settings, you can set a specific IAM role to have access to AWS resources during build and runtime. We recommend keeping the default value and letting Amplify create a new role for your app. This role always has the correct permissions to access the necessary AWS resources during build and runtime.

1. Choose **Create and Deploy**.

### Deploy a prebuilt app using the CLI

You can deploy a prebuilt app without connecting a Git repository. First, create an app, then build your app locally and deploy your prebuilt app.

The following AWS CLI command creates an app:

```bash
aws amplifygen3 create --name my-app
```

After you build your app locally, deploy your prebuilt app with the `--prebuilt` option. Amplify uploads your files as is and runs no install or build commands, so include everything your app needs at runtime, such as `node_modules`.

```bash
aws amplifygen3 deploy --prebuilt --env production
```

For the full command syntax, see [CLI reference](https://docs.aws.amazon.com/amplify/latest/userguide/aws-cli-support-chapter.html).

### Update an app you deployed without Git

To update an app that you deployed without Git, create a new deployment the same way you created the first one. Upload a new .zip file in the console, or run the deploy command again. For more information, see [Create a new deployment](https://docs.aws.amazon.com/amplify/latest/userguide/deploy-your-app-deployments.html).

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/manual-deploys.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/manual-deploys.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; links are written as absolute URLs of the official pages; the wording is unchanged.
- Adapted (not in the official docs): the source command is `zip -r my-app my-app/`, which puts the parent folder `my-app/` inside the `.zip` file. The same source page says "make sure you zip the files and subfolders themselves, rather than zipping the parent folder" for a `.zip` file made on the desktop, and its console steps keep the **Root directory** as `./`. The command is shown so that the app files are at the root of the `.zip` file.

## Related

- [README](./README.md)
- [Create a new deployment](./deploy-your-app-deployments.md)
