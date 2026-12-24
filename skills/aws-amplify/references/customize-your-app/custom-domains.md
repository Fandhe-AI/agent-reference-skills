---
source: https://docs.aws.amazon.com/amplify/latest/userguide/custom-domains.html
---

# Use a custom domain for your environment

## Signature / Usage

> [!NOTE]
> **Welcome to the new AWS Amplify**  
> Amplify now puts hosting, a Postgres database, and sign-in in one AWS account. Deploy from your terminal or from Git, check every change in a preview first, and roll back in one step if something breaks.  
> Looking for Amplify Hosting? See the [Amplify Hosting User Guide](https://docs.aws.amazon.com/amplify/hosting/userguide/welcome.html).

A custom domain connects a domain name you own (such as `www.example.com`) to one of your app’s environments. Instead of using the default AWS Amplify URL, your customers access your app through your own domain. The domain follows the environment’s active deployment, so promotions and rollbacks update what the domain serves without any DNS changes.

You can manage custom domains through the CLI or the Amplify console.

When you add a custom domain to an app, Amplify does the following:
- Maps the domain to the environment you specify. With the CLI, the default is `preview`.
- Provisions and renews an HTTPS certificate automatically through AWS Certificate Manager (ACM). For more information, see [Certificates](https://docs.aws.amazon.com/amplify/latest/userguide/custom-domains.html#certificates).
- Returns immediately after accepting the request. Amplify runs verification, DNS propagation, and certificate issuance asynchronously in the background.

Each domain is an independent entry within your app. For example, Amplify treats `example.com`, `www.example.com`, and `staging.example.com` as three separate domains with no parent-child hierarchy. A domain either serves one environment or redirects to another domain.

After your domain is active, you can change where it routes without modifying your DNS settings.

> [!NOTE]
> **Your backend trusts your custom domains**  
> If your app has a backend, the environment’s backend trusts the environment’s custom domains. Browser calls and sign-in from a custom domain need no `trustedOrigins` entry, and the managed sign-in page accepts a `redirectUri` on it. Adding or removing a custom domain updates the backend without a deployment. Another environment’s backend doesn’t trust the domain. For origins that Amplify doesn’t host, see [Auth configuration](https://docs.aws.amazon.com/amplify/latest/userguide/backend-auth-config.html).

### Domain requirements

Custom domains must meet the following requirements:
- A domain name can be 4 to 64 characters long, and can contain lowercase letters, numbers, hyphens, and dots.
- Wildcard domains, such as `*.example.com`, aren’t supported.
- A domain can belong to only one app in each AWS Region.
- You can connect a domain only to an environment that has a successful deployment.
- An app can have up to 100 custom domains. For more information, see [Quotas](https://docs.aws.amazon.com/amplify/latest/userguide/quotas-chapter.html).

### Choose how DNS is managed

Amplify supports three DNS modes. The mode determines who manages the DNS records for the domain.

| Mode | In the console | Use it when | 
| --- | --- | --- | 
| Route 53 | Picked automatically | The domain, or a domain above it, has a Route 53 hosted zone in the same AWS account. Amplify creates the DNS records for you. For more information, see [Use a Route 53 domain](https://docs.aws.amazon.com/amplify/latest/userguide/to-add-a-custom-domain-managed-by-amazon-route-53.html). | 
| Nameserver delegation |  **Amplify managed**  | You want Amplify to manage DNS for a domain that you registered elsewhere. Amplify creates a Route 53 hosted zone, and you add the nameservers that it provides at your domain registrar. | 
| External DNS |  **Manually managed**  | Your domain’s DNS stays with another provider, such as Cloudflare, GoDaddy, or Namecheap. You add the DNS records that Amplify provides at that provider. | 

### Add a domain in the console

1. Sign in to the Amplify console.

1. Choose an app.

1. In the left navigation pane, choose **Domains**.

1. Choose **Add custom domain**.

1. For **Domain name**, select one of your Route 53 domains from the list, or enter any domain that you own. Then choose **Select domain**.

1. If the domain isn’t in a Route 53 hosted zone in your account, choose a setup option, and then choose **Configure domain**:
   - Choose **Amplify managed** to use nameserver delegation.
   - Choose **Manually managed** to use external DNS.

1. For **Target**, do one of the following:
   - Choose **Connect to an environment**, and then select the environment. The console lists only environments that have a successful deployment. For an apex domain, such as `example.com`, you can also select **Also create www. subdomain**. With this option, you also get a `www.` subdomain that redirects to your domain.
   - Choose **Redirect to another domain**. For **Redirect type**, select **Found (302)**, **Temporary Redirect (307)**, **Moved Permanently (301)**, or **Permanent Redirect (308)**. For **Target domain**, choose one of the app’s active custom domains or Amplify domains.

1. Choose **Add domain**, or choose **Save and add another** to add the next domain.

The domain’s details open. Under **Activation progress**, Amplify shows each step, and the nameservers or DNS records to add if your mode needs them. The page updates as each step completes.

### Add a domain using the CLI

The following AWS CLI command adds `www.example.com` to the `production` environment. When you omit `--dns-type`, the CLI uses Route 53 if the domain, or a domain above it, has a public Route 53 hosted zone in your account. The most specific hosted zone wins, and private hosted zones are ignored. Otherwise, or if the lookup fails, it uses external DNS.

```bash
aws amplifygen3 domain add www.example.com --env production
```

The command returns as soon as the service accepts the request. To check progress, see [Check verification status](https://docs.aws.amazon.com/amplify/latest/userguide/customize-your-app-custom-domains-verify.html).

### Nameserver delegation

Use this mode when you registered your domain elsewhere but want Amplify to manage its DNS. Amplify creates a Route 53 hosted zone for the domain and returns its nameservers. You update the nameserver (NS) records at your registrar to point at them. After delegation is verified, Amplify manages all DNS records for the domain.

The CLI never picks nameserver delegation on its own. To use nameserver delegation, pass `--dns-type ns-delegation`:

```bash
aws amplifygen3 domain add example.com --env production --dns-type ns-delegation
```

After you run this command, update the NS records at your registrar to the nameservers that Amplify provides. In the console, the nameservers are under **Set up your name servers** in the domain’s details. DNS changes can take time to propagate, depending on your registrar.

### External DNS

Use this mode when an external provider, such as Cloudflare, GoDaddy, or Namecheap, manages your domain’s DNS.

Amplify gives you the DNS records to add at your provider, and detects them once they propagate. The records can include the following:
- A CNAME record for ACM certificate validation.
- A record that routes the domain’s traffic to Amplify.
- If the domain is already in use somewhere else, a TXT record that proves you own it.

The following AWS CLI command adds a domain with external DNS. The command prints the records to add.

```bash
aws amplifygen3 domain add www.example.com --env production --dns-type manual
```

To see the records again, run the following command. In the console, the records are in the domain’s details.

```bash
aws amplifygen3 domain get www.example.com
```

### Redirect a domain to another domain

A domain can redirect all of its traffic to another domain instead of serving an environment. For example, you can redirect `example.com` to `www.example.com`. The target must use HTTPS, and a domain can’t redirect to itself.

In the console, choose **Redirect to another domain** when you add or edit the domain, and choose the redirect type. With the CLI, `--redirect-to` creates a `301` redirect to another domain in the same app. The target must already be an active domain of the app. A redirect domain has no environment, so don’t pass `--env` with `--redirect-to`. To use a different status code, add `--status-code` with `302`, `307`, or `308`.

```bash
aws amplifygen3 domain add example.com --redirect-to www.example.com
```

To redirect paths within your site rather than a whole domain, see [Redirects and rewrites](https://docs.aws.amazon.com/amplify/latest/userguide/redirects.html).

### Certificates

Amplify issues an HTTPS certificate for each custom domain through AWS Certificate Manager (ACM), and renews it automatically. You can’t use your own certificate.
- If your domain has Certification Authority Authorization (CAA) records, they must allow Amazon to issue certificates for it. Otherwise, certificate issuance fails.
- A domain fails if certificate validation, DNS records, ownership verification, or nameserver delegation takes more than 72 hours. Fix the DNS records, and then choose **Retry** in the domain’s details in the console.

To see a domain’s certificate, open the domain’s details in the console. Under **HTTPS certificate**, the console shows the certificate’s status and its issuer.

### Change or remove a domain

To move a domain to another environment, or change its redirect, use `aws amplifygen3 domain edit`. In the console, choose **Domains**, choose the actions menu next to the domain, and then choose **Edit configuration**. The certificate and DNS records stay in place.

```bash
# Move a domain to the production environment
aws amplifygen3 domain edit www.example.com --env production
```

To remove a domain, run `aws amplifygen3 domain remove www.example.com`, or choose **Delete** from the domain’s actions menu in the console. In the console, deleting a domain also deletes any domains that redirect to it. Traffic to the environment then continues on its Amplify URL. For Route 53 domains, Amplify removes the DNS records that it created. For external DNS, remove the records at your provider.

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/custom-domains.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/custom-domains.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; links are written as absolute URLs of the official pages; the wording is unchanged.
- Omitted: the **Work with custom domain names** section at the end of the source page, which only introduces the child pages.

## Related

- [README](./README.md)
- [Use a Route 53 domain](./to-add-a-custom-domain-managed-by-amazon-route-53.md)
- [Check verification status](./customize-your-app-custom-domains-verify.md)
- [Redirects and rewrites](./redirects.md)
