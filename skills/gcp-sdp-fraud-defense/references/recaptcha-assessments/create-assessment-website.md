---
source: https://docs.cloud.google.com/recaptcha/docs/create-assessment-website
---

# Create an Assessment for a Website

Your backend creates an assessment by submitting the response token that Google Cloud Fraud Defense (formerly reCAPTCHA Enterprise) issued on the client to the assessment endpoint. Fraud Defense reports the token's validity and score. This applies to every key type (checkbox, score, policy-based challenge, Universal).

## Signature / Usage

### Create an assessment with the gcloud CLI (REST)

Send the request to the `v1` endpoint using `projects.assessments.create`. Replace `PROJECT_ID`, `TOKEN` (from `grecaptcha.enterprise.execute()`), `KEY_ID`, `USER_AGENT`, `USER_IP_ADDRESS`, `JA4`, `JA3` and `USER_ACTION` (the `action` passed to `execute()`, such as `login`).

```text
POST https://recaptchaenterprise.googleapis.com/v1/projects/PROJECT_ID/assessments
```

```json
{
  "event": {
    "token": "TOKEN",
    "siteKey": "KEY_ID",
    "userAgent": "USER_AGENT",
    "userIpAddress": "USER_IP_ADDRESS",
    "ja4": "JA4",
    "ja3": "JA3",
    "expectedAction": "USER_ACTION"
  }
}
```

Save the request body in `request.json` and run:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://recaptchaenterprise.googleapis.com/v1/projects/PROJECT_ID/assessments"
```

The response contains `tokenProperties` (`valid`, `hostname`, `action`, `createTime`), `riskAnalysis` (`score`, `reasons`), the submitted `event`, and the assessment `name` (`projects/PROJECT_NUMBER/assessments/...`), which you use to annotate the assessment. See [interpret-assessment-website.md](./interpret-assessment-website.md) for the fields.

### Create an assessment with an API key (REST)

Same `v1` method; the request body is the same without `ja4` (the API-key variant in the source lists `userAgent`, `userIpAddress`, `ja3`, `expectedAction`). Replace `API_KEY` with an API key associated with the current project.

```bash
curl -X POST \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://recaptchaenterprise.googleapis.com/v1/projects/PROJECT_ID/assessments?key=API_KEY"
```

### Python client library

```python
from google.cloud import recaptchaenterprise_v1
from google.cloud.recaptchaenterprise_v1 import Assessment


def create_assessment(
    project_id: str,
    recaptcha_site_key: str,
    token: str,
    recaptcha_action: str,
    user_ip_address: str,
    user_agent: str,
    ja3: str,
) -> Assessment:
    """Create an assessment to analyze the risk of a UI action.
    Args:
        project_id: GCloud Project ID
        recaptcha_site_key: Site key obtained by registering a domain/app to use recaptcha services.
        token: The token obtained from the client on passing the recaptchaSiteKey.
        recaptcha_action: Action name corresponding to the token.
        user_ip_address: IP address of the user sending a request.
        user_agent: User agent is included in the HTTP request in the request header.
        ja3: JA3 associated with the request.
    """

    client = recaptchaenterprise_v1.RecaptchaEnterpriseServiceClient()

    # Set the properties of the event to be tracked.
    event = recaptchaenterprise_v1.Event()
    event.site_key = recaptcha_site_key
    event.token = token
    event.user_ip_address = user_ip_address
    event.user_agent = user_agent
    event.ja3 = ja3

    assessment = recaptchaenterprise_v1.Assessment()
    assessment.event = event

    project_name = f"projects/{project_id}"

    # Build the assessment request.
    request = recaptchaenterprise_v1.CreateAssessmentRequest()
    request.assessment = assessment
    request.parent = project_name

    response = client.create_assessment(request)

    # Check if the token is valid.
    if not response.token_properties.valid:
        print(
            "The CreateAssessment call failed because the token was "
            + "invalid for for the following reasons: "
            + str(response.token_properties.invalid_reason)
        )
        return

    # Check if the expected action was executed.
    if response.token_properties.action != recaptcha_action:
        print(
            "The action attribute in your reCAPTCHA tag does"
            + "not match the action you are expecting to score"
        )
        return
    else:
        # Get the risk score and the reason(s)
        # For more information on interpreting the assessment,
        # see: https://cloud.google.com/recaptcha-enterprise/docs/interpret-assessment
        for reason in response.risk_analysis.reasons:
            print(reason)
        print(
            "The reCAPTCHA score for this token is: "
            + str(response.risk_analysis.score)
        )
        # Get the assessment name (id). Use this to annotate the assessment.
        assessment_name = client.parse_assessment_path(response.name).get("assessment")
        print(f"Assessment name: {assessment_name}")
    return response
```

## Options / Props

### Authentication

| Environment | Interface | Authentication method |
|---|---|---|
| Google Cloud | REST, client libraries | Attached service accounts |
| On-premises or a different cloud provider | REST | API keys or Workload Identity Federation (restrict API keys with API key restrictions) |
| On-premises or a different cloud provider | Client libraries | Python or Java: API keys or Workload Identity Federation; other languages: Workload Identity Federation |

## Notes

- Before you begin: prepare your environment for Fraud Defense; you need the reCAPTCHA Enterprise Agent role (`roles/recaptchaenterprise.agent`); install score-based keys, checkbox keys, or policy-based challenge keys on your website.
- The first 10,000 Fraud Defense monthly assessments are free; to continue creating assessments after you reach the free monthly usage limit (10,000 assessments per month), you must enable billing for the project.
- Recommended additional values to improve detection: `userAgent` (the user agent in the HTTP request header), `userIpAddress` (the IP address of the user sending a request to your backend; with a proxy server it is in the `X-Forwarded-For` request header), `ja4` and `ja3` (open source TLS client fingerprints; the source recommends `FoxIO-LLC/ja4` and `salesforce/ja3` to compute them). Actions (`expectedAction`) are not supported for checkbox key integrations that render widgets explicitly.
- Retrieve the token on web pages from the resolved value of the promise returned by `grecaptcha.enterprise.execute()`, from the `g-recaptcha-response` POST parameter when a user submits a form, or as a string argument to your callback function if `data-callback` is specified in the `g-recaptcha` HTML tag attribute or the callback parameter of `grecaptcha.enterprise.render`.
- Create assessments only on your backend; otherwise attackers can forge the browser request and make your application vulnerable to abuse.
- Each token can be used only once and expires after two minutes; call `execute()` again for a new token.
- For integrations with actions, verify that the returned `action` matches `expectedAction`; a mismatch indicates that an attacker is attempting to falsify actions.
- Use a non-strict JSON parsing mode so additional response fields do not cause outages.
- A new key may return `score=0.9` with `reason=LOW_CONFIDENCE` at first; wait at least 48 hours before taking action on the scores.
- If you are using the `v1beta1` API, the source recommends `v1`, because new features such as reCAPTCHA account defender are available only on `v1`.
- API key authentication: the source recommends securing API keys by applying API key restrictions.
- The Python sample prints the token and action errors and returns `None`; the source sample reads the `ja3` argument only (the REST body also accepts `ja4`).
- The source also shows C#, Go, Java, Node.js, PHP, Ruby and PowerShell variants, and the API-key response and request body.
- Source: https://docs.cloud.google.com/recaptcha/docs/create-assessment-website (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [interpret-assessment-website.md](./interpret-assessment-website.md)
- [annotate-assessment.md](./annotate-assessment.md)
- [actions-website.md](./actions-website.md)
- [additional-signals.md](./additional-signals.md)
- [access-control.md](./access-control.md)
