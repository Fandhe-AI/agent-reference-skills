---
source: https://antigravity.google/docs/workspace
---

# Antigravity for Google Workspace Accounts

Gemini Team plans, pay-as-you-go and other options for accounts on your own domain managed through Google Workspace or Cloud Identity.

## Signature / Usage

Snippet taken from https://antigravity.google/docs/install?tab=cli (signing in from the shell):

```bash
agy login
```

Use Google Antigravity with your Google Workspace `@yourcompany.com` account—no Google Cloud project required. A Workspace administrator can enable Antigravity in the **Gemini Admin Console (https://gemini.admin.google.com)** using **Gemini Team plans**, **Pay-as-you-go** prepaid credits, or both stacked together _(standard Google Workspace subscriptions don’t bundle Antigravity usage automatically)_:

- **Gemini Team plans**: Predictable per-user quotas (**Team Standard** or **Team Premium**, up to 200 seats), with or without Google Workspace.
- **Pay-as-you-go (prepaid credits)**: Shared prepaid credits with no seat fee or seat caps for eligible Google Workspace organizations.

### Gemini Team plans

Prefer predictable per-seat usage instead of (or stacked with) Workspace pay-as-you-go? Subscribe directly and manage seats in the Gemini Admin Console—no Google Cloud setup required:

- **Buy Team Standard (https://workspace.google.com/solutions/routing?uj=agy&uj=entrypoint-xpaxs-agymarketinggtstandard)** or **Buy Team Premium (https://workspace.google.com/solutions/routing?uj=agy&uj=entrypoint-xpaxs-agymarketinggtpremium)** (5x more usage; see Plans and pricing).
- **Shared per-user quota**: Each seat includes a per-user quota shared between Antigravity and Gemini agent.
- **Terms and privacy**: Governed by the Antigravity Terms of Service and Google Privacy Policy; by default, data processed by Antigravity in Gemini Team plans is not used to train AI models.

See **Gemini Team plans** for full setup steps, included models, and compliance scope.

### Onboarding workflow

Select your role to sign in or set up Antigravity for your organization:

#### For developers

##### Sign in with a work account

1. **Install a supported client**

    Download the Antigravity App, install the Antigravity CLI, or add an IDE extension.

2. **Sign in with your `@yourcompany.com` account**

    - **Antigravity App**: Click **Continue with Google** and sign in with your `@yourcompany.com` account.
    - **Antigravity CLI (`agy`)**: Run `agy`, select **Continue with Google**, and sign in with your `@yourcompany.com` account. Run `/logout` first if you need to switch accounts.
    - **IDE extensions**: Click **Sign In** and complete browser sign-in with your `@yourcompany.com` account.

3. **Confirm or request your plan**

    | What you see | What to do |
    | --- | --- |
    | **Single plan** | Antigravity selects your Workspace plan automatically—no action needed. |
    | **Multiple plans** | On **Select plan**, pick **`<Tier name> for <Organization>`** under **Your plans** (for example, **Google Workspace Business Standard for acme.com** or **Google AI Expanded Access for acme.com**) and click **Next**. |
    | **No plan found** | Click **Get access through my organization** (or **Request access**) to email your Workspace super administrator, or click **Use a Google Cloud project ID** to connect a Google Cloud project or Gemini Enterprise license. Once pay-as-you-go and prepaid credits are enabled, reopen Antigravity or open **Settings > Account > Manage**. |

4. **Accept the data-use notice**

    On your first business sign-in, review **Terms of Service & Data Use** and click **Continue**. Prompts and responses aren’t used to train models.

##### Manage your plan later

- **Switch plans or projects**: Open **Settings > Account** in the Antigravity App and click **Manage** next to **Your plan**.
- **When credits run out**: Ask your Workspace administrator to add prepaid credits or turn on auto-reload.
- **Available models**: See Supported models below for included Gemini 4 models and administrator-managed third-party models.

##### Start building

Once you’re signed in, explore core Antigravity workflows—or try a guided walkthrough in Learn with Antigravity.

#### For administrators

##### Set up pay-as-you-go

Pay-as-you-go is off by default. Before starting, confirm in the Google Admin console (https://admin.google.com) that **Google Cloud Platform** (and Additional Google services, where applicable) is turned on for your users.

Complete these steps as a Workspace super administrator:

1. **Open Usage & spend**

    Sign in to the **Gemini Admin Console (https://gemini.admin.google.com)** and select **Usage & spend** in the left navigation (or click **Manage** next to **Manage pay-as-you-go usage** on **Home** or **Developer tools > Antigravity**, if shown).

    - You can also start from **Get started** on Plans and pricing or the link in a user’s access-request email.
    - Seeing an availability notice such as `"Antigravity is not currently available in your subscription."`? See Pay-as-you-go isn’t available for alternative paths.
2. **Turn on pay-as-you-go**

    Toggle on **Pay-as-you-go usage** (or **Pay-as-you-go** on the onboarding page). Billing setup can take up to a minute.

3. **Buy prepaid credits**

    Click **Buy credits** and complete your purchase using your Workspace payment profile.

    - **Terms**: Usage is governed by the Antigravity Terms of Service (company data is not used to train AI models by default); prepaid credit purchases are governed by the Supplemental Paid Credit Terms (https://cloud.google.com/terms/supplemental-paid-credit).
    - **Billing entity**: Charges come from the Google Cloud contracting entity (https://cloud.google.com/terms/google-entity) for your billing country, which in some countries differs from your Google Workspace billing entity.
    - **Existing Cloud Billing accounts**: You can’t link an existing Cloud Billing account here—to bill a Google Cloud project instead, see Gemini API.
4. **Set up auto-reload (optional)**

    Turn on **auto reload** and set a **monthly maximum** so credits replenish automatically within your budget.

5. **Review Antigravity policies (optional)**

    Open **Developer tools > Antigravity** (`gemini.admin.google.com/antigravity` (https://gemini.admin.google.com/antigravity)) to configure permission presets, browser access, MCP servers, and model availability.

6. **Notify your users**

    Allow up to **15 minutes** for initial access to activate (and up to **5 minutes** after credit top-ups). Notify any users who requested access so they can sign in with **Continue with Google**—access requests email super administrators directly without creating an approval queue.

Enabling or disabling Antigravity access

Turn Antigravity on or off in the Google Admin console (https://admin.google.com) under **Apps > Additional Google services > Google Cloud Platform > AI developer tools settings** by allowing or blocking **AI developer tools** (enabled by default unless an administrator has already turned it off). Security, feature, and model policies remain in the Gemini Admin Console. Don’t disable the **Gemini Enterprise** service in the Google Admin console solely to turn off Antigravity.

##### Configure Antigravity settings and monitor spend

Workspace pay-as-you-go shares the **Gemini Admin Console** (`gemini.admin.google.com/antigravity`) with **Gemini Team** plans and certain **Gemini Enterprise** plans not managed in the Google Cloud console. See the full guide for:

- **Service access**: Turning **AI developer tools** access on or off in the Google Admin console (https://admin.google.com).
- **Security & local policies**: **Permission preset** (**Request Review**, **Auto**, or **Turbo**), **Browser** and **MCP servers** allowlists, and locked-off telemetry.
- **Remote features**: **Remote Control** and **Hosted remote agents** (both off by default), plus **Remote agent permission preset**.
- **Model availability**: **Allowed models** controls for first-party Gemini and third-party partner models.
- **Usage & spend**: Prepaid credit balances, **Buy credits**, auto-reload monthly spend limits, and credit terms.

### Supported models

**Gemini Team plans** and **Google Workspace pay-as-you-go** include these models, subject to your administrator’s **Allowed models** setting in **Developer tools > Antigravity**:

- **Gemini Carbon**, **Gemini Helium**, **Gemini Hydrogen**, and **Gemini Neon**
- **Orchestrator**: Available automatically in the App and CLI under **All Gemini models** or **All models, including third-party models**, with custom planner and executor selection in local sessions on **Antigravity App `v2.40.0+`** and **CLI `v1.5.28+`**.
- **Claude Sonnet 5.5 (thinking)** and **Claude Opus 5.5 (thinking)**: Billed from your organization’s prepaid credit balance.

**Gemini Argon** and **Gemini 3.8 Flash** are available on Gemini Enterprise only.

Third-party models on work and business accounts

On **Gemini Team plans**, base plan quota covers Google Gemini models—third-party models require **pay-as-you-go** with prepaid credits (pay-as-you-go and third-party models aren’t available during free trial periods). For full requirements across work and business accounts (as distinct from personal Google One plans), see How do I access third-party models with a work account?.

### Google Workspace for Education

Eligible **18+** Google Workspace for Education users can access Antigravity in three ways:

- **Free tier**: Sign in with your Education account where allowed by your institution.
- **Paid individual plans**: Sign in with a personal `@gmail.com` account to subscribe to **Google AI Pro** or **Google AI Ultra** (see Plans).
- **University labs and departments**: Connect a Google Cloud project or API key or deploy Gemini Enterprise in the Google Cloud console.

Gemini Admin Console pay-as-you-go isn’t available for **Google Workspace for Education**, and K–12 or under-18 accounts aren’t eligible to use Antigravity.

## Options / Props

### Pay-as-you-go eligibility

While **Gemini Team plans** are open to any business, Workspace pay-as-you-go with prepaid credits has specific subscription requirements:

| Status | Google Workspace subscriptions & capabilities |
| --- | --- |
| **Eligible** | Paid, card-paying Google Workspace **Business** (Starter, Standard, Plus) and **Enterprise** (Starter, Standard, Plus) subscriptions (or the **Google AI Expanded Access** add-on) purchased directly online in supported regions, with **no seat cap**. |
| **Not eligible** | Invoiced (offline terms), reseller-managed, non-card payment methods (such as PayPal or SEPA), free trials, and Education, Nonprofit, Frontline, or Essentials editions. |
| **Compliance boundary** | Doesn’t support BYOID / Workforce Identity Federation, regional data residency (DRZ), VPC Service Controls, self-serve Cloud Audit Logs (or CMEK on Cloud Logging buckets), or Google Cloud compliance offerings (https://cloud.google.com/security/compliance) such as HIPAA. |

- **Terms and privacy**: Governed by the Antigravity Terms of Service and Google Privacy Policy; by default, data processed by Antigravity using prepaid credits is not used to train AI models.

If your organization falls outside these requirements, deploy Gemini Enterprise plans on Google Cloud or connect a Google Cloud project via the Gemini API instead.

### Accounts and supported clients

| Category | Details |
| --- | --- |
| **Verified work accounts** | Domain- or email-verified `@yourcompany.com` accounts. `@gmail.com` accounts (including personal and Google Workspace Individual) use individual plans. |
| **Supported clients** | **Antigravity App**, **Antigravity CLI (`agy`)**, and **IDE extensions** (VS Code, Visual Studio, Eclipse, JetBrains IDEs, Android Studio, Zed, Xcode). |
| **Built-in browser** | **Workspace pay-as-you-go** and **Gemini Team plans** include the built-in browser and browser agent in the Antigravity App, enabled by default unless turned off in the Gemini Admin Console. Free-tier or unmanaged Google Workspace accounts (without Workspace pay-as-you-go, Gemini Team, Gemini Enterprise, or a connected Google Cloud project) don’t include the built-in browser and use `/browser` with local Google Chrome (`v144+`). |
| **Remote features** | **Remote Control** and **Remote Agents** (`antigravity.google.com/remote` and Antigravity Mobile on Android, iOS, iPadOS) are available on pay-as-you-go or eligible Gemini Team plans once enabled by an admin (off by default; see remote feature requirements). |
| **Not supported** | Standalone **Antigravity IDE** is personal Google Accounts only; **Antigravity Web** and **Antigravity Mobile** aren’t supported for **Gemini Enterprise** accounts. |

How credits work alongside other plans

Workspace prepaid credits don’t cover **Google AI Studio** (which requires a Google Cloud Billing account). Existing Gemini Enterprise licenses and Google Cloud project billing continue to work alongside Workspace plans.

## Notes

- Source: https://antigravity.google/docs/workspace (retrieved 2026-12-23). Images and on-page navigation links are not reproduced.
- Tables with added or changed rows re-synced with https://antigravity.google/docs/workspace (retrieved 2026-12-26).

## Related

- [Pay as you go](./pay-as-you-go.md)
- [Plans](./plans.md)
- [Enterprise sign-in](./enterprise-sign-in.md)
