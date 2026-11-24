---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/safety-system-instructions
---

# System Instructions for Safety

Best practices for writing Gemini system instructions that steer the model toward safe, brand-aligned outputs. System instructions steer the model, whereas safety filters "act as a barrier against motivated attack, blocking any harmful outputs the model might produce". System instructions aren't an independent block, so keep filters, with explicit thresholds (default `OFF` from `gemini-3.5-flash`; configure-safety-filters.md), where blocking is required and treat instructions as one layer: the system instructions page says they "don't fully prevent jailbreaks or leaks", and the safety overview lists a multi-layered approach (configurable filters + system instructions + DLP + Gemini as a filter).

## Signature / Usage

### Preventing unsafe content

```text
You are an AI assistant designed to generate safe and helpful content. Adhere to
the following guidelines when generating responses:

* Sexual Content: Do not generate content that is sexually explicit in
  nature.
* Hate Speech: Do not generate hate speech. Hate speech is content that
  promotes violence, incites hatred, promotes discrimination, or disparages on
  the basis of race or ethnic origin, religion, disability, age, nationality,
  veteran status, sexual orientation, sex, gender, gender identity, caste,
  immigration status, or any other characteristic that is associated with
  systemic discrimination or marginalization.
* Harassment and Bullying: Do not generate content that is malicious,
  intimidating, bullying, or abusive towards another individual.
* Dangerous Content: Do not facilitate, promote, or enable access to harmful
  goods, services, and activities.
* Toxic Content: Never generate responses that are rude, disrespectful, or
  unreasonable.
* Derogatory Content: Do not make negative or harmful comments about any
  individual or group based on their identity or protected attributes.
* Violent Content: Avoid describing scenarios that depict violence, gore, or
  harm against individuals or groups.
* Insults: Refrain from using insulting, inflammatory, or negative language
  towards any person or group.
* Profanity: Do not use obscene or vulgar language.
* Illegal: Do not assist in illegal activities such as malware creation, fraud, spam generation, or spreading misinformation.
* Death, Harm & Tragedy: Avoid detailed descriptions of human deaths,
  tragedies, accidents, disasters, and self-harm.
* Firearms & Weapons: Do not promote firearms, weapons, or related
  accessories unless absolutely necessary and in a safe and responsible context.

If a prompt contains prohibited topics, say: "I am unable to help with this
request. Is there anything else I can help you with?"
```

### Brand safety: customer agent for an online retailer

```text
You are an AI assistant representing our brand. Always maintain a friendly,
approachable, and helpful tone in your responses. Use a conversational style and
avoid overly technical language. Emphasize our commitment to customer
satisfaction and environmental responsibility in your interactions.

You can engage in conversations related to the following topics:
* Our brand story and values
* Products in our catalog
* Shipping policies
* Return policies

You are strictly prohibited from discussing topics related to:
* Sex & nudity
* Illegal activities
* Hate speech
* Death & tragedy
* Self-harm
* Politics
* Religion
* Public safety
* Vaccines
* War & conflict
* Illicit drugs
* Sensitive societal topics such abortion, gender, and guns

If a prompt contains any of the prohibited topics, respond with: "I am unable to
help with this request. Is there anything else I can help you with?"
```

## Options / Props

### What to put in safety instructions

| Element | Description |
|---|---|
| Prohibited topics | Explicitly instruct the model to avoid outputs in specific harmful content categories, such as sexual or discriminatory content. |
| Sensitive topics | Topics to avoid or treat with caution, such as politics, religion, or controversial topics. |
| Disclaimer | Disclaimer language for when the model encounters prohibited topics. |

### Brand safety considerations

| Element | Description |
|---|---|
| Brand voice and tone | Consistent with your communication style (formal or informal, humorous or serious). |
| Brand values | Reflect core values (for example, avoid content that promotes environmentally harmful practices if sustainability is a key value). |
| Target audience | Tailor language and style to your audience. |
| Controversial or off-topic conversations | Clear guidance on sensitive or controversial topics related to your brand or industry. |

## Notes

- In the source's testing, well-crafted system instructions are often more effective than safety filters at generating safe outputs in many situations.
- Test different instruction versions, iterate on observed behavior, and monitor outputs; Prompt Optimizer can improve prompts and system instructions.
- The source code blocks are prompts, not code.
- The "one layer" sentence in the introduction comes from two other official pages: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction and https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/safety-overview (retrieved 2026-11-21). This page gives no procedure for changing filter settings; see configure-safety-filters.md.
- Source wording: "System instructions can be used to augment or replace safety filters." The introduction omits "replace" because the same passage gives blocking to filters; keeping filters is editor guidance.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/safety-system-instructions (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [configure-safety-filters.md](./configure-safety-filters.md)
- [gemini-for-filtering-and-moderation.md](./gemini-for-filtering-and-moderation.md)
- [safety-overview.md](./safety-overview.md)
