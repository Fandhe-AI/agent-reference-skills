---
source: https://docs.aws.amazon.com/amplify/latest/userguide/setting-env-vars.html
---

# Set environment variables

## Signature / Usage

> [!NOTE]
> **Welcome to the new AWS Amplify**  
> Amplify now puts hosting, a Postgres database, and sign-in in one AWS account. Deploy from your terminal or from Git, check every change in a preview first, and roll back in one step if something breaks.  
> Looking for Amplify Hosting? See the [Amplify Hosting User Guide](https://docs.aws.amazon.com/amplify/hosting/userguide/welcome.html).

With environment variables, you can configure your AWS Amplify app differently in each environment, without changing your source code. You can add one variable at a time, or upload many variables from a `.env` file. Each variable belongs to one environment. In the console, you can add a variable to several environments at once. When you don’t name an environment, the CLI uses the `preview` environment.

New variables take effect on the next deployment of each environment that you add them to. For more information, see [Create a new deployment](https://docs.aws.amazon.com/amplify/latest/userguide/deploy-your-app-deployments.html).

For the rules that names and values must follow, see [Names and limits](https://docs.aws.amazon.com/amplify/latest/userguide/environment-variables.html#env-vars-limits). To store a sensitive value, such as an API key, see [Manage secrets](https://docs.aws.amazon.com/amplify/latest/userguide/environment-secrets.html).

### Add a variable in the console

To add a variable in the console, do the following:

1. Sign in to the Amplify console.

1. Choose an app.

1. In the left navigation pane, choose **Environment variables**.

1. Choose **Add**.

1. Choose **Manual**.

1. For **Key**, enter the variable name.

1. For **Value**, enter the variable value.

1. (Optional) To store the value as a secret, select **Secret**.

1. For the environments, keep the ones that should get the variable. The console selects all of the app’s environments at first.

1. Choose **Save**, or choose **Save and add another** to add the next variable.

1. To deploy the change now, choose **Redeploy** in the message that appears, and then choose the environment to deploy.

You can’t add a variable that already exists in an environment. To change it, edit it. For more information, see [Edit a variable](https://docs.aws.amazon.com/amplify/latest/userguide/environment-variables.html#customize-your-app-env-vars-edit).

### Add a variable using the CLI

The following AWS CLI command adds a variable to the `preview` environment:

```bash
aws amplifygen3 var set LOG_LEVEL debug
```

The following AWS CLI command adds the variable to the `production` environment:

```bash
aws amplifygen3 var set LOG_LEVEL info --env production
```

To describe what a variable is for, add a comment. Amplify stores the comment with the variable:

```bash
aws amplifygen3 var set LOG_LEVEL info --env production --comment "Log level for production"
```

If a variable with the same name already exists in the environment, `var set` replaces its value.

### Upload variables from a .env file

Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/environment-variables.html

> Don’t commit `.env` files to version control. Use `aws amplifygen3 var upload` to set the values in Amplify instead.

You can add many variables at once from a `.env` file. Each line holds one variable:

```
KEY1=VALUE1
KEY2=VALUE2
```

#### Upload variables in the console

To upload variables in the console, do the following:

1. Sign in to the Amplify console.

1. Choose an app.

1. In the left navigation pane, choose **Environment variables**.

1. Choose **Add**.

1. To paste the contents of a `.env` file, do the following:

   1. Choose **Bulk input**.

   1. Paste the contents of your `.env` file.

   1. Choose **Parse variables**.

1. To upload a `.env` file, do the following:

   1. Choose **Upload .env**.

   1. Drag and drop your `.env` file, or choose it.

1. In the list of variables, check the variables and mark the ones that are secrets.

1. For the environments, keep the ones that should get the variables.

1. Choose **Save**.

1. To deploy the change now, choose **Redeploy** in the message that appears, and then choose the environment to deploy.

#### Upload variables using the CLI

The following AWS CLI command uploads the variables in `.env` to the `preview` environment. The CLI asks which of the variables are secrets:

```bash
aws amplifygen3 var upload
```

The following AWS CLI command uploads the variables in `.env.production` to the `production` environment:

```bash
aws amplifygen3 var upload .env.production --env production
```

In a script or a CI pipeline, the CLI can’t ask which variables are secrets. List them with `--secrets`, separated by commas. Pass `--secrets ""` to store all of them as plain variables:

```bash
aws amplifygen3 var upload .env --secrets API_KEY,STRIPE_SECRET_KEY
```

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/setting-env-vars.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/setting-env-vars.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/environment-variables.html (retrieved 2026-12-24): the warning about `.env` files is added before the upload examples.
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; links are written as absolute URLs of the official pages; the wording is unchanged.

## Related

- [README](./README.md)
- [Create a new deployment](../create-and-deploy-an-app/deploy-your-app-deployments.md)
- [Environment variables](./environment-variables.md)
- [Manage secrets](./environment-secrets.md)
