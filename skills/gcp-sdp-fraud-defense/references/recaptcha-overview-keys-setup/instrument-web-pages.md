---
source: https://docs.cloud.google.com/recaptcha/docs/instrument-web-pages
---

# Install score-based keys on web pages

Install a score-based key (no challenge) on a website with the reCAPTCHA JavaScript API so interactions produce a reCAPTCHA response token. After the token is generated, create an assessment within two minutes to receive a score.

## Signature / Usage

Prerequisites: prepare the environment, and create a score-based key (or copy the ID of an existing one with the console, `projects.keys.list`, or `gcloud recaptcha keys list`). Install the key in forms, in actions (user interactions) and in the background of all webpages; including reCAPTCHA on every page helps the risk model.

### Load the JavaScript API

Add the JavaScript API with your score-based key within the `<head></head>` element:

```html
<head>
<script src="https://www.google.com/recaptcha/enterprise.js?render=KEY_ID"></script>
....
</head>
```

- reCAPTCHA uses the browser's language by default. To specify a different language, use the `hl=LANG` attribute in your script, for example `<script src="https://www.google.com/recaptcha/enterprise.js?hl=fr"></script>` for French.
- To specify a location for the badge, use `badge=LOCATION` as a query parameter in the script tag, for example `www.google.com/recaptcha/enterprise.js?render=KEY_ID&badge=bottomleft`. By default the location is `bottomright`; the other possible values are `inline` and `bottomleft`.

### Add verification on a user interaction

Use `grecaptcha.enterprise.ready()` so `execute()` runs after the library loads; call `grecaptcha.enterprise.execute()` on each protected interaction with a meaningful `action`:

```html
<script>
function onClick(e) {
  e.preventDefault();
  grecaptcha.enterprise.ready(async () => {
    const token = await grecaptcha.enterprise.execute('KEY_ID', {action: 'LOGIN'});
    // IMPORTANT: The 'token' that results from execute is an encrypted response sent by
    // reCAPTCHA to the end user's browser.
    // This token must be validated by creating an assessment.
    // See https://cloud.google.com/recaptcha/docs/create-assessment
  });
}
</script>
```

### Add reCAPTCHA on an HTML button

Define a callback to handle the token:

```html
<script>
   function onSubmit(token) {
     document.getElementById("demo-form").submit();
   } // Use `requestSubmit()` for extra features like browser input validation.
</script>
```

Add attributes to the button:

```html
<button class="g-recaptcha"
data-sitekey="KEY_ID"
data-callback="onSubmit"
data-action="submit">Submit</button>
```

To specify a location for the badge, use the `data-badge=LOCATION` attribute on the element that has `class=g-recaptcha` (same default and values as `badge`).

## Notes

- Token verification must happen on your backend: submit the token to `projects.assessments.create` within two minutes and interpret the assessment. Client-side calls alone do not protect the application.
- The `action` given to `execute()` is returned in the assessment. Verify that it matches the expected action (for example `login` on the login page); a mismatch indicates an attacker is falsifying actions.
- For form submission via the button, the `g-recaptcha-response` POST parameter contains the response token. A `disabled` `g-recaptcha` button is enabled when reCAPTCHA is loaded.
- For WAF action-token keys, attach the token to a predefined request header instead of creating an assessment (https://docs.cloud.google.com/recaptcha/docs/implement-tokens#action-token).
- The sample token string and the sample demo page are omitted. Language codes: https://docs.cloud.google.com/recaptcha/docs/language.
- Source: https://docs.cloud.google.com/recaptcha/docs/instrument-web-pages (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-key-website.md](./create-key-website.md)
- [choose-key-type.md](./choose-key-type.md)
- [keys.md](./keys.md)
