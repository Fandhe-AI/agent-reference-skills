# customize-your-app

| Name | Description | Path |
| --- | --- | --- |
| Customize your app | Configure custom domains, environment variables, and more for your app. | [customize-your-app.md](./customize-your-app.md) |
| Environment variables | Environment variables are key-value pairs that configure your AWS Amplify app for each environment. | [environment-variables.md](./environment-variables.md) |
| Set environment variables | With environment variables, you can configure your AWS Amplify app differently in each environment, without changing your source code. | [setting-env-vars.md](./setting-env-vars.md) |
| Manage secrets | A *secret* is an environment variable whose value can’t be read back after you set it. | [environment-secrets.md](./environment-secrets.md) |
| Use a custom domain for your environment | A custom domain connects a domain name you own (such as `www.example.com`) to one of your app’s environments. | [custom-domains.md](./custom-domains.md) |
| Use a Route 53 domain | If your domain’s DNS is in an Amazon Route 53 hosted zone in the same AWS account as your app, AWS Amplify manages the domain’s DNS records for you. | [to-add-a-custom-domain-managed-by-amazon-route-53.md](./to-add-a-custom-domain-managed-by-amazon-route-53.md) |
| Check verification status | After you add a domain to your AWS Amplify app in any mode, you can check its status. | [customize-your-app-custom-domains-verify.md](./customize-your-app-custom-domains-verify.md) |
| Redirects and rewrites | A redirect sends the browser to a different URL. | [redirects.md](./redirects.md) |
| Set response headers | With response headers, you can protect your app from common web attacks and let browsers on other sites call your app. | [custom-headers.md](./custom-headers.md) |
| Caching | With AWS Amplify, you can cache your app’s responses at the edge. | [caching.md](./caching.md) |
| Connect your app to private resources | Use a network connector when your app must reach a private resource in an existing Amazon Virtual Private Cloud (VPC), for example a database with no public endpoint. | [customize-your-app-vpc.md](./customize-your-app-vpc.md) |
| Permissions for your app | Each environment of your app has an execution role, an AWS Identity and Access Management (IAM) role that grants access to AWS resources during build and runtime. | [add-IAM-roles.md](./add-IAM-roles.md) |
