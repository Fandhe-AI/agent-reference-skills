---
source: https://docs.aws.amazon.com/amplify/latest/userguide/customize-your-app-custom-domains-verify.html
---

# Check verification status

## Signature / Usage

After you add a domain to your AWS Amplify app in any mode, you can check its status.

### Check verification status in the console

1. Sign in to the Amplify console.

1. Choose an app.

1. In the left navigation pane, choose **Domains**.

   The list shows the **Status** of each domain.

1. Choose a domain name.

   The domain’s details show its status and activation progress. If the domain is still verifying, then the details also list the DNS records or nameservers to add. The details update automatically.

### Check verification status using the CLI

You can either run a single check on your domain name or wait until the domain finishes verifying.

The following AWS CLI command runs a single check:

```bash
aws amplifygen3 domain verify www.example.com
```

The command prints the status of the domain and exits with a matching code:
- `active` (exit code 0): the domain is live and serving traffic.
- `verifying` (exit code 10): the domain is still being set up. Check again later.
- `deleting` (exit code 11): Amplify is removing the domain.
- `error` (exit code 255): setup failed.

The following AWS CLI command waits until the domain is `active` or `error`. In a terminal, the default timeout is 10 minutes. In CI, or when an agent runs the command, the default is 60 seconds, and the command then exits with code 10 because the domain is still being set up. If you pass `--timeout` and the wait ends first, the command exits with code 255.

```bash
aws amplifygen3 domain verify www.example.com --watch
```

To change the timeout, pass `--timeout` with a duration such as `30s`, `5m`, or `1h`. The following AWS CLI command waits up to 15 minutes. Replace `www.example.com` with your domain name:

```bash
aws amplifygen3 domain verify www.example.com --watch --timeout 15m
```

To see the full state of a domain, including the environment, certificate status, redirect target, and any missing DNS records, run the following command:

```bash
aws amplifygen3 domain get www.example.com
```

Use `domain verify --watch` to wait for a domain before you deploy:

```bash
aws amplifygen3 domain verify www.example.com --watch && aws amplifygen3 deploy --env production
```

The deployment runs only if `domain verify` exits with code 0, which means that the domain is `active`.

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/customize-your-app-custom-domains-verify.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/customize-your-app-custom-domains-verify.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; links are written as absolute URLs of the official pages; the wording is unchanged.

## Related

- [README](./README.md)
