---
source: https://antigravity.google/docs/faq
---

# FAQ

Sign-in problems, eligibility and geographic availability, data collection, support, third-party software use under the Terms of Service, supported languages, worktrees, and sleep behavior.

## Signature / Usage

Running the unmodified CLI in headless mode (including calling it as a tool or subagent from another harness) is permitted:

```text
agy -p
```

### Why can't I sign in with my personal Google Account?

Personal Google Accounts (such as `@gmail.com` addresses) can use Google Antigravity on any plan, including the free tier. If sign-in fails, check the following: **Location** (your account must be associated with a country or territory where Antigravity is available); **Age** (Antigravity is unavailable to users under 18; you can verify your age to continue); **Account type** (work or school accounts managed by an organization, such as Google Workspace accounts, aren't personal Google Accounts).

### Can I use Antigravity with my Google Workspace account?

This applies to accounts on your own domain, such as `you@yourcompany.com`, that are managed through Google Workspace or Cloud Identity, including one-person companies. Google Workspace plans don't currently include Antigravity plans, higher rate limits, or AI credits, even if your organization subscribes to a Workspace plan with Gemini features. By default, a Workspace account signed in with **Continue with Google** gets a limited starter quota, unless your Workspace administrator has turned off access for individuals. Options: a personal Google Account (free plan or a Google AI Pro / Ultra subscription); your own Google Cloud project (sign in with your Workspace account, choose **Pay As You Go**, and pay per token at Google Cloud API pricing); Gemini Enterprise (your administrator sets up licenses).

### Why can't I sign in with my enterprise account?

If you use Antigravity through a Gemini Enterprise subscription, your organization's administrator must give your account access before you can sign in. Check: **Gemini Enterprise license** (select **Use Business Account** when you sign in; your administrator must assign you a license or the required IAM role); **AI developer tools** (may be turned off by default; your administrator must turn them on for the region where your subscription is provisioned); **Identity** (if your email address exists with more than one identity provider, sign in with the identity that matches your Gemini Enterprise license); **Product** (enterprise sign-in works in the Antigravity App, Antigravity CLI, and Antigravity IDE extensions, but not in the standalone Antigravity IDE).

### Why is my age unverified?

Currently, Antigravity is unavailable to users under 18. If you meet the minimum age requirement, you can verify your age (https://myaccount.google.com/age-verification) to continue using Antigravity.

### What is Google Antigravity's geographical availability?

Google Antigravity is available in the following countries and territories. If you're not in one of these countries or territories, you can't use Google Antigravity at this time. Check the country listed on the Google Terms of Service page; if it is the wrong country, you can submit a request to change your associated region (https://policies.google.com/country-association-form).

**Americas (51 countries and territories):** American Samoa, Anguilla, Antigua and Barbuda, Argentina, Aruba, The Bahamas, Barbados, Belize, Bermuda, Bolivia, Brazil, British Virgin Islands, Canada, Caribbean Netherlands, Cayman Islands, Chile, Colombia, Costa Rica, Curaçao, Dominica, Dominican Republic, Ecuador, El Salvador, Falkland Islands, Greenland, Grenada, Guatemala, Guyana, Haiti, Honduras, Jamaica, Mexico, Montserrat, Nicaragua, Panama, Paraguay, Peru, Puerto Rico, Saint Barthélemy, Saint Kitts and Nevis, Saint Lucia, Saint Pierre and Miquelon, Saint Vincent and the Grenadines, South Georgia, Suriname, Trinidad and Tobago, Turks and Caicos Islands, United States, Uruguay, U.S. Virgin Islands, Venezuela.

**Europe (47 countries and territories):** Albania, Armenia, Austria, Azerbaijan, Belgium, Bosnia and Herzegovina, Bulgaria, Croatia, Cyprus, Czech Republic, Denmark, Estonia, Faroe Islands, Finland, France, Georgia, Germany, Gibraltar, Greece, Guernsey, Hungary, Iceland, Ireland, Isle of Man, Italy, Jersey, Kosovo, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Montenegro, Netherlands, North Macedonia, Norway, Poland, Portugal, Romania, Serbia, Slovakia, Slovenia, Spain, Sweden, Switzerland, Ukraine (supported territories), United Kingdom.

**Africa (56 countries and territories):** Algeria, Angola, Benin, Botswana, Burkina Faso, Burundi, Cabo Verde, Cameroon, Central African Republic, Chad, Comoros, Côte d'Ivoire, Democratic Republic of the Congo, Djibouti, Egypt, Equatorial Guinea, Eritrea, Eswatini, Ethiopia, Gabon, The Gambia, Ghana, Guinea, Guinea-Bissau, Kenya, Lesotho, Liberia, Libya, Madagascar, Malawi, Mali, Mauritania, Mauritius, Morocco, Mozambique, Namibia, Niger, Nigeria, Republic of the Congo, Rwanda, Saint Helena, São Tomé and Príncipe, Senegal, Seychelles, Sierra Leone, Somalia, South Africa, South Sudan, Sudan, Tanzania, Togo, Tunisia, Uganda, Western Sahara, Zambia, Zimbabwe.

**Asia (44 countries and territories):** Bahrain, Bangladesh, Bhutan, British Indian Ocean Territory, Brunei, Cambodia, Christmas Island, Cocos (Keeling) Islands, Hong Kong, India, Indonesia, Iraq, Israel, Japan, Jordan, Kazakhstan, Kuwait, Kyrgyzstan, Laos, Lebanon, Macau, Malaysia, Maldives, Mongolia, Nepal, Oman, Pakistan, Palestine, Philippines, Qatar, Saudi Arabia, Singapore, South Korea, Sri Lanka, Taiwan, Tajikistan, Thailand, Timor-Leste, Türkiye, Turkmenistan, United Arab Emirates, Uzbekistan, Vietnam, Yemen.

**Oceania and Antarctica (27 countries and territories):** Antarctica, Australia, Cook Islands, Fiji, Guam, Heard Island, Kiribati, Marshall Islands, Micronesia, Nauru, New Caledonia, New Zealand, Niue, Norfolk Island, Northern Mariana Islands, Palau, Papua New Guinea, Pitcairn Islands, Samoa, Solomon Islands, Tokelau, Tonga, Tuvalu, U.S. Outlying Islands, Vanuatu, Wallis and Futuna.

### Why am I ineligible for a Google One AI plan?

The following regions do not currently have access to Google One AI plans: Antarctica, Brunei, Caribbean Netherlands, Curaçao, Democratic Republic of the Congo, Eswatini, Falkland Islands (Islas Malvinas), Faroe Islands, Greenland, Guernsey, Heard Island and McDonald Islands, Isle of Man, Jersey, Kosovo, Montenegro, New Caledonia, Pitcairn Islands, Republic of the Congo, Saint Barthélemy, Saint Helena, Ascension and Tristan da Cunha, Saint Kitts and Nevis, Saint Vincent and the Grenadines, São Tomé and Príncipe, South Georgia and the South Sandwich Islands, South Sudan, Sudan, The Gambia, Türkiye, United States Minor Outlying Islands, U.S. Virgin Islands, Wallis and Futuna.

### Other questions

- **What is Google Antigravity's stance on data collection?** Refer to the Terms of Service. You can opt out of data collection at any point from the **Settings** panel.
- **How do I sign in with a Google Cloud project?** To pay per token with your own Google Cloud project, follow Pay As You Go. To sign in with a Gemini Enterprise license, follow Antigravity in Gemini Enterprise.
- **How do I get support?** Check out the communities on the Support page.
- **How do I submit a legal notice or regulatory inquiry?** Use Google's Legal Troubleshooter (https://support.google.com/legal/troubleshooter/1114905?hl=en#ts=1115658).
- **What are the model rate limits?** Refer to the Plans documentation.
- **How do I upgrade to a paid Google AI plan?** Paid **Google AI Pro** and **Google AI Ultra** subscriptions include higher quota entitlements and additional frontier models that may not be included in free trials. **Free or Google AI Plus users**: subscribe to a paid Google AI Pro or Ultra plan on Google One. **Google AI Pro trial users**: submit a request to cancel your trial and switch to a paid Google AI Pro plan, or upgrade directly to a paid Google AI Ultra plan on Google One. For memberships through third-party partners, Pixel Pass, or Google Fi, learn how to manage third-party subscriptions.

### Can I use third-party software (such as Claude Code, OpenClaw, or OpenCode) with my Antigravity account?

Under the Terms of Service, you may not use Antigravity entitlements or credentials (such as OAuth tokens) directly inside third-party software, tools, or services outside the official Antigravity runtime. You also may not modify or bypass the Antigravity runtime, repurpose the Antigravity harness as a raw model proxy for an external agent loop or inference backend, or share, pool, or resell individual entitlements across multiple users.

Running the unmodified Antigravity harness through its supported interfaces is permitted, including wrapping it with a third-party UI (for example, via Agent Client Protocol), calling it as a tool or subagent from another harness, using the Antigravity CLI in headless mode, or configuring it through supported customization and extension mechanisms (such as custom agents, MCP servers, skills, rules, hooks, plugins, or supported prompt extensions).

Violations may result in suspension of your Antigravity access with an appeal path for re-enablement, and have no impact on your broader Google account. To connect a third-party coding agent directly to Gemini models outside Antigravity, use a Gemini API key from Google AI Studio or Gemini Enterprise Agent Platform.

### Can I use Antigravity CLI headless mode from another harness or share accounts?

Yes, running the unmodified Antigravity CLI in headless mode (`agy -p`), including calling it as a tool or subagent from another harness, is permitted under the Terms of Service. However, repurposing the Antigravity harness as a raw model proxy for an external agent loop or sharing, pooling, or reselling individual entitlements across multiple users is not permitted.

### What programming languages and frameworks does Google Antigravity support?

Any public text-based programming language or framework across the Antigravity App, Antigravity CLI, Antigravity IDE, and Antigravity IDE extensions. Supported languages and frameworks include: Angular, C, C++, C#, COBOL, Dart, FORTRAN, Go, Java, JavaScript, Kotlin, Node, PHP, PL/I, Python, React, Ruby, Rust, Spring, SQL and database procedural languages (such as PL/SQL and T-SQL), Swift / Objective-C, TypeScript, Visual Basic / VB.NET.

### Does Google Antigravity currently support worktrees?

Yes, you can use worktrees in the Antigravity App.

### What happens when my computer goes to sleep?

If an agent is running, Antigravity prevents your computer from sleeping.

## Notes

- Claude Code, OpenClaw and OpenCode are named in the source as third-party software that cannot reuse Antigravity credentials; they are separate products (see anthropic-claude-code*, opencode-usage skills). Antigravity's skills, rules, hooks and plugins are its own mechanisms.
- Source: https://antigravity.google/docs/faq (retrieved 2026-12-07)

## Related

- [Workspace accounts](./workspace-accounts.md)
- [Plans](./plans.md)
- [Enterprise sign-in](./enterprise-sign-in.md)
