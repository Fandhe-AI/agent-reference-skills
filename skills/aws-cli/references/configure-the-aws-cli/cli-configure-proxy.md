---
source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-proxy.html
---

# Using an HTTP proxy for the AWS CLI

## Signature / Usage

To access AWS through proxy servers, you can configure the `HTTP_PROXY` and `HTTPS_PROXY` environment variables with either the DNS domain names or IP addresses and port numbers that your proxy servers use.

### Using the examples

> [!NOTE]
> The following examples show the environment variable name in all uppercase letters. However, if you specify a variable twice using different cases, the lowercase letters take precedence. We recommend that you define each variable only once to avoid system confusion and unexpected behavior.

The following examples show how you can use either the explicit IP address of your proxy or a DNS name that resolves to the IP address of your proxy. Either can be followed by a colon and the port number to which queries should be sent.

#### Linux or macOS

```
$ export HTTP_PROXY=http://{{10.15.20.25:1234}}
$ export HTTP_PROXY=http://{{proxy.example.com:1234}}
$ export HTTPS_PROXY=http://{{10.15.20.25:5678}}
$ export HTTPS_PROXY=http://{{proxy.example.com:5678}}
```

#### Windows Command Prompt

**To set for all sessions**

```
C:\> setx HTTP_PROXY http://{{10.15.20.25:1234}}
C:\> setx HTTP_PROXY http://{{proxy.example.com:1234}}
C:\> setx HTTPS_PROXY http://{{10.15.20.25:5678}}
C:\> setx HTTPS_PROXY http://{{proxy.example.com:5678}}
```

Using [`setx`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/setx) to set an environment variable changes the value used in command prompt sessions that you create after running the command. It does ***not*** affect the current command prompt session or other command shells that are already running at the time you run the command; use `set` to also change the current session.

**To set for current session only**

Using [`set`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/set_1) to set an environment variable changes the value used until the end of the current command prompt session, or until you set the variable to a different value.

```
C:\> set HTTP_PROXY=http://{{10.15.20.25:1234}}
C:\> set HTTP_PROXY=http://{{proxy.example.com:1234}}
C:\> set HTTPS_PROXY=http://{{10.15.20.25:5678}}
C:\> set HTTPS_PROXY=http://{{proxy.example.com:5678}}
```

### Authenticating to a proxy

> [!NOTE]
> The AWS CLI doesn't support NTLM proxies. If you use an NTLM or Kerberos protocol proxy, you might be able to connect through an authentication proxy like [Cntlm](http://cntlm.sourceforge.net).

The AWS CLI supports HTTP Basic authentication. Specify the username and password in the proxy URL, as follows.

#### Linux or macOS

```
$ export HTTP_PROXY=http://{{username:password@proxy.example.com:1234}}
$ export HTTPS_PROXY=http://{{username:password@proxy.example.com:5678}}
```

#### Windows Command Prompt

**To set for all sessions**

```
C:\> setx HTTP_PROXY http://{{username:password@proxy.example.com:1234}}
C:\> setx HTTPS_PROXY http://{{username:password@proxy.example.com:5678}}
```

**To set for current session only**

```
C:\> set HTTP_PROXY=http://{{username:password@proxy.example.com:1234}}
C:\> set HTTPS_PROXY=http://{{username:password@proxy.example.com:5678}}
```

### Using a proxy on Amazon EC2 instances

If you configure a proxy on an Amazon EC2 instance launched with an attached IAM role, ensure that you exempt the address used to access the [instance metadata](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-metadata.html). To do this, set the `NO_PROXY` environment variable to the IP address of the instance metadata service, 169.254.169.254. This address does not vary.

#### Linux or macOS

```
$ export NO_PROXY=169.254.169.254
```

#### Windows Command Prompt

**To set for all sessions**

```
C:\> setx NO_PROXY 169.254.169.254
```

**To set for current session only**

```
C:\> set NO_PROXY=169.254.169.254
```

### Troubleshooting

If you come across issues with the AWS CLI, see [Troubleshooting errors for the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-troubleshooting.html) for troubleshooting steps. For the most relevant troubleshooting steps, see [SSL certificate errors](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-troubleshooting.html#tshoot-certificate-verify-failed).

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-proxy.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-proxy.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20)
- Mechanical change: the source's tabbed sections are written as headings (the separator lines `------` and the tab markers are removed); the text under each tab is unchanged.
- Mechanical change: the page-internal links are written as absolute URLs of this page, list-marker and link-text spacing is normalized to satisfy markdownlint, and the Topics list is omitted; the text is unchanged.
- Mechanical change: the source's bold callout labels (Note, Important, Warning) are written as GitHub alerts (`> [!NOTE]` etc.); the text is unchanged.
- The proxy URL in the examples is a placeholder; credentials in a proxy URL remain in environment variables and shell history in plain text, so do not write real values into scripts or repositories.
- Corrected from the official docs: the source says `setx` changes the value in the current command prompt session; it does not. `setx` takes effect only in sessions started afterwards, so use `set` for the current session.
- Mechanical change: links that the Markdown twin wraps whole in a code span (a backtick before the opening bracket and after the closing parenthesis, so the link is not rendered) are written as links whose text is code-formatted, as on the rendered page; the text is unchanged.

## Related

- [configure-the-aws-cli](./README.md)
- [Configuration and credential file settings in the AWS CLI](./cli-configure-files.md)
- [Configuring environment variables for the AWS CLI](./cli-configure-envvars.md)
- [Command line options in the AWS CLI](./cli-configure-options.md)
- [Configuring command completion in the AWS CLI](./cli-configure-completion.md)
- [AWS CLI retries in the AWS CLI](./cli-configure-retries.md)
- [Using endpoints in the AWS CLI](./cli-configure-endpoints.md)
