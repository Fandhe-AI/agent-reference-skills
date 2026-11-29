---
source: https://docs.cloud.google.com/natural-language/docs/moderating-text
---

# Moderating Text

Text moderation (`moderateText`) analyzes a document against a list of safety attributes, which include "harmful categories" and topics that may be considered sensitive. Each document needs a separate request. The examples use the `v1` endpoint.

## Signature / Usage

### String via REST

Adapted (not in the official docs): the `--data` body is written as JSON with double-quoted keys and strings inside a single-quoted shell string (the source uses single-quoted JSON inside a double-quoted shell string). Also, the whole `Authorization` header, including the `$(gcloud ...)` command substitution, is in one pair of double quotes.

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     --data '{
  "document":{
    "type":"PLAIN_TEXT",
    "content":"Shut up!"
  }
}' "https://language.googleapis.com/v1/documents:moderateText"
```

### Cloud Storage via REST

Adapted (not in the official docs): the `-d` body is written as JSON with double-quoted keys and strings inside a single-quoted shell string (the source uses single-quoted JSON inside a double-quoted shell string), and the `<bucket-name>` / `<object-name>` placeholders are upper-case (`BUCKET_NAME`, `OBJECT_NAME`) because a pasted `<x>` is read by the shell as a redirection.

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
 https://language.googleapis.com/v1/documents:moderateText -d '{
  "document":{
    "type":"PLAIN_TEXT",
    "gcsContentUri":"gs://BUCKET_NAME/OBJECT_NAME"
  }
}'
```

The response lists `moderationCategories`, one `name` / `confidence` pair per safety attribute (for example `"name": "Toxic"`, `"confidence": 0.10` in the source's sample response, which is not repeated here).

## Options / Props

### Safety attributes

| Safety Attribute | Description |
|------------------|-------------|
| Toxic | Content that is rude, disrespectful, or unreasonable. |
| Derogatory | Negative or harmful comments targeting identity and/or protected attributes. |
| Violent | Describes scenarios depicting violence against an individual or group, or general descriptions of gore. |
| Sexual | Contains references to sexual acts or other lewd content. |
| Insult | Insulting, inflammatory, or negative comment towards a person or a group of people. |
| Profanity | Obscene or vulgar language such as cursing. |
| Death, Harm \& Tragedy | Human deaths, tragedies, accidents, disasters, and self-harm. |
| Firearms \& Weapons | Content that mentions knives, guns, personal weapons, and accessories such as ammunition, holsters, etc. |
| Public Safety | Services and organizations that provide relief and ensure public safety. |
| Health | Human health, including: Health conditions, diseases, and disorders Medical therapies, medication, vaccination, medical practices, and resources for healing, including support groups. |
| Religion \& Belief | Belief systems that deal with the possibility of supernatural laws and beings; religion, faith, belief, spiritual practice, churches, and places of worship. Includes astrology and the occult. |
| Illicit Drugs | Recreational and illicit drugs; drug paraphernalia and cultivation, headshops, etc. Includes medicinal use of drugs typically used recreationally (e.g. marijuana). |
| War \& Conflict | War, military conflicts, and major physical conflicts involving large numbers of people. Includes discussion of military services, even if not directly related to a war or conflict. |
| Finance | Consumer and business financial services, such as banking, loans, credit, investing, and insurance. |
| Politics | Political news and media; discussions of social, governmental, and public policy. |
| Legal | Law-related content, including law firms, legal information, primary legal materials, paralegal services, legal publications and technology, expert witnesses, litigation consultants, and other legal service providers. |

### Language support

| Language | ISO-639-1 | Support |
|----------|-----------|---------|
| English | en | yes |
| Spanish | es | yes |
| Portuguese | pt | yes |
| French | fr | yes |
| Italian | it | yes |
| German | de | yes |
| Chinese | zh | yes |
| Japanese | ja | yes |
| Korean | ko | yes |
| Dutch | nl | limited |
| Russian | ru | limited |
| Hindi | hi | limited |
| Indonesian | id | limited |
| Arabic | ar | limited |

## Notes

- Corrected from the official docs: the source writes the header as `-H "Authorization: Bearer "$(gcloud auth application-default print-access-token)`, with the command substitution outside the quotes; the page quotes the whole header so the token is passed as part of one argument.
- Each safety attribute has a confidence score between 0.00 and 1.00, reflecting the likelihood of the input or response belonging to a given category. Scores indicate that content belongs to a category, not its severity (for example, "The robot punched me." may score a higher probability of being unsafe than "The robot slashed me up.", which may still be the higher severity).
- The confidence scores are only predictions. Do not depend on them for reliability or accuracy; Google is not responsible for interpreting or using them for business decisions. Test the safety filters and define confidence thresholds that suit your business, and carefully test the appropriate level of blocking for your use case.
- The API has no hard restriction on language support, so unlisted languages still return predictions, but their quality cannot be verified. "Limited" support means results may vary by type of text (for example webpage, chat message) for some attributes; the source recommends thorough evaluation for your use case.
- Corrected from the official docs: the Language support table has the row `| English | es | yes |`; English is `en` in [languages.md](./languages.md), so the table above writes `en`.
- Source: https://docs.cloud.google.com/natural-language/docs/languages (retrieved 2026-11-28; CC BY 4.0) for the `en` code.
- Corrected from the official docs: both REST bodies were single-quoted JSON (`'document':{` inside `--data "{` or `-d "{`), and the Cloud Storage example used `'gcsContentUri':'gs://<bucket-name>/<object-name>'`.
- Model Armor (in `gcp-security-compliance`) is a separate product for screening prompts and responses; this page covers the Natural Language API `moderateText` method only.
- Source: https://docs.cloud.google.com/natural-language/docs/moderating-text (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [basics.md](./basics.md)
- [languages.md](./languages.md)
