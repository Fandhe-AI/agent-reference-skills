---
source: https://docs.aws.amazon.com/amplify/latest/userguide/pricing.html
---

# Pricing and spend limits

## Signature / Usage

> [!NOTE]
> **Welcome to the new AWS Amplify**  
> Amplify now puts hosting, a Postgres database, and sign-in in one AWS account. Deploy from your terminal or from Git, check every change in a preview first, and roll back in one step if something breaks.  
> Looking for Amplify Hosting? See the [Amplify Hosting User Guide](https://docs.aws.amazon.com/amplify/hosting/userguide/welcome.html).

With an AWS Amplify monthly flat rate plan, you get hosting, a backend database, and a firewall for your apps. With each plan, you get monthly allowances for compute, backend capacity, and delivery. You can share a single plan with your team.

Each plan includes allowances for:
- **Global CDN hosting** – Hosting for your apps on a global content delivery network (CDN).
- **Server-side compute** – Compute for server rendering, middleware, and image optimization. This allowance also covers the builds that deploy your apps.
- **Backend** – A PostgreSQL database, authentication for your users, and data APIs. Backend resources are metered in *Backend Compute Units (BCUs)* and database storage.
- **Firewall and DDoS protection** – All plans include always-on Distributed Denial of Service (DDoS) protection and the Amplify managed firewall. Pro and Pro Plus add web access control lists (web ACLs) and firewall monitoring. They also add custom rules, such as rate limiting and geographic blocking.

Plans are available in Basic, Pro, and Pro Plus tiers.

### Benefits of Amplify pricing plans

Amplify pricing plans have these benefits:
- **One plan for hosting and backend** 

  Hosting, a firewall, and a backend with a PostgreSQL database, authentication, and a data API share one monthly price. You do not add up separate bills. You can share a single plan with your team, and the price does not change when you add team members.
- **A price that you know before the month starts** 

  You pay the plan price. Overage is off by default. On Pro and Pro Plus, you can turn on overage and set an overage cap. You pay for compute and backend usage above your allowance only if you turn on overage, and only up to your cap.
- **Clear allowances** 

  Each plan has published monthly allowances. Each allowance is tracked separately. Reaching the limit of one does not affect the others. You can see your usage in the Amplify console.
- **Room to grow** 

  Start on the free Basic plan. Upgrade when you need larger allowances and more features. An upgrade takes effect when you confirm it. A downgrade is scheduled for the end of your billing cycle. While it’s pending, the features and limits of the new plan apply, and you keep your current allowances until the downgrade takes effect. For more information, see [Upgrade a plan](https://docs.aws.amazon.com/amplify/latest/userguide/pricing.html#pricing-upgrade) and [Downgrade a plan](https://docs.aws.amazon.com/amplify/latest/userguide/pricing.html#pricing-downgrade).

### Plans and features

Basic, Pro, and Pro Plus each cover the apps in one AWS account. Higher tiers include everything in lower tiers.
- **Basic** – For individuals building prototypes and first apps.
- **Pro** – For teams shipping their first production app.
- **Pro Plus** – For teams running revenue-generating apps that need more capacity and security.

#### Allowances and limits

The following tables list the monthly price, allowances, and plan limits for Basic, Pro, and Pro Plus. For more information about current prices, see the [Amplify pricing page](https://aws.amazon.com/amplify/pricing/) on the AWS website.

Monthly allowances are shared across the account, except where noted. They are global: Amplify adds up your usage in every AWS Region.

|  | Basic | Pro | Pro Plus | 
| --- | --- | --- | --- | 
|  **Monthly price**  | USD $0 per month | USD $20 per month | USD $45 per month | 
| Compute duration, including builds | 5 vCPU-hours | 100 vCPU-hours | 150 vCPU-hours | 
| Compute memory, including builds | 400 GB-hours | 1,000 GB-hours | 1,500 GB-hours | 
| CDN requests | 1 million | 1 million | 10 million | 
| Data transfer | 100 GB | 1 TB | 50 TB | 
| Backend compute | 100 BCU-hours for each backend (not shared) | 300 BCU-hours | 600 BCU-hours | 
| Database storage | Up to 2 GB-months for the account, up to 1 GB-month for each branch | 10 GB-months | 20 GB-months | 

Plan limits apply to each account, except where noted.

|  | Basic | Pro | Pro Plus | 
| --- | --- | --- | --- | 
| Apps | Up to 25 | Up to 50 | Up to 100 | 
| Environments per app | Up to 2 | Up to 5 | Up to 10 | 
| Backends | Up to 2 | Up to 10 | Up to 20 | 
| Concurrent backend branches | Up to 10 | Up to 40 | Up to 60 | 
| Web ACLs | None | Up to 5 | Up to 10 | 
| Firewall rules per web ACL | None | Up to 10 | Up to 20 | 

Basic plans are free, and AWS limits how many Basic plans an AWS organization can have. An organization can have up to 10 Basic plans. AWS can limit or prevent your use of Basic plans if you exceed the limit, or if your use is fraudulent or abusive. If AWS does this, it notifies your AWS organization.

On Pro and Pro Plus, you pay overage rates for usage above your allowances if you turn on overage. For more information about overage rates, see the [Amplify pricing page](https://aws.amazon.com/amplify/pricing/).

The Enterprise plan is coming soon. It covers every account in your AWS organization and does not have fixed allowances. You pay only for the usage in your accounts. For more information, see the [Amplify pricing page](https://aws.amazon.com/amplify/pricing/).

#### Feature availability

The following tables show the features in each plan. Each plan includes the features of the plans before it.

The following table lists the hosting features.

| Feature | Basic | Pro | Pro Plus | 
| --- | --- | --- | --- | 
| Gradual deployment | No | Yes | Yes | 
| VPC connectivity | No | Yes | Yes | 
| OIDC Access control | No | Yes | Yes | 
| Team-based access control | Yes | Yes | Yes | 
| Always-on DDoS protection | Yes | Yes | Yes | 

The following table lists the backend features.

| Feature | Basic | Pro | Pro Plus | 
| --- | --- | --- | --- | 
| Database auto-scaling, up to | 1 BCU | 4 BCUs | 16 BCUs | 
| Point-in-time recovery | None | 7 days | 14 days | 

The following table lists the features of the Amplify managed firewall.

| Feature | Basic | Pro | Pro Plus | 
| --- | --- | --- | --- | 
| Core rule set for common threats such as XSS | Yes | Yes | Yes | 
| Known bad inputs such as Log4j | Yes | Yes | Yes | 
| Amazon IP reputation list | Yes | Yes | Yes | 

The following table lists the firewall managed rules.

| Feature | Basic | Pro | Pro Plus | 
| --- | --- | --- | --- | 
| Admin page protection | No | Yes | Yes | 
| Anonymous IP and hosting provider IP lists | No | Yes | Yes | 
| Protections for WordPress, PHP, and SQL databases | No | Yes | Yes | 
| Advanced DDoS Protection for Layer 7 attacks | No | No | Yes | 
| Common Bots and AI-scraper control | No | No | Yes | 
| Targeted Bots | No | No | Add-on | 
| Fraud Control for login and sign-up pages | No | No | Add-on | 
| API Security and AI Security | No | No | Add-on | 
| Partner Managed Rules | No | No | No | 

The following table lists the firewall custom rules.

| Feature | Basic | Pro | Pro Plus | 
| --- | --- | --- | --- | 
| Rate limiting with a 5-minute window | No | Yes | Yes | 
| Geographic blocking and IP matching | No | Yes | Yes | 
| CAPTCHA, header insertion and custom responses | No | Yes | Yes | 
| String, SQL injection, XSS, and size matching | No | Yes | Yes | 
| Regex filtering and JavaScript challenge | No | No | Yes | 

The following table lists the firewall monitoring features.

| Feature | Basic | Pro | Pro Plus | 
| --- | --- | --- | --- | 
| Sampled requests | No | Yes | Yes | 
| Firewall request logs | Yes | Yes | Yes | 
| AI traffic analytics | No | Yes | Yes | 
| Request body inspection, up to | 16 KB | 16 KB | 64 KB | 
- Basic does not include customer-owned web ACLs (the resource that holds your firewall rules), so most firewall features are not available on Basic.
- On the Basic plan, Amplify pauses backends after 7 days of inactivity.

#### Costs covered by your plan

Your plan price covers the Amplify capacity in your allowances. This includes:
- CDN delivery of your apps, within your data transfer and CDN request allowances
- Server-side compute and builds, within your compute allowances
- The backend database, data API, and sign-in for your users, within your backend allowances

Your plan price does not cover:
- **AWS resources that you connect to your app** – For example, if you connect an Amazon S3 bucket or an Amazon Bedrock model, AWS bills you for that resource at its own rates.
- **Amazon Route 53** – If you use Route 53 with your app, for example to manage the DNS for a custom domain that you associate with an Amplify app, your plan doesn’t cover Route 53 costs such as hosted zones. AWS bills these at Route 53 rates. For details, see [Amazon Route 53 pricing](https://aws.amazon.com/route53/pricing/).
- **Amazon CloudWatch Logs** – Amplify sends your logs, such as runtime logs and access logs, to Amazon CloudWatch Logs in your AWS account. CloudWatch bills for them separately from your plan. The CloudWatch free tier includes 5 GB of log data each month, shared across ingestion, archive storage, and Logs Insights queries. CloudWatch bills usage above that at CloudWatch Logs rates. To lower the cost of access logs, use sampling to send only a percentage of requests to your logs, and set a shorter retention period. For details, see [Amazon CloudWatch pricing](https://aws.amazon.com/cloudwatch/pricing/) and [Access logs for your Amplify Gen 3 app](https://docs.aws.amazon.com/amplify/latest/userguide/using-access-logs.html).
- **Usage above your allowances, if you turn on overage** – Amplify bills this usage at pay-as-you-go rates. For more information about rates, see the [Amplify pricing page](https://aws.amazon.com/amplify/pricing/).

##### Firewall costs

Every plan includes always-on DDoS protection and the Amplify managed firewall. Pro and Pro Plus also include web ACLs and their firewall rules, within your plan quotas. A web ACL that your plan covers is dedicated to one app. You can’t reuse it for another app or for another AWS service. For more information, see [Custom firewall](https://docs.aws.amazon.com/amplify/latest/userguide/customize-your-app-firewall-custom.html). AWS bills the following at AWS WAF rates, in addition to your plan price:
- **AWS WAF resources that you create outside your plan** – AWS bills these at standard AWS WAF rates.
- **Premium AWS Managed Rules groups** – On Pro Plus, you can add these rule groups to your web ACL: Bot Control with targeted protection, Account Takeover Prevention, Account Creation Fraud Prevention, API Security, and AI Security. You pay AWS WAF rates for them, in addition to your plan price. For more information about rates, see [AWS WAF pricing](https://aws.amazon.com/waf/pricing/).

### Monthly usage allowances

#### What counts toward your usage allowance

Each allowance resets at the start of your billing cycle. Unused allowance does not carry over.

The following table lists what counts toward each allowance.

| Allowance | What counts | 
| --- | --- | 
| Compute duration | The CPU time that your app uses for server rendering, middleware, image optimization, and builds. Builds and server compute share one allowance. | 
| Compute memory | The memory that your app uses while its code runs, including builds, measured in GB-hours. | 
| CDN requests | The requests that the content delivery network (CDN) serves for your app. | 
| Data transfer | The data that Amplify sends out to the internet and within the AWS network for your app, including between AWS Regions. This includes data that your backend database sends out and data that VPC connectivity sends. Data sent in is free. | 
| Backend compute | The compute used by your backend. It covers your PostgreSQL database, data API, and authentication for your users. A Backend Compute Unit (BCU) is the unit of compute capacity that Amplify uses to scale backend resources dynamically. Each BCU combines approximately 2 GiB of memory with corresponding CPU and networking resources. If your backend is inactive for 5 minutes, it goes idle. When you access it again, it wakes up in seconds. BCU-hours are not metered while your backend is idle. | 
| Database storage | The data that your backend databases store, measured in GB-months. For example, holding 4 GB for a full month uses 4 GB-months. Holding 8 GB for 15 days uses the same 4 GB-months. Backend database storage counts toward your database storage allowance and is metered even if your backend is paused. | 

On Basic, each backend has its own backend compute allowance of up to 100 BCU-hours, across all of its branches. Database storage on Basic is up to 2 GB-months for the account, and up to 1 GB-month for each branch. On Pro and Pro Plus, all backends in your account share one allowance. There is no limit on the BCU-hours that one backend can use. On Pro and Pro Plus, each branch database can store up to 10 GiB; when one reaches it, Amplify pauses the backend.

#### What happens when usage exceeds an allowance

Each allowance is tracked separately. Reaching the limit of one does not affect the others. All allowances reset at the start of your next billing cycle. Delivery allowances and compute allowances behave differently.

##### Compute and backend allowances

Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/multi-environments.html

> **Deleting a branch is permanent**  
> `aws amplifygen3 branch delete` deletes the branch and its data for good. Check what a branch holds before you delete it.

| Allowance | When you exceed it | 
| --- | --- | 
| Compute duration and compute memory | Server-side compute pauses. Amplify blocks new builds, and you can’t create new apps, until your allowance resets. | 
| Backend compute | Amplify pauses the backend, and it stops serving its API. It stays paused until you run `aws amplifygen3 backend resume`. Run it after your allowance resets, you upgrade your plan, or you turn on overage. None of these resumes the backend by itself. The resume takes a few minutes. Amplify keeps your backend data while the backend is paused. For details, see [Resume a paused backend](https://docs.aws.amazon.com/amplify/latest/userguide/backend-capacity.html#backend-capacity-resume). | 
| Database storage | The GB-month allowance doesn’t pause the backend. Amplify pauses the backend when one branch database reaches the plan’s storage limit: 1 GiB on Basic, 10 GiB on paid plans. An allowance reset doesn’t clear it. To resume, delete the branch or move to a plan with a larger storage limit, then run `aws amplifygen3 backend resume`. Amplify keeps your backend data while the backend is paused. For details, see [Resume a paused backend](https://docs.aws.amazon.com/amplify/latest/userguide/backend-capacity.html#backend-capacity-resume). | 

Snippet taken from https://docs.aws.amazon.com/amplify/latest/userguide/backend-capacity.html

```bash
aws amplifygen3 backend resume --app my-app
```

On Pro and Pro Plus, you can turn on overage. With overage on, Amplify bills the usage above your allowance at pay-as-you-go rates, up to an overage cap that you set. For more information about rates, see the [Amplify pricing page](https://aws.amazon.com/amplify/pricing/). Overage is off by default. It is not available on Basic.

If you change your plan, overage turns off and your overage cap resets. Turn on overage again after the change.

The following table shows the overage rates. The same rates apply to Pro and Pro Plus.

| Dimension | Rate | 
| --- | --- | 
| Compute memory | USD $0.0159 per GB-hour | 
| Active CPU | USD $0.12 per vCPU-hour | 
| Backend capacity | USD $0.10 per BCU-hour | 
| Backend database storage | USD $0.125 per GB-month | 

##### Data transfer and CDN requests

Data transfer and CDN requests have no overage rate. Amplify doesn’t charge you for usage above these allowances, and it doesn’t slow your website down. Instead, when usage passes a limit, Amplify stops serving your website. It serves again when your allowance resets at the start of the next billing cycle, or when you upgrade your plan.

A CDN request is one request that the CDN serves for your app, such as a request for a page, an image, a script, or a style sheet. One page view usually makes several requests.

| Plan | Monthly allowance | Amplify stops serving your website when | 
| --- | --- | --- | 
| Basic | 1 million CDN requests, 100 GB data transfer | Usage in one billing cycle passes 1 million CDN requests or 100 GB. | 
| Pro | 1 million CDN requests, 1 TB data transfer | Usage in one billing cycle passes 3 million CDN requests or 3 TB, or usage stays above the allowance for 3 billing cycles in a row. | 
| Pro Plus | 10 million CDN requests, 50 TB data transfer | Usage in one billing cycle passes 30 million CDN requests or 150 TB, or usage stays above the allowance for 3 billing cycles in a row. | 

To keep your website serving, watch your usage and act before it reaches these limits. For how to check your usage, see [Monitor your usage](https://docs.aws.amazon.com/amplify/latest/userguide/pricing.html#pricing-monitor-usage).

A traffic spike can still use up your server-side compute and backend compute allowances, even if your data transfer and CDN requests stay within their allowances. For what happens then, see [Compute and backend allowances](https://docs.aws.amazon.com/amplify/latest/userguide/pricing.html#pricing-compute-backend-allowances).

##### When you need more data transfer or CDN requests

If your website needs more data transfer or CDN requests than Pro Plus includes, contact [AWS Support](https://aws.amazon.com/support) before you reach the limit.

#### Monitor your usage

To see each allowance in your plan and how much of it you have used in the current billing cycle, open the [Amplify usage page](https://console.aws.amazon.com/amplifygen3/plan/usage) in the AWS Management Console.

To see which activity uses your allowances, open the [AWS Cost Management console](https://console.aws.amazon.com/costmanagement/home).

### Manage your Amplify plan

Amplify subscribes your account to the free Basic plan by default. You can change your plan only in the Amplify console.

#### How a plan change affects your charges and allowances

Your billing cycle is the calendar month. Your plan renews on the 1st of each month at the full plan price, with new allowances. What you pay today for a plan change depends on the kind of change.

 **Basic to a paid plan** 

The first month on a paid plan is a partial month:
- Amplify prorates the plan price for the days left in the month.
- You get the full allowances of the paid plan, not a prorated share.
- Usage from the time that you were on Basic does not count against the allowances of the paid plan. Only usage after you subscribe counts.
- If you upgrade again in that same month, Amplify credits what you paid and charges the new plan from the day that you first subscribed to a paid plan, through the end of the month. There is one proration period for the month, not a new one for each change.

For example, you subscribe to Pro on the 16th of a 30-day month. Fifteen days remain, so you pay USD $10.00 today, which is 15/30 of USD $20. On the 1st of the next month, you pay the full USD $20.

 **One paid plan to another, in a later month** 

When you move from one paid plan to another in any month after your first paid month, Amplify does not prorate the price:
- The change takes effect at once. Amplify credits the full price of your current plan and charges the full price of the new plan, so you pay the difference. You pay the same amount whether you upgrade on the 2nd or on the 30th.
- You get the full allowances of the new plan right away. Amplify checks the usage of the current month against the new allowances.
- On the 1st of the next month, you pay the full price of the new plan and get new allowances.

For example, you upgrade from Pro to Pro Plus in a month after your first paid month. You pay USD $25 today, which is the difference between USD $45 and USD $20.

 **Downgrades** 

A downgrade takes effect on the 1st of the next month. Amplify does not refund part of the current month. You keep the allowances of your current plan until then. You can’t cancel a scheduled downgrade. For more information, see [Downgrade a plan](https://docs.aws.amazon.com/amplify/latest/userguide/pricing.html#pricing-downgrade).

#### Credits and spend limits

You can use AWS credits to pay for an Amplify plan. If your AWS account is on the free plan and doesn’t have enough AWS Free Tier credits for the plan change, the console asks you to upgrade to a paid AWS account.

If your account has a spend limit, Amplify blocks a plan purchase that would take your spend over the limit. The console shows this when you preview the purchase. Raise your spend limit, or choose a plan that costs less.

#### Subscribe to a plan

Use the Amplify console to subscribe to a paid plan.

 **To subscribe to a plan** 

1. Open the Amplify console at https://console.aws.amazon.com/amplify/.

1. In the navigation pane, choose **Amplify plan**.

1. Choose the **Manage plan** tab.

1. Choose the plan that you want. For example, choose **Upgrade to Pro**.

   The console opens a summary of the plan on the right. The summary shows the amount that you pay today. If you subscribe in the middle of a month, the amount is prorated for the days that remain. The summary also shows the date and amount of your next charge.

1. Under **Payment method**, select the payment method to use.

1. Choose **Upgrade to** *plan name*.

When you subscribe, you agree that your subscription renews each month at the plan price until you change your plan or close your account.

#### Upgrade a plan

Upgrade to a plan with larger allowances and more features.

 **To upgrade a plan** 

1. Open the Amplify console at https://console.aws.amazon.com/amplify/.

1. In the navigation pane, choose **Amplify plan**.

1. Choose the **Manage plan** tab.

1. On the card for the plan that you want, choose **Upgrade to** *plan name*. For example, choose **Upgrade to Pro Plus**.

   The console opens a summary of the upgrade on the right. The summary shows:
   - The price of the new plan.
   - A credit for the price of your current plan. In your first month on a paid plan, the credit is the prorated amount that you paid.
   - **Due today**, and the dates that it covers.
   - The date and amount of your next charge.

1. Under **Payment method**, select the payment method to use.

1. Choose **Upgrade to** *plan name*.

#### Downgrade a plan

Downgrade to a plan with smaller allowances. You can downgrade from Pro Plus to Pro, or from either plan to Basic.

You can downgrade only if your account uses only features that the new plan includes and stays within its limits. If your account uses a feature that the new plan doesn’t include, or goes over one of its limits, Amplify lists each violation and you can’t downgrade. After you resolve every violation, you can schedule the downgrade for the end of your billing cycle. While the downgrade is pending, the features and limits of the new plan apply, and you keep the allowances of your current plan until the downgrade takes effect.

Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/backend-backups.html

> **Warning:** When you delete the app, or remove the backend with `aws amplifygen3 deploy --allow-destroy`, Amplify deletes every database and its backups. Save a dump of the data that you want to keep first.

 **To downgrade a plan** 

1. Open the Amplify console at https://console.aws.amazon.com/amplify/.

1. In the navigation pane, choose **Amplify plan**.

1. Choose the **Manage plan** tab.

1. On the card for the plan that you want, choose **Downgrade to** *plan name*. For example, choose **Downgrade to Basic**.

   The console checks that your account fits the new plan. If it does not, the console shows that you can’t switch to the plan yet. It lists each violation. **Confirm downgrade** is not available until you resolve them. For example:
   - You have more apps or backends than the new plan allows. Delete the extra ones.
   - Your database storage is above the database storage limit of the new plan. Delete data to reduce your storage use.
   - You use a feature that the new plan does not include, such as a web ACL on Basic. Remove it.

     Change your account to fit the plan, and then choose **Check again**.

1. Review the summary on the right, and then choose **Confirm downgrade**.

The console schedules the downgrade for the end of your billing cycle. On the **Manage plan** tab, a **Pending plan change** message shows the date and time that the downgrade takes effect. While a downgrade is pending, you cannot change your plan again.

#### Cancel a plan

Amplify plans have no cancel option. To stop paying for a plan, downgrade to Basic. Basic is free.

### Permissions

To manage your plan, your IAM identity needs permissions for the actions in the following table.

<table>
<thead>
  <tr><th>Action</th><th>Used to</th></tr>
</thead>
<tbody>
  <tr><td colspan="2"> <b>Read</b> </td></tr>
  <tr><td> <code>user-subscriptions:GetCurrentPlanDetails</code> </td><td>Show your current plan in the console.</td></tr>
  <tr><td> <code>user-subscriptions:ListUsagesAndLimits</code> </td><td>Show your usage and the limits of your plan.</td></tr>
  <tr><td> <code>user-subscriptions:ListEntitlements</code> </td><td>List the allowances and features that your plan includes.</td></tr>
  <tr><td> <code>user-subscriptions:GetOverageConfig</code> </td><td>Show whether overage is on and the value of your overage cap.</td></tr>
  <tr><td> <code>payments:ListPaymentPreferences</code> </td><td>List your payment methods and your default payment method when you subscribe or upgrade.</td></tr>
  <tr><td> <code>payments:GetPaymentInstrument</code> </td><td>Get the details of the payment method that you choose.</td></tr>
  <tr><td> <code>pricing:GetProducts</code> </td><td>Get the plan prices that the console shows.</td></tr>
  <tr><td> <code>billing:GetSellerOfRecord</code> </td><td>Get the seller of record for your account when the console shows your plan.</td></tr>
  <tr><td> <code>user-subscriptions:GetPurchaseSession</code> </td><td>Check the status of a purchase.</td></tr>
  <tr><td> <code>amplifygen3:ListPlanViolations</code> </td><td>List the reasons that your account’s resources cannot move to a different plan. An empty list means that your account already fits the plan. The console uses this action to check your account when you downgrade.</td></tr>
  <tr><td colspan="2"> <b>Write</b> </td></tr>
  <tr><td> <code>user-subscriptions:CreatePurchaseSession</code> </td><td>Start a purchase when you subscribe to or upgrade a plan.</td></tr>
  <tr><td> <code>user-subscriptions:ConfirmPurchaseSession</code> </td><td>Confirm a purchase.</td></tr>
  <tr><td> <code>payments:CreatePaymentInstrument</code> </td><td>Authenticate and approve the payment method when you subscribe or upgrade.</td></tr>
  <tr><td> <code>user-subscriptions:CancelPurchaseSession</code> </td><td>Cancel a purchase that you have not confirmed.</td></tr>
  <tr><td> <code>user-subscriptions:SetOverageConfig</code> </td><td>Turn overage on or off and set your overage cap.</td></tr>
</tbody>
</table>

### Plan limits

The limits for apps, environments, backends, and firewall web ACLs depend on your plan. The values in the table are the maximum for each plan. Apps, backends, and concurrent backend branches are limits for your account. Environments are a limit for each app. Firewall rules are a limit for each web ACL. A new AWS account can start with lower limits, and AWS raises them as you use Amplify.

Amplify quotas are Region-specific, unless a quota says otherwise. Firewall limits, such as web ACLs and firewall rules, are global. Monthly usage allowances are global.

For the full list of quotas, the level that each one applies to, and the quotas that you can request an increase for, see [Quotas for AWS Amplify Gen 3](https://docs.aws.amazon.com/amplify/latest/userguide/quotas-chapter.html).

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/pricing.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/pricing.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Snippet taken from https://docs.aws.amazon.com/amplify/latest/userguide/backend-capacity.html: this page has no code; the snippet is the `backend resume` command that this page tells you to run.
- Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/multi-environments.html (retrieved 2026-12-24): the warning that deleting a branch is permanent is added before the table that says to delete a branch to resume a backend.
- Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/backend-backups.html (retrieved 2026-12-24): the warning about deleting the app or the backend is added before the downgrade procedure, which says to delete extra apps or backends.
- The table of IAM actions under Permissions is the HTML `<table>` of the source, unchanged.
- Source inconsistency: this page gives Basic no point-in-time recovery (`None`); https://docs.aws.amazon.com/amplify/latest/userguide/yml-specification-syntax.html (retrieved 2026-12-24) gives Basic a `database.backupRetentionDays` limit of 1 and says that this is also how far back you can restore the database.
- Source inconsistency: this page says that Amplify pauses the backend when it exceeds the backend compute allowance, without limiting this to one plan; https://docs.aws.amazon.com/amplify/latest/userguide/backend-capacity.html (retrieved 2026-12-24) lists using up the monthly BCU-hours as a pause on the free plan.
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; links are written as absolute URLs of the official pages; in-page links are written as absolute URLs of the source page; the wording is unchanged.

## Related

- [README](./README.md)
- [Quotas for AWS Amplify](./quotas-chapter.md)
- [Configuration reference](./yml-specification-syntax.md)
- [Capacity](../amplify-backend/backend-capacity.md)
- [Backups and restore](../amplify-backend/backend-backups.md)
