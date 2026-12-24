---
source: https://docs.aws.amazon.com/amplify/latest/userguide/deploy-your-app-promote.html
---

# Promote a deployment

## Signature / Usage

By default, when you create a deployment, the deployment is automatically set as the environment URL. You can turn off automatic promotion of your environment URL for the latest deployment, and then you’ll have to manually promote a deployment. You can also promote a previous deployment to perform an instant rollback of your app. Amplify retains the last 50 successful deployments per environment for instant rollback. Deployments beyond this limit are auto-expired, unless they are actively serving traffic. To see which deployments are serving traffic, see [Determine which deployment is serving traffic](https://docs.aws.amazon.com/amplify/latest/userguide/deploy-your-app-serving-traffic.html).

When you manually promote a deployment, Amplify does not rebuild your app.

A promotion takes about 5 to 10 seconds to reach all viewers. Until then, some requests to the environment URL get the promoted deployment and others get the previous one.

> [!IMPORTANT]
> **Promoting doesn’t undo migrations**  
> If your app has a backend, promoting a deployment changes only which deployment serves the environment URL. It doesn’t undo migrations, so if you promote an older deployment, its code runs against the newest schema. A promoted deployment also keeps the publishable key that it was built with. If you revoked that key since, its backend requests get `401` `invalid_credential` until you deploy again.

To promote safely, keep each migration compatible with live code: add a column before code reads it, and drop one only after no deployed code uses it. Test schema changes in `preview` first. For more information, see [Tables and migrations](https://docs.aws.amazon.com/amplify/latest/userguide/backend-data.html).

### Promote a deployment in the console

1. Sign in to the Amplify console.

1. Choose an app.

1. In the left navigation pane, choose **Deployments**.

1. Choose a deployment you want to promote.

1. For **Actions**, choose **Promote to environment URL**.

1. Specify the environment, and choose **Promote**.

### Promote a deployment using the CLI

The following CLI command promotes the deployment ID a1b2c3d4e5 to the production environment.

```bash
aws amplifygen3 deployment promote --id a1b2c3d4e5 --env production
```

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/deploy-your-app-promote.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/deploy-your-app-promote.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; links are written as absolute URLs of the official pages; the wording is unchanged.

## Related

- [README](./README.md)
- [Determine which deployment is serving traffic](./deploy-your-app-serving-traffic.md)
