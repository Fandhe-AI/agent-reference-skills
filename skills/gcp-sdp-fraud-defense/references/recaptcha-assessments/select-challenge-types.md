---
source: https://docs.cloud.google.com/recaptcha/docs/select-challenge-types
---

# Select Challenge Types

The types of Google Cloud Fraud Defense (formerly reCAPTCHA Enterprise) verification challenges you can integrate into your websites or applications to distinguish humans from automated threats: visual, audio, and QR code challenges. The QR code challenge is in Preview.

## Signature / Usage

### Challenge types

- **Visual**: users read the prompt and select the image squares in a grid that match it (for example, with traffic lights); users might be presented with additional images.
- **Audio**: an accessibility option for users who cannot or prefer not to complete a visual challenge; works with major screen readers such as ChromeVox, JAWS, NVDA, and VoiceOver. Users play or download an audio snippet and enter the numbers that they hear.
- **QR code (Preview)**: an AI-resistant, mobile-centric verification. The browsing device displays a QR code; the user scans it with a mobile phone and performs verification in the trusted execution environment of the mobile device. Android devices have the verification software built in; iOS devices use Apple App Clips. On mobile browsers and WebViews the QR code is replaced with a button that directly starts the mobile verification flow.
  - Android: prerequisite Google Play services version 25.41.30 or later; scan the QR code, press **Confirm verification**, press **Done**.
  - iOS: prerequisites iOS 16 or later and the reCAPTCHA app (Apple App Store) or iOS App Clip; scan the QR code, press **Done**.

### Challenge difficulty levels

When a challenge is triggered (for example, when a challenge policy rule matches), Fraud Defense begins with a visual challenge; users can switch to an audio challenge from the verification widget. The configured difficulty level applies directly to visual challenges and maps to audio challenges as follows. Difficulty levels don't apply to QR code challenges.

- **Easy (`USABILITY`)**: easy visual challenge; easy audio challenge if the user switches.
- **Medium (`BALANCE`)**: medium visual challenge; easy audio challenge if the user switches, because a medium difficulty level is not available for audio challenges.
- **Hard (`SECURITY`)**: hard visual challenge; hard audio challenge if the user switches.

Snippet taken from https://docs.cloud.google.com/recaptcha/docs/create-key-website (sample response of a score-based web key; the difficulty level of a key is its `webSettings.challengeSecurityPreference` field). It is shown as `text` because `DOMAINS` is an unquoted placeholder.

```text
{
  "name": "projects/project-id/keys/6Ldqgs0UAAAAAIn4k7YxEB-LwEh5S9-Gv6IIWB8m",
  "displayName": "DISPLAY_NAME",
  "webSettings": {
    "allowAllDomains": false,
    "allowedDomains": [
      DOMAINS
    ],
    "allowAmpTraffic": false,
    "integrationType": "SCORE",
    "challengeSecurityPreference": "CHALLENGE_SECURITY_PREFERENCE_UNSPECIFIED"
  }
}
```

## Notes

- Source: https://docs.cloud.google.com/recaptcha/docs/select-challenge-types (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/recaptcha/docs/create-key-website
- In the recaptchaenterprise v1 Discovery document, `challengeSecurityPreference` takes `USABILITY`, `BALANCE` or `SECURITY` (or `CHALLENGE_SECURITY_PREFERENCE_UNSPECIFIED`) and "should only be specified for `IntegrationType` CHECKBOX (defaults to BALANCE), INVISIBLE (defaults to USABILITY), or POLICY_BASED_CHALLENGE (defaults to USABILITY)". The gcloud flag is `--security-preference` (https://docs.cloud.google.com/sdk/gcloud/reference/recaptcha/keys/create).
- Preview: the QR code challenge is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA products and features are available "as is" and might have limited support.
- To use QR code challenges, contact the Fraud Defense team at fraud-defense@google.com and provide the Universal key for your project so it can be added to the QR code allowlist.
- Challenge type selection is not supported: you cannot choose to serve an audio challenge initially when a rule matches.
- With Policy Engine you can create custom rules (`challenge_rule_groups`, see https://docs.cloud.google.com/recaptcha/docs/reference/rest/v1/Policy#ChallengeRuleGroup) to deterministically trigger challenges based on request conditions (https://docs.cloud.google.com/recaptcha/docs/challenge-policies#condition-syntax).

## Related

- [create-assessment-website.md](./create-assessment-website.md)
- [interpret-assessment-website.md](./interpret-assessment-website.md)
