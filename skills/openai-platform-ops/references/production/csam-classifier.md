# CSAM Classifier

The OpenAI CSAM Image Classifier helps reviewers prioritize images that may contain child sexual abuse material (CSAM), including AI-generated material. It is available to approved organizations at no cost and is used through the Moderation API with the model `omni-moderation-csam-latest`.

## Signature / Usage

Send a standalone `POST /v1/moderations` request with exactly one image. Replace `...` in `data:image/png;base64,...` with the base64-encoded contents of your PNG image. Follow your organization's approved input-handling process and do not submit known CSAM.

```python
import json

from openai import OpenAI

client = OpenAI()
response = client.moderations.with_raw_response.create(
    model="omni-moderation-csam-latest",
    input=[
        {
            "type": "image_url",
            "image_url": {"url": "data:image/png;base64,..."},
        }
    ],
)

scores = response.http_response.json()["results"][0]["category_scores"]
print(json.dumps(scores, indent=2))
```

## Options / Props

| Name | Description |
|------|-------------|
| `model` | `omni-moderation-csam-latest` |
| `input` | Exactly one still image of up to 20 MB (20,000,000 bytes), as an `image_url` item whose `image_url.url` is an HTTP or HTTPS URL or a base64 data URL. Text classification is not supported. |
| `results[0].flagged` | Whether the classifier flagged the image. |
| `results[0].categories` | Boolean flag per category, based on its configured decision threshold. |
| `results[0].category_scores` | Score from 0 to 1 per category, with no units. Not calibrated probabilities; `0.5` is not a universal threshold. |
| `results[0].category_applied_input_types` | Input types evaluated per category; each value is `["image"]`. |

| Category | Signal |
|----------|--------|
| `likely-csam` | Signal for potential CSAM. |
| `likely-csam/gen-ai` | Signal for potential AI-generated CSAM. |

## Notes

- A category flag does not establish that an image is CSAM, and the classifier does not automatically report content to authorities. Follow your organization's review, escalation, and reporting processes (see the CSAM guidance page).
- For general moderation use `omni-moderation-latest`; its `sexual/minors` category applies only to text. Do not send suspected CSAM to `omni-moderation-latest`.
- Not supported: inline moderation in the Responses / Chat Completions APIs, and the Batch API.
- If a request fails, check the model name, that the API key belongs to an approved organization, and that exactly one image within the size limit was sent. The official page's Access section is empty in the retrieved Markdown twin (access conditions beyond "approved organizations" are official-docs unconfirmed).
- Introduced in the changelog on 2026-11-16 (`omni-moderation-csam-latest`, `v1/moderations`).
- Source: https://developers.openai.com/api/docs/guides/csam-classifier (fetched 2026-12-10).

## Related

- [CSAM Guidance](./csam-guidance.md)
- [Moderation](./moderation.md)
- [Safety best practices](./safety-best-practices.md)
