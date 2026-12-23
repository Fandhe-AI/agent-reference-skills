# Developer Account (Partner Center)

Opening a Microsoft Store developer account in Partner Center, the first prerequisite for publishing apps.

## Signature / Usage

Two account types:

- **Individual account** — for independent developers, hobbyists, or those distributing apps not related to a business/trade/profession. Requires MSA sign-in and identity verification (government ID + selfie).
- **Company account** — for businesses, organizations, freelancers acting in a professional capacity. Requires business verification (DUNS number or official business documents) and employment verification (work email matching the organization's domain).

Entry point: `https://storedeveloper.microsoft.com` → "Get started" → choose account type → sign in with MSA (individual) or MSA/Microsoft Entra ID work account (company) → complete verification → land on Partner Center "Apps & Games overview" page.

## Options / Props

| Account type | Verification | Sign-in | Fee |
|---|---|---|---|
| Individual | Government ID + selfie | Personal Microsoft account (MSA) only | None |
| Company | DUNS number or business documents, plus work-domain email | MSA or Microsoft Entra ID work account | None |

## Notes

- No registration fees for either account type via the new onboarding flow.
- Changing an account from Individual to Company is **not** supported; a new Company account must be created.
- Company account onboarding via Entra ID is **tenant-wide**: all users in the tenant are marked as having an active developer account, but only the completing user gets Owner permissions by default; other users need roles assigned via Partner Center → Account settings → User management.
- Manual document review for company verification can take 2-5 business days; up to three verification appeals are allowed per verification type.
- After account creation, propagation across Partner Center can take up to 30 minutes before app submission becomes available.
- Start registration and verification when you start building the app, not when it is ready to ship: you cannot submit until the account is created and verified. Many steps complete within seconds to a minute; manual review typically takes 2-5 business days. Company accounts must pass mandatory due diligence before business and employment verification can continue.
- Publishing updates from the command line (Microsoft Store Developer CLI) needs a Microsoft Entra ID tenant associated with the Partner Center account and sign-in with Entra ID credentials, not a personal Microsoft account.
- Enter details that match your documents: changing key details later (company name, address, email domain) restarts verification.
- If verification stalls or is rejected: check the **Verification summary** page and email for required actions, upload current official documents that match the entered details, and if it cannot be resolved in Partner Center, raise a support ticket (`https://aka.ms/windowsdevelopersupport`).
- The source states that a person must complete registration, verification, and acceptance of agreements.
- Source: https://learn.microsoft.com/en-us/windows/apps/publish/prepare-developer-account (ms.date 2026-11-10, windows-dev-docs `9faccce`; fetched 2026-12-23).

## Related

- [Reserve App Name](./reserve-app-name.md)
- [Create App Submission](./create-app-submission.md)
